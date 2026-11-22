"""Technical indicators and the per-stock end-of-day feature snapshot."""
from __future__ import annotations

import math

import numpy as np
import pandas as pd


def sma(s: pd.Series, n: int) -> pd.Series:
    return s.rolling(n, min_periods=n).mean()


def ema(s: pd.Series, n: int) -> pd.Series:
    return s.ewm(span=n, adjust=False).mean()


def rsi(close: pd.Series, n: int = 14) -> pd.Series:
    """Wilder's RSI."""
    d = close.diff()
    up = d.clip(lower=0)
    dn = -d.clip(upper=0)
    au = up.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    ad = dn.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        out = 100 - 100 / (1 + au / ad)
    out = out.where(ad != 0, 100.0)
    out = out.where(~((au == 0) & (ad == 0)), 50.0)
    return out.where(au.notna())


def macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9):
    line = ema(close, fast) - ema(close, slow)
    sig = ema(line, signal)
    return line, sig, line - sig


def atr(high: pd.Series, low: pd.Series, close: pd.Series, n: int = 14) -> pd.Series:
    pc = close.shift(1)
    tr = pd.concat([high - low, (high - pc).abs(), (low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()


def obv(close: pd.Series, volume: pd.Series) -> pd.Series:
    return (np.sign(close.diff()).fillna(0) * volume).cumsum()


def _f(x) -> float | None:
    """float or None for NaN/missing values (keeps JSON clean)."""
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(x) or math.isinf(x) else x


def _ret(close: pd.Series, bars: int) -> float | None:
    if len(close) <= bars:
        return None
    return _f(close.iloc[-1] / close.iloc[-1 - bars] - 1)


def snapshot(df: pd.DataFrame, bench: pd.DataFrame | None = None) -> dict:
    """Compute the end-of-day feature set for the last bar of an OHLCV frame.

    df: DatetimeIndex, columns open/high/low/close/volume, oldest first.
    bench: same shape for the benchmark (e.g. Nifty 50) used for relative strength.
    """
    df = df.dropna(subset=["close"])
    if len(df) < 2:
        raise ValueError("need at least 2 bars")
    c, h, lo, v = df["close"], df["high"], df["low"], df["volume"].fillna(0)
    s20, s50, s200 = sma(c, 20), sma(c, 50), sma(c, 200)
    r = rsi(c)
    m_line, m_sig, m_hist = macd(c)
    a = atr(h, lo, c)
    ob = obv(c, v)

    last, prev = c.iloc[-1], c.iloc[-2]
    hist_prev = h.iloc[:-1]
    low_prev = lo.iloc[:-1]
    vol_prev20 = v.iloc[-21:-1]
    vol20 = vol_prev20.mean() if len(vol_prev20) else float("nan")
    hi22 = c.iloc[-22:].max()
    atr_now = a.iloc[-1]

    snap = {
        "date": df.index[-1].strftime("%Y-%m-%d"),
        "bars": int(len(df)),
        "close": _f(last),
        "prev_close": _f(prev),
        "open": _f(df["open"].iloc[-1]),
        "high": _f(h.iloc[-1]),
        "low": _f(lo.iloc[-1]),
        "chg_pct": _f(last / prev - 1) if prev else None,
        "gap_pct": _f(df["open"].iloc[-1] / prev - 1) if prev else None,
        "volume": _f(v.iloc[-1]),
        "vol_avg20": _f(vol20),
        "vol_ratio": _f(v.iloc[-1] / vol20) if vol20 and vol20 > 0 else None,
        "sma20": _f(s20.iloc[-1]),
        "sma50": _f(s50.iloc[-1]),
        "sma200": _f(s200.iloc[-1]),
        "sma50_prev": _f(s50.iloc[-2]),
        "sma200_prev": _f(s200.iloc[-2]),
        "rsi14": _f(r.iloc[-1]),
        "macd": _f(m_line.iloc[-1]),
        "macd_signal": _f(m_sig.iloc[-1]),
        "macd_hist": _f(m_hist.iloc[-1]),
        "macd_hist_prev": _f(m_hist.iloc[-2]),
        "atr14": _f(atr_now),
        "atr_pct": _f(atr_now / last) if last else None,
        "chandelier_stop": _f(hi22 - 3 * atr_now),
        "high20_prev": _f(hist_prev.iloc[-20:].max()),
        "low20_prev": _f(low_prev.iloc[-20:].min()),
        "high52_prev": _f(hist_prev.iloc[-252:].max()),
        "low52_prev": _f(low_prev.iloc[-252:].min()),
        "obv_slope20": _f(ob.iloc[-1] - ob.iloc[-21]) if len(ob) > 21 else None,
        "ret_1w": _ret(c, 5),
        "ret_1m": _ret(c, 21),
        "ret_3m": _ret(c, 63),
        "ret_1y": _ret(c, 250),
    }
    snap["pct_from_52h"] = _f(last / snap["high52_prev"] - 1) if snap["high52_prev"] else None
    if bench is not None and len(bench) > 63:
        bc = bench["close"].dropna()
        snap["bench_ret_1m"] = _ret(bc, 21)
        snap["bench_ret_3m"] = _ret(bc, 63)
        if snap["ret_3m"] is not None and snap["bench_ret_3m"] is not None:
            snap["rs_3m"] = snap["ret_3m"] - snap["bench_ret_3m"]
    return snap
