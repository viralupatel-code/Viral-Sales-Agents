"""Layer 2 - turns raw datasets into the named metrics that principles test.

Every metric here is defined in data_catalog.yaml, and compile_principles.py fails if the
two lists disagree. A metric is None when its inputs are missing - never a guess. Where the
inputs are present but make the ratio meaningless in the bad direction (no earnings to value,
no equity left to earn on), the metric takes a worst-case value instead, so that its principle
scores zero rather than dropping out and leaving only the favourable ones.
"""
import pandas as pd

TECHNICAL = (
    "close", "sma50", "sma150_change_1m", "sma200", "pct_from_sma50", "pct_from_sma200", "rsi14",
    "return_1w", "return_3m", "rel_strength_3m", "up_down_volume_ratio", "high_52w", "low_52w",
    "atr14", "support_20d", "resistance_20d", "atr_stop", "crossed_200dma", "ma_cross", "benchmark_trend",
)
FUNDAMENTAL = (
    "roe", "roce", "roa", "revenue_growth_fy", "earnings_growth_fy", "revenue_growth_recent", "earnings_growth_recent",
    "net_debt_to_ebitda", "interest_coverage", "equity_to_assets", "cash_conversion", "piotroski_ratio", "piotroski_tests",
    "share_count_growth_fy", "earnings_cagr_3y", "pe_ttm", "peg", "fcf_yield",
)
MIN_BARS = 210  # the 200-day average, and the look-back for a cross of it, need this much history
OFF_SCALE = 99.0   # a multiple beyond any threshold: interest cover with net cash, debt against no earnings, PEG with no growth
TOTAL_LOSS = -1.0  # a rate worse than any threshold: the return on equity that losses have wiped out, growth of a continuing loss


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
    m.update(close=last, return_1w=_ret(c, 5), return_3m=_ret(c, 63))
    if len(px) < MIN_BARS:
        return _rounded(m)

    sma50, sma150, sma200 = c.rolling(50).mean(), c.rolling(150).mean(), c.rolling(200).mean()
    atr = float(_atr(px).iloc[-1])
    b3m = _ret(bench["Close"], 63) if bench is not None else None
    regime = market_regime(bench)
    # Volume on an average up day against an average down day. Total up-day over total down-day volume
    # would mostly count the up days, which is the price's information over again.
    chg, vol = c.diff().tail(50), v.tail(50)
    up_days, down_days = vol[chg > 0], vol[chg < 0]
    confirmed = len(up_days) and len(down_days) and down_days.sum() > 0  # no volume (some indices) is "no data"

    m.update(
        sma50=float(sma50.iloc[-1]),
        sma150_change_1m=float(sma150.iloc[-1] / sma150.iloc[-21] - 1),
        sma200=float(sma200.iloc[-1]),
        pct_from_sma50=last / float(sma50.iloc[-1]) - 1,
        pct_from_sma200=last / float(sma200.iloc[-1]) - 1,
        rsi14=_num(_rsi(c).iloc[-1]),
        rel_strength_3m=m["return_3m"] - b3m if b3m is not None and m["return_3m"] is not None else None,
        up_down_volume_ratio=float(up_days.mean() / down_days.mean()) if confirmed else None,
        high_52w=float(c.tail(252).max()),
        low_52w=float(c.tail(252).min()),
        atr14=atr,
        # the latest bar is excluded so that a break of the level is visible
        support_20d=float(px["Low"].iloc[-21:-1].min()),
        resistance_20d=float(px["High"].iloc[-21:-1].max()),
        atr_stop=last - atr_stop_multiple * atr if last > atr_stop_multiple * atr else None,  # a broken series, not a level
        crossed_200dma=_crossed(c > sma200),
        ma_cross=_crossed(sma50 > sma200),
        benchmark_trend=None if regime is None else 1 if regime["above_200dma"] else -1,
    )
    return _rounded(m)


def price_gap(px: pd.DataFrame, fall: float) -> tuple | None:
    """The largest one-session move in the history, as (date, move), if it is a fall of `fall` or more or the rise
    that would undo one. A move that size is as likely a demerger or a split the source has not adjusted for as a
    day's trading, and every reading that spans it compares two different things."""
    ratio = (px["Close"] / px["Close"].shift(1)).dropna()
    size = ratio.where(ratio >= 1, 1 / ratio)
    if size.empty or not size.max() >= 1 / (1 - fall):
        return None
    when = size.idxmax()
    return str(when.date()), float(ratio[when] - 1)


def market_regime(bench: pd.DataFrame | None) -> dict | None:
    """Primary trend of a benchmark: the report's market backdrop, and the reading behind the flag T-FLG-9."""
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

    Read from how the company reports rather than from a sector label, so it does not depend on
    the intermittent snapshot: an insurer reports policyholder benefits and claims, and a lender
    publishes no current / non-current split of its balance sheet. Asset managers, exchanges and
    brokers report like ordinary companies and are judged as such. It is a guess - state-owned
    financiers and financial conglomerates are the usual misses - so it is shown in the report,
    questioned by the data checks where the figures look like another kind, and overridden by the
    `kind` column in holdings.csv. That column is also the only dependable way to mark a fund,
    because the source labels many ETFs as ordinary shares.
    """
    statements = statements or {}
    balance = statements.get("balance")
    if balance is None:
        return "fund" if instrument_type in ("ETF", "MUTUALFUND") else "operating"
    if _has(statements.get("income"), "Net Policyholder Benefits And Claims"):
        return "insurer"
    return "operating" if _has(balance, "Current Liabilities") else "lender"


def kind_per_source(snapshot: dict) -> str | None:
    """The kind the source's own industry label implies, where that label is unambiguous."""
    industry = (snapshot or {}).get("industry") or ""
    if "Insurance" in industry:
        return "insurer"
    if industry.startswith("Banks") or industry in ("Credit Services", "Mortgage Finance"):
        return "lender"
    return None


def _growth(now, before):
    """Rate of change of a figure that can be negative, floored at a total loss.

    A base that was already a loss gives no meaningful rate. Still losing is the worst case;
    a swing into profit is left unscored, and shows in the level metrics instead.
    """
    if now is None or before is None:
        return None
    if before > 0:
        return max(now / before - 1, TOTAL_LOSS)
    return TOTAL_LOSS if now <= 0 else None


def _operating_profit(g, year: int = 0):
    """(operating profit, one-off items inside reported EBIT, depreciation and amortisation) for one fiscal year.

    Each of the source's lines misfires for some companies: EBIT carries one-off gains and
    write-downs, 'Operating Income' sometimes leaves out ordinary items, and the one-off line
    sometimes holds ordinary income. The middle of the three readings is right whenever any two agree.
    """
    ebit, op, ebitda = g("income", "EBIT", year), g("income", "Operating Income", year), g("income", "EBITDA", year)
    normalized = g("income", "Normalized EBITDA", year)
    unusual = ebitda - normalized if None not in (ebitda, normalized) else g("income", "Total Unusual Items", year)
    readings = (op, ebit, ebit - unusual if None not in (ebit, unusual) else None)
    profit = sorted(readings)[1] if None not in readings else ebit if ebit is not None else op
    return profit, unusual, ebitda - ebit if None not in (ebitda, ebit) else None


def _splits_since(px, when) -> float:
    """Product of the split ratios the price history records after `when` (1.0 when there were none)."""
    if px is None or "Stock Splits" not in px or not len(px):
        return 1.0
    dates = px.index.tz_localize(None) if px.index.tz is not None else px.index
    ratios = px["Stock Splits"].to_numpy()
    ratios = ratios[(dates > when) & (ratios > 0)]
    return float(ratios.prod()) if len(ratios) else 1.0


def fundamental(bundle: dict, close: float | None) -> tuple[dict, dict]:
    """(metrics, context). Context is what the data checks need: the fiscal year the numbers belong
    to, how far the trailing figures run past it, and the ratios that cast doubt on the inputs."""
    m = dict.fromkeys(FUNDAMENTAL)
    st = bundle.get("statements") or {}
    s = Statements(st.get("income"), st.get("balance"), st.get("cashflow"))
    ctx = {"fy_end": str(s.dates[0].date()) if s.dates else None, "fiscal_years": len(s.dates), "trailing_to": None,
           "quarters_since_fy": None, "share_count_change": None, "one_off_share": None, "assets_to_revenue": None}
    if not s.dates:
        return m, ctx
    g = s.get

    ni0 = g("income", "Net Income")
    eq0, eq1 = g("balance", "Stockholders Equity"), g("balance", "Stockholders Equity", 1)
    rev0, rev1 = g("income", "Total Revenue"), g("income", "Total Revenue", 1)
    ta0, ta1, cl0 = g("balance", "Total Assets"), g("balance", "Total Assets", 1), g("balance", "Current Liabilities")
    counts = s.series("balance", "Ordinary Shares Number", 4)
    profit0, unusual0, d_and_a0 = _operating_profit(g)

    reported = g("income", "EBIT")
    if unusual0 is not None and reported:
        ctx["one_off_share"] = round(abs(unusual0 / reported), 4)
    if ta0 is not None and rev0 is not None and rev0 > 0:
        ctx["assets_to_revenue"] = round(ta0 / rev0, 2)
    # Today's share count against the balance sheet's: a large rise means the statements predate a new issue or a
    # merger. The source restates old counts for a split only after some weeks, so the nearer of the two readings counts.
    live = _div(bundle.get("shares"), counts[0])
    if live is not None:
        ctx["share_count_change"] = round(min(live - 1, live / _splits_since(bundle.get("prices"), s.dates[0]) - 1, key=abs), 4)

    # ---- returns
    if eq0 is not None and eq0 > 0:
        m["roe"] = _div(ni0, (eq0 + eq1) / 2 if eq1 is not None and eq1 > 0 else eq0)
    elif eq0 is not None and ((ni0 is not None and ni0 <= 0) or (profit0 is not None and profit0 <= 0)):
        # No equity and no profit from operations: losses have consumed it. A company that earns a real profit
        # on negative equity has usually bought its shares back, and its return has no meaningful rate.
        m["roe"] = TOTAL_LOSS
    if ta0 is not None and cl0 is not None and ta0 - cl0 > 0:
        m["roce"] = _div(profit0, ta0 - cl0)
    if ta0 is not None and ta0 > 0:
        m["roa"] = _div(ni0, (ta0 + ta1) / 2 if ta1 is not None and ta1 > 0 else ta0)
        m["equity_to_assets"] = _div(eq0, ta0)  # negative equity stays negative: it must fail the capital gate

    # ---- growth, with earnings per share so that profit bought with newly issued shares does not count
    if rev0 is not None and rev1 is not None and rev1 > 0:
        m["revenue_growth_fy"] = rev0 / rev1 - 1
    eps = [_div(n, c) if c is not None and c > 0 else None for n, c in zip(s.series("income", "Net Income", 4), counts)]
    if len(eps) > 1:
        m["earnings_growth_fy"] = _growth(eps[0], eps[1])
        if None not in counts[:2] and counts[1] > 0:
            m["share_count_growth_fy"] = counts[0] / counts[1] - 1
    if eps[0] is not None and eps[0] > 0:
        for span in (3, 2, 1):
            if span < len(eps) and eps[span] is not None and eps[span] > 0:
                m["earnings_cagr_3y"] = (eps[0] / eps[span]) ** (1 / span) - 1
                break

    # ---- debt, set against operating profit rather than book equity, which buybacks and write-offs distort
    interest0 = g("income", "Interest Expense")
    cash0 = g("balance", "Cash Cash Equivalents And Short Term Investments")
    cash0 = g("balance", "Cash And Cash Equivalents") if cash0 is None else cash0
    debt0 = g("balance", "Total Debt")
    if interest0 is not None and interest0 > 0 and profit0 is not None:
        m["interest_coverage"] = max(-OFF_SCALE, min(profit0 / interest0, OFF_SCALE))
    if cash0 is not None and debt0 is not None:
        if cash0 >= debt0:
            # the debt could be repaid outright, so neither test can be what sinks the company
            m["interest_coverage"], m["net_debt_to_ebitda"] = OFF_SCALE, 0.0
        elif profit0 is not None and d_and_a0 is not None:
            ebitda = profit0 + d_and_a0
            m["net_debt_to_ebitda"] = min((debt0 - cash0) / ebitda, OFF_SCALE) if ebitda > 0 else OFF_SCALE

    # ---- earnings quality: three-year sums smooth working-capital swings that make any single year misleading
    ni3, cfo3 = s.series("income", "Net Income", 3), s.series("cashflow", "Operating Cash Flow", 3)
    pairs = [(n, c) for n, c in zip(ni3, cfo3) if n is not None and c is not None]
    if len(pairs) >= 2 and sum(n for n, _ in pairs) > 0:
        m["cash_conversion"] = sum(c for _, c in pairs) / sum(n for n, _ in pairs)
    passed, available = piotroski(s)
    m["piotroski_tests"] = available
    if available >= 7:
        m["piotroski_ratio"] = passed / available

    # ---- the quarters reported since the fiscal year-end, read from the trailing-twelve-month statement
    ttm, ni_ttm = st.get("ttm_income"), None
    if ttm is not None and len(ttm.columns) and ttm.columns[0] >= s.dates[0]:
        when = ttm.columns[0]
        quarters = round((when - s.dates[0]).days / 91.3)
        ctx["trailing_to"], ctx["quarters_since_fy"] = str(when.date()), quarters
        ni_ttm = _num(ttm.at["Net Income", when]) if "Net Income" in ttm.index else None
        rev_ttm = _num(ttm.at["Total Revenue", when]) if "Total Revenue" in ttm.index else None
        if 1 <= quarters <= 4:
            # Trailing minus annual is the new quarters minus the same quarters a year earlier. Those are taken as
            # an even share of the fiscal year, because the source's own quarterly table cannot be relied on.
            share = quarters / 4
            if rev_ttm is not None and rev0 is not None and rev0 > 0:
                m["revenue_growth_recent"] = (rev_ttm - rev0) / (rev0 * share)
            if ni_ttm is not None and ni0 is not None:
                m["earnings_growth_recent"] = (max((ni_ttm - ni0) / (ni0 * share), TOTAL_LOSS) if ni0 > 0
                                               else TOTAL_LOSS if ni_ttm <= 0 else None)

    # ---- valuation: needs market value in the statements' reporting currency
    shares = bundle.get("shares")  # the listed line's own count; the balance sheet's is wrong for depositary receipts
    fx = bundle.get("fx_to_fin")
    if close is not None and shares and fx:
        mcap = close * shares * fx
        m["pe_ttm"] = _div(mcap, ni_ttm if ni_ttm is not None else ni0)
        if m["pe_ttm"] is not None and m["pe_ttm"] <= 0:
            m["peg"] = OFF_SCALE  # no earnings to set against growth
        elif m["pe_ttm"] is not None and m["earnings_cagr_3y"] is not None:
            growth_pct = m["earnings_cagr_3y"] * 100
            m["peg"] = min(m["pe_ttm"] / growth_pct, OFF_SCALE) if growth_pct > 0 else OFF_SCALE
        fcf = [x for x in s.series("cashflow", "Free Cash Flow", 3) if x is not None]
        if fcf:
            m["fcf_yield"] = sum(fcf) / len(fcf) / mcap
    return _rounded(m), ctx
