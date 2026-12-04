"""Offline tests for the engine: metrics, rule evaluation, aggregation, decision. No network.

Run from stock-review/:  python -m pytest tests -q
"""
import copy
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
import yaml

from review import data, decide, metrics, principles
from run_weekly import data_quality

ROOT = Path(__file__).parents[1]
REG = principles.load(ROOT / "principles")
CAT = principles.load_catalog(ROOT / "data_catalog.yaml")
CFG = yaml.safe_load((ROOT / "config.yaml").read_text())
UNITS = {n: s["unit"] for n, s in CAT["metrics"].items()}
VERDICTS = CFG["policy"]["verdicts"]
COMPUTED = set(metrics.TECHNICAL + metrics.FUNDAMENTAL)
YEARS = pd.to_datetime(["2026-03-31", "2025-03-31", "2024-03-31", "2023-03-31"])


# ------------------------------------------------------------------------------ fixtures

def price_frame(drift: float, n: int = 320) -> pd.DataFrame:
    """A steady trend with a small wiggle; volume is heavier on days that move with the trend."""
    step = drift + 0.004 * np.sin(np.arange(n))
    close = 100 * np.cumprod(1 + step)
    volume = 1e6 + 5e5 * (step * np.sign(drift) > 0)
    return pd.DataFrame({"Open": close, "High": close * 1.01, "Low": close * 0.99, "Close": close, "Volume": volume},
                        index=pd.bdate_range(end="2026-12-04", periods=n))


def frame(rows: dict) -> pd.DataFrame:
    return pd.DataFrame(rows, index=YEARS).T


def healthy_statements() -> dict:
    return {
        "income": frame({"Total Revenue": [1200, 1000, 900, 800], "Gross Profit": [480, 390, 340, 300],
                         "EBIT": [240, 190, 160, 140], "Net Income": [150, 120, 100, 90],
                         "Interest Expense": [20, 20, 20, 20]}),
        "balance": frame({"Total Assets": [1000, 900, 850, 800], "Current Assets": [400, 340, 320, 300],
                          "Current Liabilities": [200, 190, 180, 170], "Long Term Debt": [100, 120, 130, 140],
                          "Total Debt": [150, 170, 180, 190], "Stockholders Equity": [600, 520, 470, 430],
                          "Ordinary Shares Number": [100, 100, 100, 100]}),
        "cashflow": frame({"Operating Cash Flow": [180, 130, 110, 95], "Free Cash Flow": [120, 80, 70, 60]}),
        "ttm_income": None,
    }


def bundle(statements, snapshot=None) -> dict:
    return {"statements": statements, "snapshot": snapshot or {}, "shares": 100.0, "fx_to_fin": 1.0}


def evaluated(domain: str, m: dict, kind: str = "operating") -> dict:
    ev = principles.evaluate(REG[domain], m, kind, UNITS, VERDICTS)
    ev["metrics"] = m
    return ev


def holding(tech, fund, kind="operating", pnl=0.05, weight=0.05) -> dict:
    return {"technical": tech, "fundamental": fund, "kind": kind, "pnl_pct": pnl, "weight": weight}


TODAY = date(2026, 12, 4)
UP = metrics.technical(price_frame(0.002), price_frame(0.0005), 2.0)
DOWN = metrics.technical(price_frame(-0.002), price_frame(0.0005), 2.0)
GOOD, _ = metrics.fundamental(bundle(healthy_statements()), close=30.0)


# ------------------------------------------------------------------------------ registry

def test_shipped_registry_is_valid_and_matches_the_code():
    errors, _ = principles.validate(REG, CAT, COMPUTED)
    assert errors == []


def test_validation_catches_a_broken_registry():
    reg = copy.deepcopy(REG)
    reg["fundamental"][0]["rule"]["metric"] = "no_such_metric"
    reg["fundamental"][1]["applies_to"] = "utilities"
    flag = next(p for p in reg["technical"] if p["role"] == "flag")
    flag["message"] = "see {roe:.0%}"
    errors, _ = principles.validate(reg, CAT, COMPUTED)
    text = "\n".join(errors)
    assert "no_such_metric" in text and "applies_to" in text and "message may only show" in text
    errors, _ = principles.validate(REG, CAT, COMPUTED | {"extra_metric"})
    assert any("extra_metric" in e for e in errors)


def test_every_scored_domain_has_weights_for_the_kinds_it_claims():
    for kind in ("operating", "lender"):
        assert any(p["role"] == "score" and principles.applies(p, kind) for p in REG["fundamental"])
    for kind in ("insurer", "fund"):  # judged, not scored, on fundamentals
        assert not any(p["role"] == "score" and principles.applies(p, kind) for p in REG["fundamental"])


# --------------------------------------------------------------------------------- rules

def test_linear_rule_interpolates_and_clips_in_both_directions():
    higher_better = {"type": "linear", "metric": "x", "bad": 0.08, "good": 0.20}
    assert principles.run_rule(higher_better, {"x": 0.14}) == pytest.approx(50)
    assert principles.run_rule(higher_better, {"x": 0.50}) == 100
    assert principles.run_rule(higher_better, {"x": -1.0}) == 0
    lower_better = {"type": "linear", "metric": "x", "bad": 45, "good": 15, "nonpositive": "worst"}
    assert principles.run_rule(lower_better, {"x": 30}) == pytest.approx(50)
    assert principles.run_rule(lower_better, {"x": 10}) == 100
    assert principles.run_rule(lower_better, {"x": -5}) == 0  # a negative P/E is a loss, not a bargain


def test_missing_data_is_never_a_pass_or_a_fail():
    assert principles.run_rule({"type": "linear", "metric": "x", "bad": 0, "good": 1}, {"x": None}) is None
    assert principles.run_rule({"type": "compare", "left": "a", "op": ">", "right": "b"}, {"a": 1.0, "b": None}) is None
    assert principles.run_rule({"type": "compare", "left": "a", "op": ">", "right": 0}, {"a": float("nan")}) is None


def test_score_renormalises_over_available_weight_and_reports_coverage():
    plist = [
        {"id": "F-1", "name": "a", "role": "score", "category": "c", "weight": 30, "rule": {"type": "linear", "metric": "a", "bad": 0, "good": 1}},
        {"id": "F-2", "name": "b", "role": "score", "category": "c", "weight": 10, "rule": {"type": "linear", "metric": "b", "bad": 0, "good": 1}},
    ]
    ev = principles.evaluate(plist, {"a": 0.8, "b": None}, "operating", {}, VERDICTS)
    assert ev["score"] == pytest.approx(80) and ev["coverage"] == pytest.approx(0.75)
    assert [r["verdict"] for r in ev["principles"]] == ["pass", "no data"]
    assert ev["scored_ids"] == ["F-1"]


# ------------------------------------------------------------------------------- metrics

def test_fundamental_metrics_from_known_statements():
    assert GOOD["roe"] == pytest.approx(150 / 560, abs=1e-4)
    assert GOOD["roce"] == pytest.approx(240 / 800, abs=1e-4)
    assert GOOD["roa"] == pytest.approx(150 / 950, abs=1e-4)
    assert GOOD["equity_to_assets"] == pytest.approx(0.60, abs=1e-4)
    assert GOOD["revenue_growth_fy"] == pytest.approx(0.20, abs=1e-4)
    assert GOOD["earnings_growth_fy"] == pytest.approx(0.25, abs=1e-4)
    assert GOOD["debt_to_equity"] == pytest.approx(0.25, abs=1e-4)
    assert GOOD["interest_coverage"] == pytest.approx(12.0)
    assert GOOD["cash_conversion"] == pytest.approx(420 / 370, abs=1e-4)
    assert GOOD["piotroski_tests"] == 9 and GOOD["piotroski_ratio"] == pytest.approx(1.0)
    assert GOOD["earnings_cagr_3y"] == pytest.approx((150 / 90) ** (1 / 3) - 1, abs=1e-4)
    assert GOOD["pe_ttm"] == pytest.approx(20.0)             # 30 x 100 shares / 150
    assert GOOD["peg"] == pytest.approx(20 / 18.56, abs=1e-2)
    assert GOOD["fcf_yield"] == pytest.approx(90 / 3000, abs=1e-4)
    assert GOOD["price_to_book"] == pytest.approx(5.0)
    assert GOOD["revenue_growth_q"] is None                  # no snapshot supplied


def test_trailing_income_is_preferred_and_a_loss_gives_a_negative_pe():
    st = healthy_statements()
    st["ttm_income"] = pd.DataFrame({pd.Timestamp("2026-09-30"): {"Net Income": -60.0}})
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["pe_ttm"] == pytest.approx(-50.0) and m["peg"] is None


def test_valuation_is_not_computed_when_the_currency_or_the_share_count_is_unknown():
    for gap in ({"fx_to_fin": None}, {"shares": None}):
        m, _ = metrics.fundamental(bundle(healthy_statements()) | gap, close=30.0)
        assert m["roe"] is not None                              # the statements still speak for themselves
        assert [m[k] for k in ("pe_ttm", "peg", "fcf_yield", "price_to_book")] == [None] * 4


def test_market_value_is_converted_into_the_currency_of_the_statements():
    m, _ = metrics.fundamental(bundle(healthy_statements()) | {"fx_to_fin": 32.0}, close=30.0)
    assert m["pe_ttm"] == pytest.approx(20.0 * 32) and m["price_to_book"] == pytest.approx(5.0 * 32)


def test_shrinking_earnings_have_no_growth_to_pay_for():
    st = healthy_statements()
    st["income"].loc["Net Income"] = [80, 120, 100, 90]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["earnings_cagr_3y"] < 0 and m["peg"] == 99.0


def test_piotroski_counts_only_tests_that_have_data():
    st = healthy_statements()
    st["income"].loc["Gross Profit"] = [300, 390, 340, 300]        # margin now falls -> one failure
    st["balance"] = st["balance"].drop(index="Long Term Debt")     # leverage test has no data
    s = metrics.Statements(st["income"], st["balance"], st["cashflow"])
    assert metrics.piotroski(s) == (7, 8)


def test_a_value_missing_in_the_latest_year_is_not_borrowed_from_an_older_one():
    st = healthy_statements()
    st["income"].loc["Interest Expense"] = [np.nan, 20, 20, 20]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] is None


def test_negative_equity_gives_no_return_on_equity_but_still_shows_as_thin_capital():
    st = healthy_statements()
    st["balance"].loc["Stockholders Equity"] = [-50, 520, 470, 430]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["roe"] is None and m["price_to_book"] is None and m["equity_to_assets"] == pytest.approx(-0.05)


def test_a_company_with_more_cash_than_debt_is_not_failed_on_interest_cover():
    st = healthy_statements()
    st["income"].loc["EBIT"] = [-30, 190, 160, 140]                       # a loss-making year
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == pytest.approx(-1.5)
    assert any("F-STR-G" in g for g in evaluated("fundamental", m)["gates_failed"])
    st["balance"].loc["Cash And Cash Equivalents"] = [400, 300, 250, 200]  # against total debt of 150
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == metrics.NO_CONSTRAINT and evaluated("fundamental", m)["gates_failed"] == []
    st["balance"].loc["Cash And Cash Equivalents"] = [100, 300, 250, 200]  # less cash than debt: the test applies again
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == pytest.approx(-1.5)


def test_kind_is_read_from_how_the_company_reports():
    st = healthy_statements()
    assert metrics.kind_of(st, "EQUITY") == "operating"
    lender = {"income": st["income"].drop(index="EBIT"), "balance": st["balance"].drop(index="Current Liabilities")}
    assert metrics.kind_of(lender, "EQUITY") == "lender"
    insurer = {"income": st["income"], "balance": st["balance"].drop(index="Current Liabilities")}
    assert metrics.kind_of(insurer, "EQUITY") == "insurer"
    assert metrics.kind_of({}, "ETF") == "fund"
    assert metrics.kind_per_source({"industry": "Credit Services"}) == "lender"
    assert metrics.kind_per_source({"industry": "Insurance - Life"}) == "insurer"
    assert metrics.kind_per_source({"industry": "Asset Management"}) is None


def test_technical_metrics_follow_the_trend():
    assert UP["close"] > UP["sma50"] > UP["sma200"] > UP["sma200_prev"]
    assert DOWN["close"] < DOWN["sma50"] < DOWN["sma200"] < DOWN["sma200_prev"]
    assert UP["rsi14"] > 50 > DOWN["rsi14"]
    assert UP["rel_strength_3m"] > 0 > DOWN["rel_strength_3m"]
    assert UP["up_down_volume_ratio"] > 1 > DOWN["up_down_volume_ratio"]
    assert UP["crossed_200dma"] == 0 and UP["ma_cross"] == 0
    assert UP["atr_stop"] == pytest.approx(UP["close"] - 2 * UP["atr14"], abs=1e-3)


def test_short_history_gives_no_technical_score_rather_than_a_guess():
    m = metrics.technical(price_frame(0.002, n=120), None, 2.0)
    assert m["close"] is not None and m["sma200"] is None and m["return_6m"] is None
    assert evaluated("technical", m)["score"] is None


def test_every_metric_the_code_returns_is_declared():
    assert set(UP) == set(metrics.TECHNICAL) and set(GOOD) == set(metrics.FUNDAMENTAL)


# --------------------------------------------------------------------- evaluate + decide

def test_trend_direction_drives_the_technical_bucket():
    pol = CFG["policy"]
    names = ("bullish", "neutral", "bearish")
    assert decide.bucket(evaluated("technical", UP), pol["buckets"]["technical"], names, pol["min_coverage"]) == "bullish"
    assert decide.bucket(evaluated("technical", DOWN), pol["buckets"]["technical"], names, pol["min_coverage"]) == "bearish"


def test_lenders_are_not_scored_on_principles_that_do_not_fit_them():
    ids = {r["id"] for r in evaluated("fundamental", GOOD, "lender")["principles"]}
    assert {"F-QUA-3", "F-VAL-4"} <= ids and not ids & {"F-QUA-2", "F-STR-1", "F-STR-2", "F-EQ-1", "F-EQ-2", "F-VAL-3"}
    assert not {"F-QUA-3", "F-VAL-4"} & {r["id"] for r in evaluated("fundamental", GOOD)["principles"]}


def test_good_business_in_uptrend_and_in_downtrend():
    up = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", GOOD)), {}, None, CFG, TODAY, "v1")
    assert up["fundamental_bucket"] == "strong" and up["action"] == "HOLD / ADD ON DIPS"
    down = decide.decide(holding(evaluated("technical", DOWN), evaluated("fundamental", GOOD)), {}, None, CFG, TODAY, "v1")
    assert down["action"] == "HOLD - WATCH" and down["action_required"]


def test_failed_solvency_gate_caps_the_business_at_weak():
    m = dict(GOOD, interest_coverage=0.9)
    d = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", m)), {}, None, CFG, TODAY, "v1")
    assert d["fundamental_bucket"] == "weak" and d["action"] == "SELL INTO STRENGTH"
    assert any("F-STR-G" in w for w in d["why_listed"])


def test_thin_capital_caps_a_lender_at_weak_and_is_not_asked_of_other_companies():
    thin = dict(GOOD, equity_to_assets=0.031)
    lender = evaluated("fundamental", thin, "lender")
    assert any("F-CAP-G" in g and "3.1% not >= 4.0%" in g for g in lender["gates_failed"])
    d = decide.decide(holding(evaluated("technical", UP), lender, kind="lender"), {}, None, CFG, TODAY, "v1")
    assert d["fundamental_bucket"] == "weak" and d["action"] == "SELL INTO STRENGTH"
    assert evaluated("fundamental", thin)["gates_failed"] == []                       # an operating company
    assert evaluated("fundamental", dict(GOOD, equity_to_assets=0.08), "lender")["gates_failed"] == []


def test_risk_limits_override_the_matrix():
    tech, fund = evaluated("technical", UP), evaluated("fundamental", GOOD)
    stopped = decide.decide(holding(tech, fund, pnl=-0.30), {}, None, CFG, TODAY, "v1")
    assert stopped["action"] == "EXIT REVIEW" and stopped["action_required"]
    oversized = decide.decide(holding(tech, fund, weight=0.40), {}, None, CFG, TODAY, "v1")
    assert oversized["action"] == "TRIM TO CAP"


def test_insurers_and_thin_data_go_to_manual_review():
    insurer = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", GOOD, "insurer"), kind="insurer"),
                            {}, None, CFG, TODAY, "v1")
    assert insurer["action"] == "MANUAL REVIEW" and "insurer" in insurer["reasons"][0]
    thin = dict.fromkeys(metrics.FUNDAMENTAL) | {"roe": 0.25}
    d = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", thin)), {}, None, CFG, TODAY, "v1")
    assert d["fundamental_bucket"] == "unknown" and d["action"] == "MANUAL REVIEW"


def test_events_inside_the_window_put_a_quiet_holding_on_the_list():
    # a pullback inside an uptrend that has not broken support: neutral technicals, no attention flag
    neutral_tech = dict(UP, close=UP["sma50"] * 0.99, support_20d=UP["sma50"] * 0.9, macd_hist=-1.0, rsi14=45,
                        rel_strength_3m=-0.05, return_6m=0.0, up_down_volume_ratio=0.9, pct_from_52w_high=-0.2)
    row = holding(evaluated("technical", neutral_tech), evaluated("fundamental", GOOD))
    quiet = decide.decide(row, {"earnings": date(2027, 1, 20)}, None, CFG, TODAY, "v1")
    assert quiet["action"] == "HOLD" and not quiet["action_required"]
    soon = decide.decide(row, {"earnings": date(2026, 12, 9)}, None, CFG, TODAY, "v1")
    assert soon["action_required"] and "earnings on 2026-12-09" in soon["upcoming_events"][0]


def test_week_over_week_compares_only_like_with_like():
    tech, fund = evaluated("technical", UP), evaluated("fundamental", GOOD)
    row = holding(tech, fund)
    last = {"decision": {"action": "HOLD / ADD ON DIPS"}, "principles_version": "v1",
            "technical": {"score": tech["score"] - 25, "scored_ids": tech["scored_ids"]},
            "fundamental": {"score": fund["score"], "scored_ids": fund["scored_ids"]}}
    d = decide.decide(row, {}, last, CFG, TODAY, "v1")
    assert any("technical score" in c for c in d["week_over_week"])
    # same numbers, but the principle set changed: no alarm, just a note
    d = decide.decide(row, {}, last, CFG, TODAY, "v2")
    assert d["week_over_week"] == [] and any("principles changed" in n for n in d["notes"])
    # same principle set, but a principle lost its data: no alarm, just a note
    last["technical"]["scored_ids"] = tech["scored_ids"][:-1]
    d = decide.decide(row, {}, last, CFG, TODAY, "v1")
    assert d["week_over_week"] == [] and any("data availability changed" in n for n in d["notes"])


# --------------------------------------------------------------------------- data checks

def test_a_rate_is_never_assumed_and_pence_are_not_pounds():
    assert data.fx_rate("USD", "USD") == 1.0
    assert data.fx_rate("GBp", "GBP") == 0.01
    with pytest.raises(ValueError):
        data.fx_rate(None, "INR")
    with pytest.raises(ValueError):
        data.fx_rate("USD", None)


def test_reporting_currency_is_read_only_when_the_feed_is_unambiguous():
    twd = [{"annualNetIncome": [{"currencyCode": "TWD", "reportedValue": {"raw": 1.0}}, None], "timestamp": [1]},
           {"annualTotalAssets": [{"currencyCode": "TWD"}], "meta": {"symbol": ["TSM"]}}]
    assert data.currency_of(twd) == "TWD"
    assert data.currency_of(twd + [{"annualTotalAssets": [{"currencyCode": "USD"}]}]) is None
    assert data.currency_of([]) is None and data.currency_of(None) is None


def test_share_count_far_above_the_balance_sheet_marks_the_valuation_for_checking():
    st = healthy_statements()
    px = price_frame(0.002)
    for shares, expect in ((100.0, False), (105.0, False), (140.0, True), (30.0, False)):   # 30: a depositary receipt
        b = bundle(st) | {"shares": shares, "prices": px, "issues": []}
        fm, ctx = metrics.fundamental(b, close=30.0)
        fund, tech = evaluated("fundamental", fm), evaluated("technical", UP)
        q = data_quality(b, tech, fund, "operating", ctx, CAT, px.index[-1].date())
        assert any("share count is +40%" in v for v in q["verify"]) is expect
    insurer = evaluated("fundamental", fm, "insurer")                # no valuation principle in use: nothing to distort
    assert data_quality(b | {"shares": 140.0}, tech, insurer, "insurer", dict(ctx, share_count_change=0.4), CAT, px.index[-1].date())["verify"] == []

def test_cross_check_flags_material_disagreement_only():
    used = {"roe", "price_to_book"}
    m = dict(GOOD, roe=0.012, price_to_book=1.63)
    disagreements, _ = principles.data_checks(m, used, {"returnOnEquity": 0.016, "priceToBook": 2.18}, CAT)
    assert len(disagreements) == 1 and disagreements[0].startswith("price_to_book")   # 1.2% vs 1.6% is below the floor
    disagreements, _ = principles.data_checks(m, used, {}, CAT)
    assert disagreements == []                                                       # no snapshot, nothing to compare


def test_oddities_are_reported_only_for_metrics_in_use():
    m = dict(GOOD, roe=1.42, cash_conversion=-4.0)
    _, oddities = principles.data_checks(m, {"roe"}, {}, CAT)
    assert len(oddities) == 1 and oddities[0].startswith("roe")
