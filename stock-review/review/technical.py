"""Stage 2a - technical analysis. Pure functions over a daily OHLCV frame."""
import pandas as pd


def _clip01(x: float) -> float:
    return max(0.0, min(1.0, x))


def _rsi(close: pd.Series, n: int = 14) -> pd.Series:
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return 100 - 100 / (1 + up / down)


def _atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    pc = df["Close"].shift()
    tr = pd.concat([df["High"] - df["Low"], (df["High"] - pc).abs(), (df["Low"] - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def _ret(close: pd.Series, days: int) -> float:
    return float(close.iloc[-1] / close.iloc[-1 - days] - 1) if len(close) > days else 0.0


def analyse(df: pd.DataFrame, bench: pd.DataFrame | None, atr_stop_multiple: float = 2.0) -> dict:
    if len(df) < 210:
        raise ValueError("need at least ~10 months of daily history")
    c, v = df["Close"], df["Volume"]
    sma20, sma50, sma200 = (c.rolling(n).mean() for n in (20, 50, 200))
    rsi = _rsi(c)
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    hist = macd - macd.ewm(span=9, adjust=False).mean()
    atr = _atr(df)
    last = float(c.iloc[-1])
    hi52, lo52 = float(c.tail(252).max()), float(c.tail(252).min())
    # support / resistance exclude the latest bar so a break of them is visible
    support, resistance = float(df["Low"].iloc[-21:-1].min()), float(df["High"].iloc[-21:-1].max())

    r3m = _ret(c, 63)
    rel3m = r3m - _ret(bench["Close"], 63) if bench is not None and len(bench) > 63 else None
    chg = c.diff().tail(20)
    up_vol, down_vol = float(v.tail(20)[chg > 0].sum()), float(v.tail(20)[chg < 0].sum())
    vol_ratio = up_vol / down_vol if down_vol else 2.0

    trend = (
        12 * (last > sma200.iloc[-1])
        + 10 * (sma50.iloc[-1] > sma200.iloc[-1])
        + 8 * (last > sma50.iloc[-1])
        + 10 * (sma200.iloc[-1] > sma200.iloc[-21])
    )
    momentum = (
        10 * _clip01((rsi.iloc[-1] - 30) / 40)
        + 6 * (hist.iloc[-1] > 0)
        + 4 * (hist.iloc[-1] > hist.iloc[-6])
        + 10 * _clip01((r3m + 0.15) / 0.30)
    )
    rel = 20 * _clip01((rel3m + 0.10) / 0.20) if rel3m is not None else 10
    volume = 10 * _clip01((vol_ratio - 0.7) / 0.6)

    flags = []
    above200 = c > sma200
    if above200.iloc[-1] != above200.iloc[-6]:
        flags.append("reclaimed 200DMA this week" if above200.iloc[-1] else "lost 200DMA this week")
    cross = sma50 > sma200
    if cross.iloc[-1] != cross.iloc[-6]:
        flags.append("golden cross (50DMA over 200DMA)" if cross.iloc[-1] else "death cross (50DMA under 200DMA)")
    if rsi.iloc[-1] >= 75:
        flags.append(f"overbought (RSI {rsi.iloc[-1]:.0f})")
    if rsi.iloc[-1] <= 30:
        flags.append(f"oversold (RSI {rsi.iloc[-1]:.0f})")
    if last < support:
        flags.append("broke 20-day support")
    if last > resistance:
        flags.append("broke 20-day resistance")
    if last >= hi52 * 0.97:
        flags.append("within 3% of 52-week high")
    if last <= lo52 * 1.05:
        flags.append("within 5% of 52-week low")

    return {
        "score": round(float(trend + momentum + rel + volume), 1),
        "components": {"trend_40": float(trend), "momentum_30": round(float(momentum), 1),
                       "relative_strength_20": round(float(rel), 1), "volume_10": round(float(volume), 1)},
        "close": round(last, 2),
        "as_of": str(df.index[-1].date()),
        "week_return": round(_ret(c, 5), 4),
        "return_3m": round(r3m, 4),
        "rel_strength_3m": None if rel3m is None else round(rel3m, 4),
        "rsi14": round(float(rsi.iloc[-1]), 1),
        "macd_hist": round(float(hist.iloc[-1]), 3),
        "sma20": round(float(sma20.iloc[-1]), 2),
        "sma50": round(float(sma50.iloc[-1]), 2),
        "sma200": round(float(sma200.iloc[-1]), 2),
        "atr14": round(float(atr.iloc[-1]), 2),
        "high_52w": round(hi52, 2),
        "low_52w": round(lo52, 2),
        "levels": {"support": round(support, 2), "resistance": round(resistance, 2),
                   "atr_stop": round(last - atr_stop_multiple * float(atr.iloc[-1]), 2)},
        "flags": flags,
    }
