"""News: Google News RSS headlines per holding, with a transparent keyword sentiment score.

The keyword score is a first pass. The scheduled Claude run reads the headlines and can override
the score per stock (see `rescore` in cli.py) when the keywords get it wrong.
"""
from __future__ import annotations

import re
import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

from .data import _get, session

RSS_URL = "https://news.google.com/rss/search"

# (pattern, weight). Matched case-insensitively against the headline.
POSITIVE = [
    (r"\b(bags?|wins?|secures?|bagged|won|secured)\b.*\border", 1.0), (r"\border (win|inflow|book)\b", 0.6),
    (r"\bupgrade[sd]?\b", 1.0), (r"\b(buy|outperform|overweight|accumulate) (rating|call)\b", 0.8),
    (r"\btarget (raised|hiked|upped)\b|\braises? target\b|\bhikes? target\b", 0.8),
    (r"\brecord (high|profit|revenue|order)\b", 0.8), (r"\b52[- ]week high\b|\ball[- ]time high\b", 0.6),
    (r"\b(profit|pat|net income|revenue|ebitda)\b.*\b(jumps?|surges?|soars?|rises?|grows?|up)\b", 0.8),
    (r"\bbeats?\b.*\b(estimates?|expectations?)\b", 0.8),
    (r"\b(buyback|bonus issue|special dividend|stock split)\b", 0.6),
    (r"\b(approval|approves?|clearance|licen[cs]e granted)\b", 0.4),
    (r"\b(acquires?|acquisition|expansion|commissions?|capacity addition)\b", 0.3),
    (r"\b(rall(y|ies)|surges?|soars?|jumps?|zooms?|skyrockets?)\b", 0.4),
    (r"\b(turnaround|returns? to profit)\b", 0.6), (r"\bstake (hike|increase)\b|\bpromoter (buys|buying)\b", 0.6),
]
NEGATIVE = [
    (r"\bdowngrade[sd]?\b", -1.0), (r"\b(sell|underperform|underweight|reduce) (rating|call)\b", -0.8),
    (r"\btarget (cut|lowered|slashed|trimmed)\b|\bcuts? target\b|\btrim(s|ming)? .*target\b", -0.8),
    (r"\b52[- ]week low\b", -0.6),
    (r"\b(profit|pat|net income|revenue|ebitda|margin)\b.*\b(falls?|drops?|declines?|slumps?|plunges?|crash(es)?|halves|down)\b", -0.8),
    (r"\b(loss widens|net loss|misses?\b.*\bestimates?)", -0.8),
    (r"\b(probe|raid|search(es)? by|investigation|show[- ]cause|penalty|fined?|sebi order|ed case|fraud|default)\b", -1.0),
    (r"\b(resigns?|resignation|quits?)\b", -0.6), (r"\bpledge[ds]?\b", -0.5),
    (r"\b(ofs|offer for sale|block deal|stake sale|sells? stake|promoter sells?)\b", -0.5),
    (r"\b(plunges?|tumbles?|crash(es)?|slumps?|tanks?|sinks?|falls?|slides?|drops?)\b", -0.4),
    (r"\b(fire|explosion|accident|shutdown|strike)\b", -0.6), (r"\bcancel(s|led)?\b.*\b(order|contract)\b", -0.8),
]
TAGS = {
    "results": r"\b(q[1-4]|quarter|results?|earnings|pat|ebitda)\b",
    "order": r"\border\b|\bcontract\b",
    "broker view": r"\b(target|rating|upgrade|downgrade|buy|sell call|brokerage)\b",
    "corporate action": r"\b(dividend|bonus|split|buyback|rights issue|record date|demerger|merger)\b",
    "regulatory": r"\b(sebi|rbi|probe|penalty|order against|ed\b|cbi|court|tribunal|nclt)\b",
    "stake / deal": r"\b(ofs|stake|block deal|bulk deal|pledge|promoter|acquisition|qip)\b",
}


def headline_score(title: str) -> float:
    t = title.lower()
    s = sum(w for p, w in POSITIVE if re.search(p, t)) + sum(w for p, w in NEGATIVE if re.search(p, t))
    return max(-1.0, min(1.0, s))


def headline_tags(title: str) -> list[str]:
    t = title.lower()
    return [k for k, p in TAGS.items() if re.search(p, t)]


def clean_name(name: str) -> str:
    n = re.sub(r"\(.*?\)", "", name or "")
    n = re.sub(r"\b(ltd\.?|limited|pvt\.?)\s*$", "", n.strip(), flags=re.I)
    return re.sub(r"\s+", " ", n).strip(" .-")


def parse_rss(xml_text: str) -> list[dict]:
    root = ET.fromstring(xml_text)
    out = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        src_el = it.find("source")
        source = (src_el.text or "").strip() if src_el is not None else ""
        if source and title.endswith(" - " + source):
            title = title[: -len(source) - 3]
        try:
            ts = parsedate_to_datetime(it.findtext("pubDate") or "")
        except (TypeError, ValueError):
            ts = None
        out.append({"title": title, "link": (it.findtext("link") or "").strip(), "source": source,
                    "published": ts.astimezone(timezone.utc).isoformat() if ts else None})
    return out


def fetch_news(query: str, since: datetime, sess=None, max_items: int = 8) -> list[dict]:
    """Headlines for `query` published after `since` (aware datetime), newest first."""
    sess = sess or session()
    days = max(1, (datetime.now(timezone.utc) - since).days + 1)
    r = _get(sess, RSS_URL, params={"q": f"{query} when:{days}d", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"},
             tries=2)
    items = [i for i in parse_rss(r.text)
             if i["published"] and datetime.fromisoformat(i["published"]) >= since]
    seen, uniq = set(), []
    for i in sorted(items, key=lambda x: x["published"], reverse=True):
        key = re.sub(r"\W+", "", i["title"].lower())[:60]
        if key in seen:
            continue
        seen.add(key)
        i["score"] = headline_score(i["title"])
        i["tags"] = headline_tags(i["title"])
        uniq.append(i)
    return uniq[:max_items]


def news_score(items: list[dict]) -> float:
    """Aggregate -2..+2 from headline scores (diminishing weight beyond the first few)."""
    if not items:
        return 0.0
    ranked = sorted((i["score"] for i in items), key=abs, reverse=True)
    total = sum(s * (0.6 ** k) for k, s in enumerate(ranked))
    return round(max(-2.0, min(2.0, total * 1.2)), 2)


def build_query(name: str, override: str = "") -> str:
    if override:
        return override
    return f'"{clean_name(name)}"'


def polite_sleep(sec: float = 0.4):
    time.sleep(sec)


def since_previous_close(prev_trading_day) -> datetime:
    """News window starts at the previous session's close (15:30 IST), at least 24h back."""
    ist = timezone(timedelta(hours=5, minutes=30))
    start = datetime(prev_trading_day.year, prev_trading_day.month, prev_trading_day.day, 15, 30, tzinfo=ist)
    return min(start, datetime.now(timezone.utc) - timedelta(hours=24)).astimezone(timezone.utc)
