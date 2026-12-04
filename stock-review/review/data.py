"""Layer 2 - data collection. The only module that talks to the network.

Each dataset in data_catalog.yaml is fetched independently, so one failing never blocks
the others. What went missing is recorded in `issues` and surfaces in the report; nothing
is ever filled in with a guess.
"""
import json
import logging
import time
from urllib.parse import quote

import pandas as pd
import yfinance as yf

logging.getLogger("yfinance").setLevel(logging.CRITICAL)  # failures are reported through `issues`

_snapshot_failures = 0  # consecutive snapshot failures; after two we stop retrying for the rest of the run
MINOR_UNITS = {"GBp": ("GBP", 0.01), "ZAc": ("ZAR", 0.01), "ILA": ("ILS", 0.01)}  # exchanges that quote in hundredths


def _retry(fn, tries=3, wait=2.0):
    for i in range(tries):
        try:
            return fn()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(wait * (i + 1))


def _history(tk) -> pd.DataFrame:
    # Split-adjusted but not dividend-adjusted, so levels match what a chart shows.
    df = _retry(lambda: tk.history(period="2y", auto_adjust=False))
    if df is None or df.empty:
        raise ValueError(f"no price history for {tk.ticker}")
    # splits are kept so that a share count the source has not yet restated can be recognised
    df = df[["Open", "High", "Low", "Close", "Volume"] + [c for c in ("Stock Splits",) if c in df]].copy()
    # Yahoo sometimes serves the latest session without its close; its own last price fills the gap.
    meta = tk.history_metadata or {}
    last, when = meta.get("regularMarketPrice"), meta.get("regularMarketTime")
    if pd.isna(df["Close"].iloc[-1]) and last and when is not None and pd.Timestamp(when).date() == df.index[-1].date():
        df.iloc[-1] = df.iloc[-1].fillna({"Close": last, "Open": last, "High": last, "Low": last})
    return df.dropna(subset=["Close"])


def prices(ticker: str) -> pd.DataFrame:
    return _history(yf.Ticker(ticker))


def fx_rate(currency: str, base: str) -> float:
    """Units of `base` per one unit of `currency`. Raises when either is unknown: a rate is never assumed."""
    if not currency or not base:
        raise ValueError("currency unknown")
    currency, scale = MINOR_UNITS.get(currency, (currency, 1.0))
    if currency == base:
        return scale
    return scale * float(prices(f"{currency}{base}=X")["Close"].iloc[-1])


def _frame(df):
    """Statement with fiscal dates as columns, newest first, empty periods dropped."""
    if df is None or df.empty:
        return None
    df = df.dropna(axis=1, how="all")
    return df[sorted(df.columns, reverse=True)] if df.shape[1] else None


def _statements(tk) -> dict:
    out = {}
    for key, attr in (("income", "income_stmt"), ("balance", "balance_sheet"),
                      ("cashflow", "cashflow"), ("ttm_income", "ttm_income_stmt")):
        try:
            out[key] = _frame(_retry(lambda: getattr(tk, attr), tries=2))
        except Exception:
            out[key] = None
    return out


def currency_of(result: list) -> str | None:
    """The one currency every figure in a statements-feed response is reported in, or None if unclear."""
    codes = {point.get("currencyCode") for series in result or [] for values in series.values()
             if isinstance(values, list) for point in values if isinstance(point, dict)}
    codes.discard(None)
    return codes.pop() if len(codes) == 1 else None


def _reporting_currency(tk, ticker: str) -> str | None:
    """The currency the statements are in, read from the statements feed itself.

    The library drops this field when it builds its tables, so one small request to the same
    endpoint fetches it. It matters for ADRs and foreign listings, whose shares trade in one
    currency while the company reports in another.
    """
    symbol = quote(ticker, safe="")
    url = (f"https://query2.finance.yahoo.com/ws/fundamentals-timeseries/v1/finance/timeseries/{symbol}"
           f"?symbol={symbol}&type=annualNetIncome,annualTotalAssets&period1=1483142400"
           f"&period2={int(pd.Timestamp.now('UTC').ceil('D').timestamp())}")
    try:
        return currency_of(json.loads(_retry(lambda: tk._data.cache_get(url=url), tries=2).text)["timeseries"]["result"])
    except Exception:
        return None


def _snapshot(ticker: str) -> dict:
    """Yahoo's quote summary. Needs a session token that is rate-limited, so it can fail for a whole run."""
    global _snapshot_failures
    tries = 3 if _snapshot_failures < 2 else 1
    for i in range(tries):
        try:
            info = yf.Ticker(ticker).info or {}  # fresh object: a failed fetch is cached on the old one
        except Exception:
            info = {}
        if any(info.get(k) is not None for k in ("quoteType", "sector", "financialCurrency")):
            _snapshot_failures = 0
            return info
        if i < tries - 1:
            time.sleep(3 * (i + 1))
    _snapshot_failures += 1
    return {}


def _as_date(v):
    try:
        ts = pd.Timestamp(v)
    except Exception:
        return None
    return None if pd.isna(ts) else ts.date()


def _events(tk):
    """Next earnings and ex-dividend dates, or None when the source returned nothing."""
    try:
        cal = tk.calendar or {}
    except Exception:
        return None
    out = {}
    earn = cal.get("Earnings Date")
    earn = earn if isinstance(earn, (list, tuple)) else [earn]
    earn = sorted(d for d in map(_as_date, earn) if d)
    if earn:
        out["earnings"] = earn[0]
    exd = _as_date(cal.get("Ex-Dividend Date"))
    if exd:
        out["ex_dividend"] = exd
    return out or None


def collect(ticker: str) -> dict:
    """Everything the engine needs for one holding. Raises only if prices are unavailable."""
    tk = yf.Ticker(ticker)
    issues = []
    px = _history(tk)
    meta = tk.history_metadata or {}
    currency = meta.get("currency")

    statements = _statements(tk)
    if statements["income"] is None or statements["balance"] is None:
        issues.append("financial statements unavailable - if this is an ETF or fund, set kind to 'fund' in holdings.csv")
    try:
        shares = float(tk.fast_info["shares"])
    except Exception:
        shares = None
        if statements["income"] is not None:
            issues.append("share count unavailable - valuation principles not scored")

    snapshot = _snapshot(ticker)
    if not snapshot:
        issues.append("snapshot unavailable - no second source to cross-check the statements against")

    events = _events(tk)
    if events is None:
        issues.append("no event dates returned")

    # Market value must be in the currency the statements are reported in, which for ADRs and
    # foreign listings is not the one the shares trade in. It is read, never assumed.
    fin_ccy, fx_to_fin = None, None
    if statements["income"] is not None:
        fin_ccy = _reporting_currency(tk, ticker) or snapshot.get("financialCurrency")
        if not fin_ccy:
            issues.append("reporting currency of the statements unknown - valuation principles not scored")
        else:
            try:
                fx_to_fin = fx_rate(currency, fin_ccy)
            except Exception:
                issues.append(f"no {currency}/{fin_ccy} rate - valuation principles not scored")
            if MINOR_UNITS.get(currency, (currency,))[0] != fin_ccy:
                issues.append(f"statements are in {fin_ccy}, the shares trade in {currency} - valuation converts at today's rate")

    return {"prices": px, "currency": currency, "reporting_currency": fin_ccy, "long_name": meta.get("longName"),
            "instrument_type": meta.get("instrumentType"), "statements": statements,
            "shares": shares, "snapshot": snapshot, "events": events, "fx_to_fin": fx_to_fin, "issues": issues}
