"""Stage 1 - data collection. The only module that talks to the network."""
import time
from datetime import date, datetime

import pandas as pd
import yfinance as yf


def _retry(fn, tries=3, wait=2.0):
    for i in range(tries):
        try:
            return fn()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(wait * (i + 1))


def prices(ticker: str, period: str = "2y") -> pd.DataFrame:
    df = _retry(lambda: yf.Ticker(ticker).history(period=period, auto_adjust=True))
    if df is None or df.empty:
        raise ValueError(f"no price history for {ticker}")
    return df[["Open", "High", "Low", "Close", "Volume"]].dropna(subset=["Close"])


def fundamentals(ticker: str) -> dict:
    """Raw fundamentals snapshot; returns {} on failure so the run keeps going."""
    try:
        info = _retry(lambda: yf.Ticker(ticker).info) or {}
    except Exception:
        return {}
    price, target = info.get("currentPrice"), info.get("targetMeanPrice")
    if price and target:
        info["_analystUpside"] = target / price - 1
    return info


def _as_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    try:
        return pd.Timestamp(v).date()
    except Exception:
        return None


def events(ticker: str) -> dict:
    """Next earnings and ex-dividend dates, when Yahoo has them."""
    try:
        cal = _retry(lambda: yf.Ticker(ticker).calendar) or {}
    except Exception:
        return {}
    out = {}
    earn = cal.get("Earnings Date")
    earn = earn if isinstance(earn, (list, tuple)) else [earn]
    earn = sorted(d for d in map(_as_date, earn) if d)
    if earn:
        out["earnings"] = earn[0]
    exd = _as_date(cal.get("Ex-Dividend Date"))
    if exd:
        out["ex_dividend"] = exd
    return out


def fx_rate(currency: str, base: str) -> float:
    """Units of `base` per one unit of `currency`."""
    if not currency or currency == base:
        return 1.0
    return float(prices(f"{currency}{base}=X", period="5d")["Close"].iloc[-1])
