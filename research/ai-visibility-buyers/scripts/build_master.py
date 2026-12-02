#!/usr/bin/env python3
"""Merge segment CSVs and earlier AEO/GEO research into one deduped prospect list.

Usage:
    python3 build_master.py --segments DIR --prior DIR [--sdr DIR] --out DIR

Inputs
    --segments  folder of <segment-id>.csv files in the standard schema
    --prior     folder holding the earlier lists:
                  aeo_geo_landscape.csv  (research/ai-visibility-market/companies.csv)
                  adjacent_focus.csv     (research/aeo-geo-adjacent-accounts/focus-list.csv)
                  eval_targets.csv       (research/aeo-geo-competitive-evaluation/target-accounts.csv)
    --sdr       optional folder extracted from the "AEO Universe" sheet:
                  tam.csv (domain,bucket,owner_nov,owner_dec,exclusion)
                  excluded.csv (company,domain,reason_or_tab,notes)
                  dec_lists.csv (domain,sdr)
                The raw SDR extracts are internal and are not committed.

    --public    drop internal relationship data (eval_targets) and internal notes from
                the adjacent list. Use this for anything committed to git.

Outputs (in --out)
    companies.csv       every company, one row each, with outreach_status
    outreach-ready.csv  rows with outreach_status "Net new" and a domain
    summary.json        counts used in the README
"""
import argparse
import collections
import csv
import glob
import json
import os
import re

STD = ["company", "domain", "use_area", "sub_segment", "hq_country", "size_band",
       "what_they_do", "why_fit", "buyer_persona", "priority_tier", "linkedin_url",
       "x_handle", "evidence", "confidence", "source_url", "notes"]
OUT = ["company", "domain", "use_area", "sub_segment", "other_use_areas", "priority_tier",
       "confidence", "hq_country", "size_band", "what_they_do", "why_fit", "buyer_persona",
       "linkedin_url", "x_handle", "evidence", "source_url", "notes", "list_source",
       "anakin_relationship", "sdr_status", "flags", "outreach_status"]

CORE = "Core AEO/GEO platforms"
EMBED = "Embedded / white-label platforms"
PR = "Reputation, PR and citation (agencies and PR tech)"
AGENCY = "GEO/AEO and SEO agencies"
COMMERCE = "AI shopping and product visibility (commerce platforms and retailers)"
ADJ = "Adjacent web-data buyers (lead gen, intent, GTM)"

LANDSCAPE_MAP = {  # earlier segment letter -> (use_area, tier)
    "A": (CORE, "1"), "B": (CORE, "1"), "C": (CORE, "1"), "H": (CORE, "1"),
    "D": (EMBED, "1"), "E": (EMBED, "1"), "G": (EMBED, "1"),
    "F": (PR, "1"), "I": (AGENCY, "1"), "J": (EMBED, "2"), "K": (CORE, "3"),
}
ADJ_MAP = {
    "Adjacent: Platforms adding AI visibility": EMBED,
    "Adjacent: Commerce content and feeds": COMMERCE,
}
TIER_MAP = {"A": "1", "B": "2", "C": "3", "Farm": "1", "SDR-owned": "2"}
CONF_RANK = {"High": 0, "Medium": 1, "Low": 2, "": 3}


def norm_domain(d):
    d = (d or "").strip().lower()
    d = re.sub(r"^[a-z]+://", "", d)
    d = d.split("/")[0].split("?")[0].split("#")[0]
    if d.startswith("www."):
        d = d[4:]
    d = d.strip(". ")
    return d if "." in d and " " not in d else ""


def norm_name(n):
    n = (n or "").lower()
    n = re.sub(r"\(.*?\)", " ", n)
    n = re.sub(r"[^a-z0-9 ]", " ", n)
    n = re.sub(r"\b(inc|ltd|llc|gmbh|plc|corp|corporation|co|company|group|the|ag|sa|bv|limited)\b", " ", n)
    return re.sub(r"\s+", " ", n).strip()


def key_of(r):
    d = norm_domain(r.get("domain"))
    return ("d", d) if d else ("n", norm_name(r.get("company")))


COUNTRY_ALIASES = {
    "us": "United States", "usa": "United States", "u.s.": "United States",
    "united states of america": "United States", "uk": "United Kingdom",
    "england": "United Kingdom", "scotland": "United Kingdom", "great britain": "United Kingdom",
    "korea": "South Korea", "republic of korea": "South Korea", "uae": "United Arab Emirates",
    "": "",
}


def clean_country(c):
    c = (c or "").strip()
    return COUNTRY_ALIASES.get(c.lower(), c)


def country_of(hq):
    if not hq:
        return ""
    last = hq.split(",")[-1].strip()
    return {"US": "United States", "USA": "United States", "UK": "United Kingdom"}.get(last, last)


def load_segments(folder):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "*.csv"))):
        seg = os.path.splitext(os.path.basename(f))[0]
        with open(f, newline="", encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                if not (r.get("company") or "").strip():
                    continue
                row = {k: (r.get(k) or "").strip() for k in STD}
                row["list_source"] = f"New research Dec 2026 ({seg})"
                rows.append(row)
    return rows


def load_prior(folder):
    rows = []
    p = os.path.join(folder, "aeo_geo_landscape.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            seg = r["Segment"]
            letter = seg[:1]
            use_area, tier = LANDSCAPE_MAP.get(letter, (CORE, "2"))
            lists = int(r.get("Lists (count)") or 0)
            notes = "; ".join(x for x in [r.get("Status"), r.get("Latest round / deal"), r.get("Notes")] if x)
            rows.append({
                "company": r["Company"], "domain": r["Website"], "use_area": use_area,
                "sub_segment": seg, "hq_country": country_of(r.get("HQ")), "size_band": "",
                "what_they_do": (r.get("What it does") or "")[:300],
                "why_fit": "Collects AI answers for its own customers; needs multi-engine, multi-country answer and citation data at volume",
                "buyer_persona": "Founder/CTO; VP Engineering; Head of Data",
                "priority_tier": tier, "linkedin_url": "", "x_handle": "",
                "evidence": "Market maps: " + (r.get("Listed in") or "own research"),
                "confidence": "High" if lists >= 2 else "Medium",
                "source_url": r.get("Source URL", ""), "notes": notes[:400],
                "list_source": "Prior: AI-visibility landscape (30 Nov 2026)",
            })
    p = os.path.join(folder, "adjacent_focus.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            rows.append({
                "company": r["company"], "domain": r["domain"],
                "use_area": ADJ_MAP.get(r["bucket"], ADJ), "sub_segment": r["bucket"],
                "hq_country": r.get("region", ""), "size_band": "",
                "what_they_do": r.get("what_they_do", ""), "why_fit": r.get("why_fit", ""),
                "buyer_persona": r.get("buyer_persona", ""),
                "priority_tier": TIER_MAP.get(r.get("tier", ""), "2"),
                "linkedin_url": "", "x_handle": "", "evidence": r.get("domain_check", ""),
                "confidence": "High", "source_url": r.get("evidence", ""),
                "notes": r.get("flag", ""),
                "list_source": "Prior: adjacent focus list (1 Dec 2026)",
            })
    return rows


def load_relationships(folder):
    rel = {}
    p = os.path.join(folder, "eval_targets.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            rel[norm_name(r["account"])] = r.get("anakin_status", "")
    return rel


def load_sdr(folder):
    tam, excl, dec = {}, {}, {}
    if not folder:
        return tam, excl, dec
    p = os.path.join(folder, "tam.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            d = norm_domain(r.get("domain"))
            if d:
                tam[d] = r
    p = os.path.join(folder, "excluded.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            d = norm_domain(r.get("domain"))
            k = ("d", d) if d else ("n", norm_name(r.get("company")))
            if k[1]:
                excl[k] = r
    p = os.path.join(folder, "dec_lists.csv")
    if os.path.exists(p):
        for r in csv.DictReader(open(p, newline="", encoding="utf-8")):
            d = norm_domain(r.get("domain"))
            if d:
                dec[d] = r.get("sdr", "")
    return tam, excl, dec


def better(a, b):
    """True if row a should be the primary over row b."""
    ta, tb = int(a.get("priority_tier") or 3), int(b.get("priority_tier") or 3)
    if ta != tb:
        return ta < tb
    ca, cb = CONF_RANK.get(a.get("confidence", ""), 3), CONF_RANK.get(b.get("confidence", ""), 3)
    if ca != cb:
        return ca < cb
    return a["list_source"].startswith("New") and not b["list_source"].startswith("New")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--segments", required=True)
    ap.add_argument("--prior", required=True)
    ap.add_argument("--sdr")
    ap.add_argument("--out", required=True)
    ap.add_argument("--public", action="store_true",
                    help="drop internal relationship data and internal notes (use for committed outputs)")
    a = ap.parse_args()

    rows = load_prior(a.prior) + load_segments(a.segments)
    rel = {} if a.public else load_relationships(a.prior)
    if a.public:
        for r in rows:
            if r["list_source"].startswith("Prior: adjacent"):
                r["notes"] = ""
    tam, excl, dec = load_sdr(a.sdr)

    groups = collections.OrderedDict()
    for r in rows:
        r["domain"] = norm_domain(r.get("domain"))
        k = key_of(r)
        if not k[1]:
            continue
        groups.setdefault(k, []).append(r)

    out = []
    for k, grp in groups.items():
        prim = grp[0]
        for r in grp[1:]:
            if better(r, prim):
                prim = r
        m = dict(prim)
        for r in grp:  # fill blanks from the other rows
            for c in ("linkedin_url", "x_handle", "hq_country", "size_band", "what_they_do", "buyer_persona", "source_url"):
                if not m.get(c) and r.get(c):
                    m[c] = r[c]
        m["other_use_areas"] = "; ".join(sorted({r["use_area"] for r in grp} - {m["use_area"]}))
        m["list_source"] = "; ".join(sorted({r["list_source"] for r in grp}))
        m["anakin_relationship"] = rel.get(norm_name(m["company"]), "")
        m["hq_country"] = clean_country(m.get("hq_country"))

        notes_all = " ".join(r.get("notes", "") for r in grp).lower()
        flags = []
        if re.search(r"competitor|reseller", notes_all):
            flags.append("Competitor/reseller")
        if re.search(r"acquired|acquisition", notes_all):
            flags.append("Acquired")
        hq = (m.get("hq_country") or "").lower()
        if "india" in hq or "india hq" in notes_all or "ae rule" in notes_all:
            flags.append("AE rule: India HQ")
        if "russia" in hq or "sanctions" in notes_all:
            flags.append("Sanctions check")
        if re.search(r"existing (anakin )?(customer|relationship|account)|wire account|farm", notes_all):
            flags.append("Existing relationship")
        m["flags"] = "; ".join(dict.fromkeys(flags))

        d = m["domain"]
        t = tam.get(d) if d else None
        ex = excl.get(("d", d)) if d else None
        ex = ex or excl.get(("n", norm_name(m["company"])))
        sdr = ""
        if t:
            sdr = (f"In SDR TAM ({t.get('bucket', '')}); Nov owner {t.get('owner_nov') or '-'}; "
                   f"Dec owner {t.get('owner_dec') or 'unassigned'}")
            if t.get("exclusion"):
                sdr += f"; exclusion: {t['exclusion']}"
        if d and d in dec:
            sdr = (sdr + "; " if sdr else "") + f"In Dec list: {dec[d]}"
        if ex:
            sdr = (sdr + "; " if sdr else "") + f"Excluded tab: {ex.get('reason_or_tab', '')}"
        m["sdr_status"] = sdr

        relx = (m["anakin_relationship"] or "").lower()
        if ex and "client" in (ex.get("reason_or_tab", "").lower()):
            status = "Client: do not cold email"
        elif "customer" in relx or "Existing relationship" in m["flags"]:
            status = "Existing relationship: route to account owner"
        elif ex:
            status = "Excluded: check reason"
        elif t or (d and d in dec):
            status = "SDR list: coordinate with owner"
        elif "AE rule: India HQ" in m["flags"]:
            status = "Hold: AE rule (India HQ)"
        elif "Sanctions check" in m["flags"]:
            status = "Hold: sanctions check"
        elif not d:
            status = "Needs domain"
        elif not a.sdr:
            status = "Not yet checked against SDR lists"
        else:
            status = "Net new"
        m["outreach_status"] = status
        out.append({c: m.get(c, "") for c in OUT})

    out.sort(key=lambda r: (r["use_area"], int(r["priority_tier"] or 3), CONF_RANK.get(r["confidence"], 3), r["company"].lower()))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "companies.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=OUT)
        w.writeheader()
        w.writerows(out)
    ready = [r for r in out if r["outreach_status"] in ("Net new", "Not yet checked against SDR lists")]
    with open(os.path.join(a.out, "outreach-ready.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=OUT)
        w.writeheader()
        w.writerows(ready)

    summ = {
        "input_rows": len(rows), "companies": len(out), "outreach_ready": len(ready),
        "by_use_area": collections.Counter(r["use_area"] for r in out).most_common(),
        "by_use_area_tier": {f"{u}|{t}": n for (u, t), n in collections.Counter((r["use_area"], r["priority_tier"]) for r in out).items()},
        "by_status": collections.Counter(r["outreach_status"] for r in out).most_common(),
        "by_country": collections.Counter(r["hq_country"] or "Unknown" for r in out).most_common(15),
        "by_list_source": collections.Counter(r["list_source"] for r in out).most_common(),
        "ready_by_use_area": collections.Counter(r["use_area"] for r in ready).most_common(),
        "with_linkedin": sum(1 for r in out if r["linkedin_url"]),
        "with_x": sum(1 for r in out if r["x_handle"]),
    }
    with open(os.path.join(a.out, "summary.json"), "w") as fh:
        json.dump(summ, fh, indent=1)
    print(json.dumps({k: summ[k] for k in ("input_rows", "companies", "outreach_ready", "by_use_area", "by_status")}, indent=1))


if __name__ == "__main__":
    main()
