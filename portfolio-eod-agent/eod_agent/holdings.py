"""Holdings loading, plus conversion from a broker holdings statement (Zerodha Console format)."""
from __future__ import annotations

import csv
from dataclasses import dataclass, field
from pathlib import Path

COLUMNS = ["symbol", "isin", "name", "sector", "qty", "avg_cost", "verdict", "instrument",
           "yahoo_symbol", "news_query"]
SKIP_INSTRUMENTS = {"debt", "unlisted", "skip"}


@dataclass
class Holding:
    symbol: str
    isin: str = ""
    name: str = ""
    sector: str = ""
    qty: float = 0.0
    avg_cost: float = 0.0
    verdict: str = ""
    instrument: str = "equity"
    yahoo_symbol: str = ""
    news_query: str = ""
    extra: dict = field(default_factory=dict)

    @property
    def tracked(self) -> bool:
        return self.instrument.lower() not in SKIP_INSTRUMENTS


def _num(x) -> float:
    try:
        return float(str(x).replace(",", "").strip() or 0)
    except ValueError:
        return 0.0


def load_holdings(path: str | Path) -> list[Holding]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        r = {k.strip().lower(): (v or "").strip() for k, v in r.items() if k}
        if not r.get("symbol"):
            continue
        out.append(Holding(symbol=r["symbol"], isin=r.get("isin", ""), name=r.get("name", "") or r["symbol"],
                           sector=r.get("sector", ""), qty=_num(r.get("qty")), avg_cost=_num(r.get("avg_cost")),
                           verdict=r.get("verdict", ""), instrument=r.get("instrument", "") or "equity",
                           yahoo_symbol=r.get("yahoo_symbol", ""), news_query=r.get("news_query", "")))
    return out


def guess_instrument(symbol: str, sector: str, isin: str) -> str:
    s, sec = symbol.upper(), (sector or "").upper()
    if sec == "DEBT" or s.endswith(("-GS", "-F", "-SG", "-GB", "-N1", "-N2", "-N3")):
        return "debt"
    if sec == "UNLISTED" or not isin.upper().startswith("IN") or symbol.upper().startswith("INE"):
        return "unlisted"
    if sec == "ETF" or s.endswith("-E"):
        return "etf"
    if s.endswith(("-IV", "-RR")):
        return "reit_invit"
    if s.endswith(("-SM", "-ST", "-M")):
        return "sme"
    return "equity"


def from_statement(xlsx_path: str | Path, out_csv: str | Path, names: dict | None = None,
                   verdicts: dict | None = None) -> int:
    """Convert the 'Equity' sheet of a broker holdings statement into holdings.csv.

    Recognises a header row containing 'Symbol', 'ISIN', 'Quantity Available' and 'Average Price'.
    `names` / `verdicts` optionally map symbol -> company name / long-term verdict.
    """
    import openpyxl

    # read_only mode trusts the sheet's dimension tag, which some broker exports get wrong
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Equity"] if "Equity" in wb.sheetnames else wb.worksheets[0]
    hdr, rows = None, []
    for row in ws.iter_rows(values_only=True):
        cells = [("" if c is None else c) for c in row]
        texts = [str(c).strip() for c in cells]
        if hdr is None:
            if "Symbol" in texts and "Average Price" in texts:
                hdr = {t: i for i, t in enumerate(texts)}
            continue
        sym = texts[hdr["Symbol"]]
        if not sym:
            continue
        isin = texts[hdr.get("ISIN", 0)]
        sector = texts[hdr["Sector"]] if "Sector" in hdr else ""
        qty = cells[hdr.get("Quantity Available", 0)]
        rows.append({
            "symbol": sym, "isin": isin, "name": (names or {}).get(sym, sym), "sector": sector.title(),
            "qty": qty, "avg_cost": cells[hdr["Average Price"]], "verdict": (verdicts or {}).get(sym, ""),
            "instrument": guess_instrument(sym, sector, isin), "yahoo_symbol": "", "news_query": "",
        })
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(rows)
    return len(rows)
