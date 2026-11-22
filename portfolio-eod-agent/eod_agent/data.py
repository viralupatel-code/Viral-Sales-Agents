"""Market data: Yahoo Finance daily OHLCV (with symbol resolution) and NSE delivery data."""
from __future__ import annotations

import io
import json
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import pandas as pd
import requests

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
SEARCH_URL = "https://query2.finance.yahoo.com/v1/finance/search"
NSE_DELIV_URL = "https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{d}.csv"
BENCHMARK = "^NSEI"


def session() -> requests.Session:
    s = requests.Session()
    s.headers.update({"User-Agent": UA, "Accept": "application/json,text/csv,*/*"})
    return s


def _get(sess: requests.Session, url: str, params=None, tries: int = 3, timeout: int = 20):
    last = None
    for i in range(tries):
        try:
            r = sess.get(url, params=params, timeout=timeout)
            if r.status_code == 429:
                time.sleep(2 * (i + 1))
                continue
            r.raise_for_status()
            return r
        except requests.RequestException as e:  # network blip: back off and retry
            last = e
            time.sleep(1 + i)
    raise RuntimeError(f"GET failed {url}: {last}")


def parse_chart(payload: dict) -> tuple[pd.DataFrame, dict]:
    """Parse a Yahoo v8 chart payload into an OHLCV frame indexed by IST trading date."""
    chart = payload.get("chart") or {}
    if chart.get("error"):
        raise ValueError(str(chart["error"]))
    res = (chart.get("result") or [None])[0]
    if not res or not res.get("timestamp"):
        raise ValueError("empty chart result")
    q = res["indicators"]["quote"][0]
    idx = (pd.to_datetime(res["timestamp"], unit="s", utc=True)
           .tz_convert("Asia/Kolkata").normalize().tz_localize(None))
    df = pd.DataFrame({k: q.get(k) for k in ("open", "high", "low", "close", "volume")}, index=idx)
    df = df.apply(pd.to_numeric, errors="coerce").dropna(subset=["close"])
    df = df[~df.index.duplicated(keep="last")].sort_index()
    return df, res.get("meta", {})


def fetch_history(sess, yahoo_symbol: str, rng: str = "2y") -> tuple[pd.DataFrame, dict]:
    r = _get(sess, CHART_URL.format(sym=requests.utils.quote(yahoo_symbol, safe="^.")),
             params={"range": rng, "interval": "1d", "includeAdjustedClose": "true"})
    return parse_chart(r.json())


class PriceStore:
    """Fetches history and keeps a CSV cache so a failed fetch can fall back to yesterday's data."""

    def __init__(self, root: Path, sess=None):
        self.dir = Path(root) / "prices"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.sess = sess or session()

    def _path(self, sym: str) -> Path:
        return self.dir / (sym.replace("^", "_").replace("&", "_and_") + ".csv")

    def get(self, yahoo_symbol: str) -> tuple[pd.DataFrame, dict, str]:
        p = self._path(yahoo_symbol)
        try:
            df, meta = fetch_history(self.sess, yahoo_symbol)
            df.to_csv(p)
            return df, meta, "live"
        except Exception:
            if p.exists():
                return pd.read_csv(p, index_col=0, parse_dates=True), {}, "cache"
            raise


# ---------------------------------------------------------------- symbol resolution
class SymbolResolver:
    """Maps broker symbols (e.g. SILVERBEES-E, EFACTOR-SM) to Yahoo tickers; results cached."""

    SUFFIXES = ("-E", "-BL", "-BE", "-BZ", "-SM", "-ST", "-M", "-IV", "-RR", "-RL")

    def __init__(self, root: Path, sess=None):
        self.path = Path(root) / "symbol_map.json"
        self.sess = sess or session()
        self.map = json.loads(self.path.read_text()) if self.path.exists() else {}

    def save(self):
        self.path.write_text(json.dumps(self.map, indent=1, sort_keys=True))

    @classmethod
    def base(cls, broker_symbol: str) -> str:
        s = broker_symbol.strip().upper()
        for suf in cls.SUFFIXES:
            if s.endswith(suf):
                return s[: -len(suf)]
        return s

    def _works(self, ysym: str) -> bool:
        try:
            df, _ = fetch_history(self.sess, ysym, rng="5d")
            return len(df) > 0
        except Exception:
            return False

    def _search_isin(self, isin: str) -> str | None:
        try:
            r = _get(self.sess, SEARCH_URL, params={"q": isin, "quotesCount": 5, "newsCount": 0}, tries=2)
            quotes = r.json().get("quotes", [])
        except Exception:
            return None
        syms = [q.get("symbol") for q in quotes if q.get("symbol")]
        for pref in (".NS", ".BO"):
            for s in syms:
                if s.endswith(pref):
                    return s
        return syms[0] if syms else None

    def resolve(self, broker_symbol: str, isin: str = "", override: str = "") -> str | None:
        if override:
            return override
        hit = self.map.get(broker_symbol)
        if isinstance(hit, str):
            return hit
        if isinstance(hit, dict) and hit.get("retry_after", "") > date.today().isoformat():
            return None  # recently failed; retry later
        b = self.base(broker_symbol)
        found = None
        for cand in (f"{b}.NS", f"{b}.BO"):
            if self._works(cand):
                found = cand
                break
        if not found and isin:
            s = self._search_isin(isin)
            if s and self._works(s):
                found = s
        self.map[broker_symbol] = found or {
            "retry_after": (date.today() + timedelta(days=7)).isoformat()}
        return found


# ---------------------------------------------------------------- NSE delivery %
def _read_deliv_csv(text: str) -> pd.DataFrame:
    df = pd.read_csv(io.StringIO(text))
    df.columns = [c.strip() for c in df.columns]
    for col in ("SYMBOL", "SERIES"):
        df[col] = df[col].astype(str).str.strip()
    df["DELIV_PER"] = pd.to_numeric(df["DELIV_PER"].astype(str).str.strip(), errors="coerce")
    df["TTL_TRD_QNTY"] = pd.to_numeric(df["TTL_TRD_QNTY"], errors="coerce")
    return df[["SYMBOL", "SERIES", "TTL_TRD_QNTY", "DELIV_PER"]]


def delivery_stats(root: Path, trading_days: list[pd.Timestamp], sess=None, lookback: int = 20) -> dict:
    """{NSE symbol: {"deliv_pct": today, "deliv_avg20": avg of previous days}} from NSE full bhavcopy.

    Files are cached under data/nse/. Missing days (holidays, not yet published) are skipped.
    """
    sess = sess or session()
    sess.headers.setdefault("Referer", "https://www.nseindia.com/")
    cache = Path(root) / "nse"
    cache.mkdir(parents=True, exist_ok=True)
    frames = []
    for d in trading_days[-(lookback + 1):]:
        key = d.strftime("%d%m%Y")
        p = cache / f"sec_bhavdata_full_{key}.csv"
        if not p.exists():
            try:
                r = _get(sess, NSE_DELIV_URL.format(d=key), tries=2)
                p.write_text(r.text)
            except Exception:
                continue
        try:
            f = _read_deliv_csv(p.read_text())
            f["date"] = d
            frames.append(f)
        except Exception:
            continue
    if not frames:
        return {}
    all_ = pd.concat(frames)
    all_ = all_[all_["SERIES"].isin(["EQ", "BE", "BZ", "SM", "ST", "SG"])]
    last_day = max(f["date"].iloc[0] for f in frames)
    out = {}
    for sym, g in all_.groupby("SYMBOL"):
        g = g.sort_values("date")
        today = g[g["date"] == last_day]
        if today.empty:
            continue
        prior = g[g["date"] < last_day]["DELIV_PER"].dropna()
        out[sym] = {"deliv_pct": float(today["DELIV_PER"].iloc[-1]) if pd.notna(today["DELIV_PER"].iloc[-1]) else None,
                    "deliv_avg20": float(prior.mean()) if len(prior) else None,
                    "deliv_date": last_day.strftime("%Y-%m-%d")}
    return out


def today_ist() -> date:
    return datetime.now(timezone(timedelta(hours=5, minutes=30))).date()
