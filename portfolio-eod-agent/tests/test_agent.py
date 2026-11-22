import json
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd
import pytest

from eod_agent import cli, data as D, news as N
from eod_agent.indicators import rsi, snapshot
from eod_agent.scoring import composite, label_for

# Real Yahoo v8 payload shape (CMSINFO.NS, 5 sessions to 20-Nov-2026), trimmed.
YAHOO_SAMPLE = {"chart": {"result": [{"meta": {"symbol": "CMSINFO.NS", "longName": "CMS Info Systems Limited"},
    "timestamp": [1794800700, 1794887100, 1794973500, 1795059900, 1795146300],
    "indicators": {"quote": [{"close": [212.0, 210.48, 205.35, 204.6, 203.39],
                              "high": [215.9, 213.72, 212.41, 207.71, 206.65],
                              "volume": [648015, 644212, 555553, 391286, 882911],
                              "open": [214.53, 212.7, 208.63, 205.35, 204.6],
                              "low": [210.02, 210.11, 205.0, 203.67, 201.24]}]}}], "error": None}}

RSS_SAMPLE = """<?xml version="1.0"?><rss><channel><title>x</title>
<item><title>CMS Info Systems Share Price Target: Jefferies Rs 315 Buy - Univest</title>
<link>https://news.google.com/a</link><pubDate>Thu, 19 Nov 2026 09:53:00 GMT</pubDate><source url="u">Univest</source></item>
<item><title>CMS Info Systems Q2 FY27: net profit falls 12% - MarketsMojo</title>
<link>https://news.google.com/b</link><pubDate>Thu, 19 Nov 2026 08:10:28 GMT</pubDate><source url="u">MarketsMojo</source></item>
</channel></rss>"""


def frame(closes, vols=None, start="2025-01-01"):
    closes = np.asarray(closes, dtype=float)
    idx = pd.bdate_range(start, periods=len(closes))
    vols = np.full(len(closes), 1e5) if vols is None else np.asarray(vols, dtype=float)
    return pd.DataFrame({"open": closes * 0.995, "high": closes * 1.01, "low": closes * 0.99,
                         "close": closes, "volume": vols}, index=idx)


def test_parse_chart_real_shape():
    df, meta = D.parse_chart(YAHOO_SAMPLE)
    assert list(df.index.strftime("%Y-%m-%d")) == ["2026-11-16", "2026-11-17", "2026-11-18", "2026-11-19", "2026-11-20"]
    assert df["close"].iloc[-1] == pytest.approx(203.39)
    assert meta["longName"].startswith("CMS")


def test_parse_rss_and_sentiment():
    items = N.parse_rss(RSS_SAMPLE)
    assert items[0]["title"] == "CMS Info Systems Share Price Target: Jefferies Rs 315 Buy"
    assert items[0]["source"] == "Univest"
    assert N.headline_score("Brokerage upgrades XYZ to buy, target raised") > 0
    assert N.headline_score("XYZ Q2 net profit falls 50%; shares tumble") < 0
    assert N.headline_score("SEBI probe into promoter") < 0
    assert "results" in N.headline_tags("XYZ Q2 results: PAT up 20%")


def test_rsi_bounds():
    up = pd.Series(np.linspace(100, 200, 60))
    assert rsi(up).iloc[-1] == pytest.approx(100.0)
    flat = pd.Series(np.full(60, 100.0))
    assert rsi(flat).iloc[-1] == pytest.approx(50.0)


def test_uptrend_breakout_on_volume_is_bullish():
    closes = list(np.linspace(100, 160, 260)) + [168]
    vols = [1e5] * 260 + [3e5]
    s = snapshot(frame(closes, vols))
    assert s["vol_ratio"] == pytest.approx(3.0, rel=0.01)
    c = composite(s, news=1.0, verdict="BUY MORE")
    assert c["label"] == "STRONG BULLISH"
    kinds = {a["type"] for a in c["alerts"]}
    assert {"52w_high", "volume_spike", "big_move"} <= kinds
    assert c["action"].startswith("Add")


def test_downtrend_breakdown_is_bearish_and_flags_stop():
    closes = list(np.linspace(200, 120, 260)) + [108]
    vols = [1e5] * 260 + [2.5e5]
    c = composite(snapshot(frame(closes, vols)), news=-1.0, verdict="HOLD")
    assert c["label"] == "STRONG BEARISH"
    kinds = {a["type"] for a in c["alerts"]}
    assert "52w_low" in kinds and "stop_breach" in kinds
    assert c["action"].startswith("Review")


def test_relative_strength_and_labels():
    stock = frame(np.linspace(100, 130, 120))
    bench = frame(np.linspace(100, 102, 120))
    s = snapshot(stock, bench)
    assert s["rs_3m"] > 0.05
    assert label_for(0) == "NEUTRAL" and label_for(-50) == "STRONG BEARISH"


def test_short_history_does_not_crash():
    s = snapshot(frame([10, 11, 10.5]))
    c = composite(s)
    assert c["label"] in {"NEUTRAL", "BULLISH", "BEARISH", "STRONG BULLISH", "STRONG BEARISH"}


def test_symbol_base_and_instrument():
    from eod_agent.holdings import guess_instrument
    assert D.SymbolResolver.base("SILVERBEES-E") == "SILVERBEES"
    assert D.SymbolResolver.base("EFACTOR-SM") == "EFACTOR"
    assert D.SymbolResolver.base("ARE&M") == "ARE&M"
    assert guess_instrument("754GS2036-GS", "DEBT", "IN0020220029") == "debt"
    assert guess_instrument("INE0Y9J01020", "UNLISTED", "") == "unlisted"


def test_end_to_end_offline(tmp_path, monkeypatch):
    """Full `run` + `rescore` with the network layer stubbed."""
    rng = np.random.default_rng(7)
    series = {
        "^NSEI": frame(25000 + np.cumsum(rng.normal(5, 80, 300))),
        "UPCO.NS": frame(list(np.linspace(100, 150, 299)) + [158], [1e5] * 299 + [3e5]),
        "DOWNCO.NS": frame(list(np.linspace(300, 200, 299)) + [185], [1e5] * 299 + [2.2e5]),
    }

    def fake_fetch(sess, sym, rng="2y"):
        if sym not in series:
            raise ValueError("no such symbol")
        return series[sym].copy(), {"longName": sym}

    monkeypatch.setattr(D, "fetch_history", fake_fetch)
    monkeypatch.setattr(D, "delivery_stats", lambda *a, **k: {})
    now = datetime.now(timezone.utc).isoformat()
    monkeypatch.setattr(N, "fetch_news", lambda q, since, **k: [
        {"title": "UpCo bags large order", "link": "l", "source": "s", "published": now,
         "score": 1.0, "tags": ["order"]}] if "Up" in q else [])
    monkeypatch.setattr(N, "polite_sleep", lambda *a: None)

    h = tmp_path / "holdings.csv"
    h.write_text("symbol,isin,name,sector,qty,avg_cost,verdict,instrument,yahoo_symbol,news_query\n"
                 "UPCO,,Up Co,Tech,100,90,BUY MORE,equity,,\n"
                 "DOWNCO,,Down Co,Infra,50,320,HOLD,equity,,\n"
                 "GHOST,,Ghost Ltd,X,10,10,,equity,,\n"
                 "754GS2036-GS,,Bond,DEBT,1000,100,,debt,,\n")
    out = tmp_path / "reports"
    rc = cli.main(["run", "--holdings", str(h), "--out", str(out), "--data-dir", str(tmp_path / "data"),
                   "--workers", "2"])
    assert rc == 0
    latest = out / "latest"
    sm = json.loads((latest / "summary.json").read_text())
    sig = {s["symbol"]: s for s in json.loads((latest / "signals.json").read_text())}
    assert sig["UPCO"]["label"] in ("BULLISH", "STRONG BULLISH")
    assert sig["DOWNCO"]["label"] in ("BEARISH", "STRONG BEARISH")
    assert sig["GHOST"]["label"] == "NO DATA" and "754GS2036-GS" not in sig
    assert sm["day_pnl"] == round(100 * 8 + 50 * -15)
    assert "UPCO" in sm["push_text"] or "DOWNCO" in sm["push_text"]
    assert (latest / "report.html").read_text().count("<tr>") > 3

    ov = tmp_path / "ov.json"
    ov.write_text(json.dumps({"DOWNCO": {"news_score": 2, "note": "Large order win confirmed"}}))
    assert cli.main(["rescore", "--report-dir", str(latest), "--overrides", str(ov)]) == 0
    sig2 = {s["symbol"]: s for s in json.loads((out / "latest" / "signals.json").read_text())}
    assert sig2["DOWNCO"]["score"] > sig["DOWNCO"]["score"]
    assert sig2["DOWNCO"]["reasons"][0].startswith("News (reviewed)")
