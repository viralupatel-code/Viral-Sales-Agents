#!/usr/bin/env python3
"""Share-of-volume model for Anakin AEO/GEO.

Question it answers: what does 25% of US hits and 20% of Europe hits mean in
hits/day, MRR, RPM and accounts, today and as the market grows?

Every input marked [ASSUMED] is a working assumption, not a measurement. Change
the numbers in INPUTS and re-run: `python3 share_model.py`. Pull the real values
listed in evaluation-framework.md section 6 before quoting any output.
"""

# ---- INPUTS ---------------------------------------------------------------
# Hits/day collected for AEO/GEO tracking, whole world, Dec 2026: (low, base, high)
# [ASSUMED] Built from named anchors (Peec ~1.3M/day, Bluefish 2-5M/day,
# BrightEdge ~0.23M/day, FTA Global 0.14-0.29M/day) plus ARR-scaled estimates
# for the rest. See findings doc section 2 for the build.
TIERS = {
    "T1 named platforms (top ~15)":        {"hits": (10e6, 16e6, 26e6), "outsourced": 0.40},
    "T2 long-tail platforms / API buyers": {"hits": (1.5e6, 3e6, 5e6),  "outsourced": 0.85},
    "T3 agencies / brands via API":        {"hits": (0.5e6, 1.5e6, 3e6), "outsourced": 0.90},
}
# Share of addressable hits by prompt locale (where the simulated user sits). [ASSUMED]
REGION = {"US": (0.60, 0.60, 0.55), "EU": (0.15, 0.22, 0.30)}  # (low, base, high) case
TARGET = {"US": 0.25, "EU": 0.20}          # the goal
ANAKIN_NOW = (1.0e6, 1.3e6, 2.5e6)          # hits/day, billed. [ASSUMED] 2-3M/day was
                                            # quoted on a call; billing implies ~1-1.6M.
ANNUAL_GROWTH = {"low": 2.0, "base": 3.0, "high": 5.0}   # market multiple per 12 months [ASSUMED]
BLENDED_PRICE_PER_1K = (1.0, 1.3, 2.0)      # $ per 1,000 hits [ASSUMED] list: $1 std, $3 ads, $4 Claude/Grok
PEAK_FACTOR = 3.0                           # peak RPM / average RPM; clients batch Fri-Sun [ASSUMED]
PUBLISHED_RPM_CEILING = 1500                # published on the llm-visibility page (Slack, 28 Oct)
# ---------------------------------------------------------------------------

def addressable(case):  # case = 0 low, 1 base, 2 high
    return sum(t["hits"][case] * t["outsourced"] for t in TIERS.values())

def total(case):
    return sum(t["hits"][case] for t in TIERS.values())

def fmt(n):
    return f"{n/1e6:.2f}M" if n >= 1e6 else f"{n/1e3:.0f}K"

def main():
    names = ["Low", "Base", "High"]
    print("### A. Market today (hits/day, world)\n")
    print("| Case | All AEO/GEO hits | Outsourced (addressable) | US | EU |")
    print("|---|---|---|---|---|")
    for c, n in enumerate(names):
        a = addressable(c)
        print(f"| {n} | {fmt(total(c))} | {fmt(a)} | {fmt(a*REGION['US'][c])} | {fmt(a*REGION['EU'][c])} |")

    print("\n### B. What 25% US + 20% EU means today (Dec 2026 market)\n")
    print("| Case | US target | EU target | Total needed | Anakin now (base 1.3M) | Gap multiple |")
    print("|---|---|---|---|---|---|")
    for c, n in enumerate(names):
        a = addressable(c)
        us = a * REGION["US"][c] * TARGET["US"]
        eu = a * REGION["EU"][c] * TARGET["EU"]
        need = us + eu
        print(f"| {n} | {fmt(us)} | {fmt(eu)} | {fmt(need)} | {fmt(ANAKIN_NOW[1])} | {need/ANAKIN_NOW[1]:.1f}x |")

    print("\n### C. Share today, by which Anakin baseline is true (base market)\n")
    a = addressable(1)
    print("| Anakin hits/day now | Share of world addressable |")
    print("|---|---|")
    for v in ANAKIN_NOW:
        print(f"| {fmt(v)} | {v/a*100:.0f}% |")

    print("\n### D. Hold the target as the market grows (base market, base split)\n")
    print("| Date | Growth case | Addressable | Needed (25% US + 20% EU) | Avg RPM | Peak RPM | x published ceiling |")
    print("|---|---|---|---|---|---|---|")
    for g, mult in ANNUAL_GROWTH.items():
        for months in (3, 12):
            m = a * mult ** (months / 12)
            need = m * (REGION["US"][1] * TARGET["US"] + REGION["EU"][1] * TARGET["EU"])
            avg_rpm = need / 1440
            peak = avg_rpm * PEAK_FACTOR
            label = "Mar 2027" if months == 3 else "Dec 2027"
            print(f"| {label} | {g} ({mult:.0f}x/yr) | {fmt(m)} | {fmt(need)} | {avg_rpm:,.0f} | {peak:,.0f} | {peak/PUBLISHED_RPM_CEILING:.1f}x |")

    print("\n### E. Consistency check: what does $150K MRR (Mar 2027 plan) imply?\n")
    print("| Blended $/1K | Hits/day for $150K MRR | Share of Mar-2027 addressable (base growth) |")
    print("|---|---|---|")
    mar = a * ANNUAL_GROWTH["base"] ** (3 / 12)
    for p in BLENDED_PRICE_PER_1K:
        hits = 150_000 / p * 1000 / 30
        print(f"| ${p:.2f} | {fmt(hits)} | {hits/mar*100:.0f}% |")

    print("\n### F. Account math: SMB route vs anchor route to close the Dec-2027 gap (base)\n")
    need_2027 = a * ANNUAL_GROWTH["base"] * (REGION["US"][1] * TARGET["US"] + REGION["EU"][1] * TARGET["EU"])
    gap = need_2027 - ANAKIN_NOW[1]
    smb = 5_000        # hits/day per SMB account [ASSUMED]: ~$400 MRR at ~$1.3/1K
    print(f"Gap to close by Dec 2027: {fmt(gap)} hits/day")
    print(f"- SMB route at {smb:,} hits/day per account: {gap/smb:,.0f} accounts")
    print(f"- Anchor route at 1.5M hits/day per anchor (Peec/Bluefish class): {gap/1.5e6:.1f} anchors")

if __name__ == "__main__":
    main()
