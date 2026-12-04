"""Layer 2 - turns raw datasets into the named metrics that principles test.

Every metric here is defined in data_catalog.yaml, and compile_principles.py fails if the
two lists disagree. A metric is None when its inputs are missing - never a guess.
"""
import pandas as pd

TECHNICAL = (
    "close", "sma50", "sma200", "sma200_prev", "rsi14", "macd_hist", "macd_hist_prev",
    "return_1w", "return_3m", "return_6m", "rel_strength_3m", "up_down_volume_ratio",
    "high_52w", "low_52w", "pct_from_52w_high", "atr14", "support_20d", "resistance_20d",
    "atr_stop", "crossed_200dma", "ma_cross",
)
FUNDAMENTAL = (
    "roe", "roce", "roa", "revenue_growth_fy", "earnings_growth_fy", "revenue_growth_q", "earnings_growth_q",
    "debt_to_equity", "interest_coverage", "equity_to_assets", "cash_conversion", "piotroski_ratio", "piotroski_tests",
    "earnings_cagr_3y", "pe_ttm", "peg", "fcf_yield", "price_to_book",
)
MIN_BARS = 210  # the 200-day average and its 20-session slope need this much history
NO_CONSTRAINT = 99.0  # stands for "better than any threshold": interest cover with net cash, PEG with no growth to pay for


def _num(x):
    """x as a float, or None if it is missing or not a finite number."""
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if x == x and abs(x) != float("inf") else None


def _div(a, b):
    return a / b if a is not None and b is not None and b != 0 else None


def _rounded(m: dict) -> dict:
    return {k: (round(v, 4) if isinstance(v, float) else v) for k, v in m.items()}


# ----------------------------------------------------------------------------- technical

def _rsi(close: pd.Series, n: int = 14) -> pd.Series:
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / down)


def _atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    pc = df["Close"].shift()
    tr = pd.concat([df["High"] - df["Low"], (df["High"] - pc).abs(), (df["Low"] - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def _ret(close: pd.Series, days: int):
    return float(close.iloc[-1] / close.iloc[-1 - days] - 1) if len(close) > days else None


def _crossed(above: pd.Series, lookback: int = 5) -> int:
    """+1 if the condition turned true within `lookback` sessions, -1 if it turned false, else 0."""
    now, then = bool(above.iloc[-1]), bool(above.iloc[-1 - lookback])
    return int(now) - int(then)


def technical(px: pd.DataFrame, bench: pd.DataFrame | None, atr_stop_multiple: float) -> dict:
    m = dict.fromkeys(TECHNICAL)
    if px is None or px.empty:
        return m
    c, v = px["Close"], px["Volume"]
    last = float(c.iloc[-1])
    m.update(close=last, return_1w=_ret(c, 5), return_3m=_ret(c, 63), return_6m=_ret(c, 126))
    if len(px) < MIN_BARS:
        return _rounded(m)

    sma50, sma200 = c.rolling(50).mean(), c.rolling(200).mean()
    rsi = _rsi(c)
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    hist = macd - macd.ewm(span=9, adjust=False).mean()
    atr = float(_atr(px).iloc[-1])
    hi52 = float(c.tail(252).max())

    b3m = _ret(bench["Close"], 63) if bench is not None else None
    chg = c.diff().tail(20)
    up_vol, down_vol = float(v.tail(20)[chg > 0].sum()), float(v.tail(20)[chg < 0].sum())

    m.update(
        sma50=float(sma50.iloc[-1]),
        sma200=float(sma200.iloc[-1]),
        sma200_prev=float(sma200.iloc[-21]),
        rsi14=_num(rsi.iloc[-1]),
        macd_hist=float(hist.iloc[-1]),
        macd_hist_prev=float(hist.iloc[-6]),
        rel_strength_3m=m["return_3m"] - b3m if b3m is not None and m["return_3m"] is not None else None,
        # no volume at all (some indices, suspended stocks) is "no data", not a neutral reading
        up_down_volume_ratio=None if up_vol + down_vol == 0 else min(up_vol / down_vol, 5.0) if down_vol else 5.0,
        high_52w=hi52,
        low_52w=float(c.tail(252).min()),
        pct_from_52w_high=last / hi52 - 1,
        atr14=atr,
        # the latest bar is excluded so that a break of the level is visible
        support_20d=float(px["Low"].iloc[-21:-1].min()),
        resistance_20d=float(px["High"].iloc[-21:-1].max()),
        atr_stop=last - atr_stop_multiple * atr,
        crossed_200dma=_crossed(c > sma200),
        ma_cross=_crossed(sma50 > sma200),
    )
    return _rounded(m)


def market_regime(bench: pd.DataFrame | None) -> dict | None:
    """Primary trend of a benchmark - the evidence for judgement principle T-JDG-2."""
    if bench is None or len(bench) < MIN_BARS:
        return None
    c = bench["Close"]
    sma200 = float(c.rolling(200).mean().iloc[-1])
    return {"close": round(float(c.iloc[-1]), 2), "sma200": round(sma200, 2),
            "above_200dma": bool(c.iloc[-1] > sma200), "return_3m": round(_ret(c, 63), 4)}


# --------------------------------------------------------------------------- fundamental

class Statements:
    """Annual statements aligned on the fiscal dates all of them share. Index 0 is the latest year."""

    def __init__(self, income, balance, cashflow):
        self.frames = {"income": income, "balance": balance, "cashflow": cashflow}
        present = [f for f in self.frames.values() if f is not None]
        self.dates = sorted(set.intersection(*(set(f.columns) for f in present)), reverse=True) if present else []

    def get(self, statement: str, row: str, year: int = 0):
        df = self.frames[statement]
        if df is None or year >= len(self.dates) or row not in df.index:
            return None
        return _num(df.at[row, self.dates[year]])

    def series(self, statement: str, row: str, years: int) -> list:
        return [self.get(statement, row, i) for i in range(min(years, len(self.dates)))]


def piotroski(s: Statements) -> tuple[int, int]:
    """(tests passed, tests with data) for Piotroski's nine signals, latest year against the one before.

    Two deliberate simplifications: year-end rather than opening total assets as the scaler, and
    share-count growth under 0.5% (routine employee stock grants) is not counted as an equity issue.
    """
    g = s.get
    ni0, ni1 = g("income", "Net Income"), g("income", "Net Income", 1)
    ta0, ta1 = g("balance", "Total Assets"), g("balance", "Total Assets", 1)
    cfo0 = g("cashflow", "Operating Cash Flow")
    roa0, roa1 = _div(ni0, ta0), _div(ni1, ta1)
    lev0, lev1 = _div(g("balance", "Long Term Debt"), ta0), _div(g("balance", "Long Term Debt", 1), ta1)
    cr0 = _div(g("balance", "Current Assets"), g("balance", "Current Liabilities"))
    cr1 = _div(g("balance", "Current Assets", 1), g("balance", "Current Liabilities", 1))
    sh0, sh1 = g("balance", "Ordinary Shares Number"), g("balance", "Ordinary Shares Number", 1)
    rev0, rev1 = g("income", "Total Revenue"), g("income", "Total Revenue", 1)
    gm0, gm1 = _div(g("income", "Gross Profit"), rev0), _div(g("income", "Gross Profit", 1), rev1)
    at0, at1 = _div(rev0, ta0), _div(rev1, ta1)

    def test(cond, *inputs):
        return None if any(x is None for x in inputs) else bool(cond())

    tests = [
        test(lambda: roa0 > 0, roa0),               # 1 profitable
        test(lambda: cfo0 > 0, cfo0),               # 2 cash-generative
        test(lambda: roa0 > roa1, roa0, roa1),      # 3 return on assets improving
        test(lambda: cfo0 > ni0, cfo0, ni0),        # 4 cash flow exceeds profit
        test(lambda: lev0 <= lev1, lev0, lev1),     # 5 leverage not rising
        test(lambda: cr0 > cr1, cr0, cr1),          # 6 liquidity improving
        test(lambda: sh0 <= sh1 * 1.005, sh0, sh1), # 7 no new equity issued
        test(lambda: gm0 > gm1, gm0, gm1),          # 8 gross margin improving
        test(lambda: at0 > at1, at0, at1),          # 9 asset turnover improving
    ]
    done = [t for t in tests if t is not None]
    return sum(done), len(done)


KINDS = ("operating", "lender", "insurer", "fund")


def _has(df, row) -> bool:
    return df is not None and row in df.index and bool(df.loc[row].notna().any())


def kind_of(statements: dict, instrument_type: str | None) -> str:
    """Which set of principles fits this holding: operating company, lender, insurer or fund.

    Decided by how the company reports rather than by a sector label, so it does not depend
    on the intermittent snapshot. Lenders and insurers publish no current / non-current split;
    of those, insurers still report an operating profit line. Asset managers, exchanges and
    brokers report like ordinary companies and are judged as such. The guess is shown in the
    report and can be overridden with the `kind` column in holdings.csv - which is also the only
    dependable way to mark a fund, because the source labels many ETFs as ordinary shares.
    """
    statements = statements or {}
    balance = statements.get("balance")
    if balance is None:
        return "fund" if instrument_type in ("ETF", "MUTUALFUND") else "operating"
    if _has(balance, "Current Liabilities"):
        return "operating"
    return "insurer" if _has(statements.get("income"), "EBIT") else "lender"


def kind_per_source(snapshot: dict) -> str | None:
    """The kind the source's own industry label implies, where that label is unambiguous."""
    industry = (snapshot or {}).get("industry") or ""
    if "Insurance" in industry:
        return "insurer"
    if industry.startswith("Banks") or industry in ("Credit Services", "Mortgage Finance"):
        return "lender"
    return None


def fundamental(bundle: dict, close: float | None) -> tuple[dict, dict]:
    """(metrics, context). Context carries the fiscal year the numbers belong to."""
    m = dict.fromkeys(FUNDAMENTAL)
    snap = bundle.get("snapshot") or {}
    st = bundle.get("statements") or {}
    m["revenue_growth_q"], m["earnings_growth_q"] = _num(snap.get("revenueGrowth")), _num(snap.get("earningsGrowth"))

    s = Statements(st.get("income"), st.get("balance"), st.get("cashflow"))
    ctx = {"fy_end": str(s.dates[0].date()) if s.dates else None, "fiscal_years": len(s.dates), "share_count_change": None}
    if not s.dates:
        return m, ctx
    g = s.get
    # today's share count against the balance sheet's: a large rise means the statements predate a new issue or merger
    change = _div(bundle.get("shares"), g("balance", "Ordinary Shares Number"))
    ctx["share_count_change"] = round(change - 1, 4) if change is not None else None

    ni0, ni1 = g("income", "Net Income"), g("income", "Net Income", 1)
    eq0, eq1 = g("balance", "Stockholders Equity"), g("balance", "Stockholders Equity", 1)
    ebit0 = g("income", "EBIT")
    rev0, rev1 = g("income", "Total Revenue"), g("income", "Total Revenue", 1)
    ta0, ta1, cl0 = g("balance", "Total Assets"), g("balance", "Total Assets", 1), g("balance", "Current Liabilities")
    interest0 = g("income", "Interest Expense")

    if eq0 is not None and eq0 > 0:
        avg_eq = (eq0 + eq1) / 2 if eq1 is not None and eq1 > 0 else eq0
        m["roe"] = _div(ni0, avg_eq)
        m["debt_to_equity"] = _div(g("balance", "Total Debt"), eq0)
    if ta0 is not None and cl0 is not None and ta0 - cl0 > 0:
        m["roce"] = _div(ebit0, ta0 - cl0)
    if ta0 is not None and ta0 > 0:
        m["roa"] = _div(ni0, (ta0 + ta1) / 2 if ta1 is not None and ta1 > 0 else ta0)
        m["equity_to_assets"] = _div(eq0, ta0)  # negative equity stays negative: it must fail the capital gate
    if rev1 is not None and rev1 > 0:
        m["revenue_growth_fy"] = _div(rev0, rev1) - 1 if rev0 is not None else None
    if ni1 is not None and ni1 > 0 and ni0 is not None:
        m["earnings_growth_fy"] = ni0 / ni1 - 1
    if interest0 is not None and interest0 > 0:
        m["interest_coverage"] = _div(ebit0, interest0)
    # a company holding more cash than debt could repay it outright: interest cannot be what sinks it
    cash0 = g("balance", "Cash Cash Equivalents And Short Term Investments")
    cash0 = g("balance", "Cash And Cash Equivalents") if cash0 is None else cash0
    debt0 = g("balance", "Total Debt")
    if cash0 is not None and debt0 is not None and cash0 >= debt0:
        m["interest_coverage"] = NO_CONSTRAINT

    # three-year sums smooth working-capital swings that make any single year misleading
    ni3, cfo3 = s.series("income", "Net Income", 3), s.series("cashflow", "Operating Cash Flow", 3)
    pairs = [(n, c) for n, c in zip(ni3, cfo3) if n is not None and c is not None]
    if len(pairs) >= 2 and sum(n for n, _ in pairs) > 0:
        m["cash_conversion"] = sum(c for _, c in pairs) / sum(n for n, _ in pairs)

    passed, available = piotroski(s)
    m["piotroski_tests"] = available
    if available >= 7:
        m["piotroski_ratio"] = passed / available

    if ni0 is not None and ni0 > 0:
        for span in (3, 2, 1):
            base = g("income", "Net Income", span)
            if base is not None and base > 0:
                m["earnings_cagr_3y"] = (ni0 / base) ** (1 / span) - 1
                break

    # ---- valuation: needs market value in the statements' reporting currency
    shares = bundle.get("shares")  # the listed line's own count; the balance sheet's is wrong for depositary receipts
    fx = bundle.get("fx_to_fin")
    if close is not None and shares and fx:
        mcap = close * shares * fx
        ttm = st.get("ttm_income")
        ni_ttm = None
        if ttm is not None and "Net Income" in ttm.index and ttm.columns[0] >= s.dates[0]:
            ni_ttm = _num(ttm.at["Net Income", ttm.columns[0]])
        m["pe_ttm"] = _div(mcap, ni_ttm if ni_ttm is not None else ni0)
        if m["pe_ttm"] is not None and m["pe_ttm"] > 0 and m["earnings_cagr_3y"] is not None:
            growth_pct = m["earnings_cagr_3y"] * 100
            m["peg"] = min(m["pe_ttm"] / growth_pct, NO_CONSTRAINT) if growth_pct > 0 else NO_CONSTRAINT
        fcf = [x for x in s.series("cashflow", "Free Cash Flow", 3) if x is not None]
        if fcf:
            m["fcf_yield"] = sum(fcf) / len(fcf) / mcap
        if eq0 is not None and eq0 > 0:
            m["price_to_book"] = mcap / eq0
    return _rounded(m), ctx
