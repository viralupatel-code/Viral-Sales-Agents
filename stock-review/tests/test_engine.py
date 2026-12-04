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
                         "EBIT": [240, 190, 160, 140], "EBITDA": [300, 245, 210, 185],
                         "Net Income": [150, 120, 100, 90], "Interest Expense": [20, 20, 20, 20]}),
        "balance": frame({"Total Assets": [1000, 900, 850, 800], "Current Assets": [400, 340, 320, 300],
                          "Current Liabilities": [200, 190, 180, 170], "Long Term Debt": [100, 120, 130, 140],
                          "Total Debt": [150, 170, 180, 190], "Cash And Cash Equivalents": [50, 40, 40, 40],
                          "Stockholders Equity": [600, 520, 470, 430], "Ordinary Shares Number": [100, 100, 100, 100]}),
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


def quality(b: dict, fm: dict, ctx: dict, kind: str = "operating", kind_source: str = "detected") -> dict:
    px = b.get("prices", PX)
    return data_quality({"prices": px, "issues": [], **b}, evaluated("technical", UP), evaluated("fundamental", fm, kind),
                        kind, kind_source, ctx, CAT, px.index[-1].date())


TODAY = date(2026, 12, 4)
PX = price_frame(0.002)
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
    assert GOOD["net_debt_to_ebitda"] == pytest.approx(100 / 300, abs=1e-4)   # debt 150 less cash 50
    assert GOOD["interest_coverage"] == pytest.approx(12.0)
    assert GOOD["cash_conversion"] == pytest.approx(420 / 370, abs=1e-4)
    assert GOOD["piotroski_tests"] == 9 and GOOD["piotroski_ratio"] == pytest.approx(1.0)
    assert GOOD["earnings_cagr_3y"] == pytest.approx((150 / 90) ** (1 / 3) - 1, abs=1e-4)
    assert GOOD["pe_ttm"] == pytest.approx(20.0)             # 30 x 100 shares / 150
    assert GOOD["peg"] == pytest.approx(20 / 18.56, abs=1e-2)
    assert GOOD["fcf_yield"] == pytest.approx(90 / 3000, abs=1e-4)
    assert GOOD["share_count_growth_fy"] == 0
    assert GOOD["revenue_growth_recent"] is None             # nothing reported since the fiscal year-end


def test_trailing_income_is_preferred_and_a_loss_gives_a_negative_pe():
    st = healthy_statements()
    st["ttm_income"] = pd.DataFrame({pd.Timestamp("2026-09-30"): {"Net Income": -60.0}})
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["pe_ttm"] == pytest.approx(-50.0)


def test_growth_since_the_fiscal_year_end_comes_from_the_trailing_statement():
    st = healthy_statements()
    st["ttm_income"] = pd.DataFrame({pd.Timestamp("2026-09-30"): {"Total Revenue": 1260.0, "Net Income": 165.0}})
    m, ctx = metrics.fundamental(bundle(st), close=30.0)
    assert ctx["quarters_since_fy"] == 2 and ctx["trailing_to"] == "2026-09-30"
    assert m["revenue_growth_recent"] == pytest.approx(60 / 600)    # two new quarters against half of last year
    assert m["earnings_growth_recent"] == pytest.approx(15 / 75)
    st["ttm_income"].columns = [YEARS[0]]                            # trailing year is the fiscal year: nothing newer
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["revenue_growth_recent"] is None and m["earnings_growth_recent"] is None


def test_one_off_items_do_not_reach_the_operating_profit_measures():
    st = healthy_statements()
    # a gain of 200 sits inside EBIT and EBITDA; the business itself made 40
    st["income"].loc["Operating Income"] = [45, 190, 160, 140]
    st["income"].loc["Normalized EBITDA"] = [100, 245, 210, 185]
    m, ctx = metrics.fundamental(bundle(st), close=30.0)
    assert m["roce"] == pytest.approx(45 / 800, abs=1e-4)           # the middle of 45, 240 and 240 - 200
    assert m["interest_coverage"] == pytest.approx(45 / 20)
    assert m["net_debt_to_ebitda"] == pytest.approx(100 / 105, abs=1e-4)
    assert ctx["one_off_share"] == pytest.approx(200 / 240, abs=1e-4)
    q = quality(bundle(st), m, ctx)
    assert q["status"] == "verify" and "one-off items in the year to 2026-03-31" in q["verify_keys"]
    # the source's 'Operating Income' line misfires too: two readings that agree outvote it
    st["income"].loc["Operating Income"] = [400, 190, 160, 140]
    st["income"].loc["Normalized EBITDA"] = [300, 245, 210, 185]
    m, ctx = metrics.fundamental(bundle(st), close=30.0)
    assert m["roce"] == pytest.approx(240 / 800, abs=1e-4) and quality(bundle(st), m, ctx)["verify"] == []


def test_a_loss_maker_scores_worst_instead_of_dropping_out():
    st = healthy_statements()
    st["income"].loc["Net Income"] = [-40, -10, 100, 90]
    st["income"].loc["EBIT"] = [-30, 5, 160, 140]
    st["income"].loc["EBITDA"] = [-5, 30, 210, 185]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["earnings_growth_fy"] == metrics.TOTAL_LOSS and m["peg"] == metrics.OFF_SCALE
    assert m["net_debt_to_ebitda"] == metrics.OFF_SCALE             # net debt and no operating profit to service it
    st["balance"].loc["Stockholders Equity"] = [-50, 20, 470, 430]  # and the losses have consumed the equity
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["roe"] == metrics.TOTAL_LOSS
    st["income"].loc["Net Income"] = [300, -10, 100, 90]            # a one-off gain does not bring the equity back
    assert metrics.fundamental(bundle(st), close=30.0)[0]["roe"] == metrics.TOTAL_LOSS
    st["income"].loc["Net Income"] = [-40, -10, 100, 90]
    ev = evaluated("fundamental", m)
    scores = {r["id"]: r["score"] for r in ev["principles"]}
    assert [scores[i] for i in ("F-QUA-1", "F-GRO-2", "F-STR-1", "F-VAL-1", "F-VAL-2")] == [0] * 5
    assert any("negative net worth" in f for f in ev["flags"])


def test_earnings_growth_is_per_share():
    st = healthy_statements()
    st["balance"].loc["Ordinary Shares Number"] = [120, 100, 100, 100]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["earnings_growth_fy"] == pytest.approx((150 / 120) / (120 / 100) - 1, abs=1e-4)   # 4%, not 25%
    assert m["share_count_growth_fy"] == pytest.approx(0.20)
    assert any("share count rose 20%" in f for f in evaluated("fundamental", m)["flags"])


def test_valuation_is_not_computed_when_the_currency_or_the_share_count_is_unknown():
    for gap in ({"fx_to_fin": None}, {"shares": None}):
        m, _ = metrics.fundamental(bundle(healthy_statements()) | gap, close=30.0)
        assert m["roe"] is not None                              # the statements still speak for themselves
        assert [m[k] for k in ("pe_ttm", "peg", "fcf_yield")] == [None] * 3


def test_market_value_is_converted_into_the_currency_of_the_statements():
    m, _ = metrics.fundamental(bundle(healthy_statements()) | {"fx_to_fin": 32.0}, close=30.0)
    assert m["pe_ttm"] == pytest.approx(20.0 * 32) and m["fcf_yield"] == pytest.approx(90 / 3000 / 32, abs=1e-4)


def test_shrinking_earnings_have_no_growth_to_pay_for():
    st = healthy_statements()
    st["income"].loc["Net Income"] = [80, 120, 100, 90]
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["earnings_cagr_3y"] < 0 and m["peg"] == metrics.OFF_SCALE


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


def test_a_profitable_company_with_negative_equity_gets_no_return_on_equity():
    st = healthy_statements()
    st["balance"].loc["Stockholders Equity"] = [-50, 520, 470, 430]   # bought back, not lost
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["roe"] is None and m["equity_to_assets"] == pytest.approx(-0.05)


def test_a_company_with_more_cash_than_debt_is_not_failed_on_interest_cover():
    st = healthy_statements()
    st["income"].loc["EBIT"] = [-30, 190, 160, 140]                       # a loss-making year
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == pytest.approx(-1.5)
    assert any("F-STR-G" in g for g in evaluated("fundamental", m)["gates_failed"])
    st["balance"].loc["Cash And Cash Equivalents"] = [400, 300, 250, 200]  # against total debt of 150
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == metrics.OFF_SCALE and m["net_debt_to_ebitda"] == 0
    assert evaluated("fundamental", m)["gates_failed"] == []
    st["balance"].loc["Cash And Cash Equivalents"] = [100, 300, 250, 200]  # less cash than debt: the test applies again
    m, _ = metrics.fundamental(bundle(st), close=30.0)
    assert m["interest_coverage"] == pytest.approx(-1.5)


def test_kind_is_read_from_how_the_company_reports():
    st = healthy_statements()
    assert metrics.kind_of(st, "EQUITY") == "operating"
    lender = {"income": st["income"], "balance": st["balance"].drop(index="Current Liabilities")}
    assert metrics.kind_of(lender, "EQUITY") == "lender"
    claims = pd.concat([st["income"], frame({"Net Policyholder Benefits And Claims": [700, 600, 500, 450]})])
    assert metrics.kind_of({"income": claims, "balance": lender["balance"]}, "EQUITY") == "insurer"
    assert metrics.kind_of({}, "ETF") == "fund"
    assert metrics.kind_per_source({"industry": "Credit Services"}) == "lender"
    assert metrics.kind_per_source({"industry": "Insurance - Life"}) == "insurer"
    assert metrics.kind_per_source({"industry": "Asset Management"}) is None


def test_technical_metrics_follow_the_trend():
    assert UP["close"] > UP["sma50"] > UP["sma200"] and UP["sma150_change_1m"] > 0.01
    assert DOWN["close"] < DOWN["sma50"] < DOWN["sma200"] and DOWN["sma150_change_1m"] < -0.01
    assert UP["pct_from_sma200"] > UP["pct_from_sma50"] > 0 > DOWN["pct_from_sma50"] > DOWN["pct_from_sma200"]
    assert UP["pct_from_sma50"] == pytest.approx(UP["close"] / UP["sma50"] - 1, abs=1e-3)
    assert UP["rsi14"] > 50 > DOWN["rsi14"]
    assert UP["rel_strength_3m"] > 0 > DOWN["rel_strength_3m"]
    assert UP["crossed_200dma"] == 0 and UP["ma_cross"] == 0
    assert UP["atr_stop"] == pytest.approx(UP["close"] - 2 * UP["atr14"], abs=1e-3)


def test_volume_is_compared_per_day_not_in_total():
    # the fixture trades 1.5m shares on days that move with the trend and 1m on the others
    assert UP["up_down_volume_ratio"] == pytest.approx(1.5) and DOWN["up_down_volume_ratio"] == pytest.approx(1 / 1.5, abs=1e-4)
    silent = price_frame(0.002).assign(Volume=0.0)                    # an index that reports no volume
    assert metrics.technical(silent, None, 2.0)["up_down_volume_ratio"] is None


def test_a_reading_either_side_of_its_line_does_not_swing_the_score():
    def score(**reading):
        return evaluated("technical", dict(UP, **reading))["score"]
    # graded: a point or two of the principle's twenty, not all twenty
    assert 0 < score(pct_from_sma200=0.005) - score(pct_from_sma200=-0.005) < 2
    assert 0 < score(sma150_change_1m=0.001) - score(sma150_change_1m=-0.001) < 3
    flat = evaluated("technical", dict(UP, sma150_change_1m=0.0))     # a flat average is neither rising nor falling
    assert next(r for r in flat["principles"] if r["id"] == "T-TRD-2")["verdict"] == "mixed"


def test_a_falling_benchmark_is_flagged_on_every_holding():
    assert UP["benchmark_trend"] == 1 and not any("benchmark" in f for f in evaluated("technical", UP)["flags"])
    m = metrics.technical(price_frame(0.002), price_frame(-0.001), 2.0)
    ev = evaluated("technical", m)
    assert m["benchmark_trend"] == -1 and any("do not upgrade on technical grounds" in f for f in ev["flags"])
    assert ev["attention"] == []                                      # it informs the decision; it does not list the holding
    assert metrics.technical(price_frame(0.002), None, 2.0)["benchmark_trend"] is None


def test_short_history_gives_no_technical_score_rather_than_a_guess():
    m = metrics.technical(price_frame(0.002, n=120), None, 2.0)
    assert m["close"] is not None and m["sma200"] is None and m["pct_from_sma200"] is None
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
    assert {"F-QUA-3", "F-VAL-5"} <= ids and not ids & {"F-QUA-2", "F-STR-1", "F-STR-2", "F-EQ-2", "F-VAL-1", "F-VAL-3"}
    assert not {"F-QUA-3", "F-VAL-5"} & {r["id"] for r in evaluated("fundamental", GOOD)["principles"]}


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
    assert oversized["next_week_triggers"] and "->" not in oversized["next_week_triggers"][0]   # the limit decides, not the matrix


def test_price_triggers_name_the_stop_and_the_action_each_level_leads_to():
    matrix = CFG["policy"]["matrix"]
    m = dict(UP, atr_stop=90.0, support_20d=70.0, resistance_20d=110.0)
    down, up = decide.price_triggers(m, "neutral", "neutral", matrix)
    assert down.startswith("weekly close below 90.00 (the ATR stop)") and down.endswith("-> TRIM")   # the stop, not a lower level
    assert up.startswith("close above 110.00") and up.endswith("-> HOLD - TRAIL STOP")
    assert [t[-7:] for t in decide.price_triggers(m, "weak", "bearish", matrix)] == ["-> TRIM"]      # nowhere lower to go
    assert [t[-7:] for t in decide.price_triggers(m, "strong", "bullish", matrix)] == ["-> HOLD"]    # nowhere higher to go
    # with its benchmark in a downtrend a breakout upgrades nothing
    assert "no upgrade while the benchmark" in decide.price_triggers(dict(m, benchmark_trend=-1), "neutral", "neutral", matrix)[1]
    assert decide.price_triggers(m, "strong", "unknown", matrix) == []                              # no view to move
    held = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", GOOD)), {}, None, CFG, TODAY, "v1")
    assert held["next_week_triggers"] == [f"weekly close below {UP['atr_stop']:,.2f} (the ATR stop): technical view down one notch -> HOLD"]


def test_insurers_and_thin_data_go_to_manual_review():
    insurer = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", GOOD, "insurer"), kind="insurer"),
                            {}, None, CFG, TODAY, "v1")
    assert insurer["action"] == "MANUAL REVIEW" and "insurer" in insurer["reasons"][0]
    thin = dict.fromkeys(metrics.FUNDAMENTAL) | {"roe": 0.25}
    d = decide.decide(holding(evaluated("technical", UP), evaluated("fundamental", thin)), {}, None, CFG, TODAY, "v1")
    assert d["fundamental_bucket"] == "unknown" and d["action"] == "MANUAL REVIEW"


def test_events_inside_the_window_put_a_quiet_holding_on_the_list():
    # a pullback inside an uptrend that has not broken support: neutral technicals, no attention flag
    neutral_tech = dict(UP, close=UP["sma50"] * 0.99, pct_from_sma50=-0.01, pct_from_sma200=0.02,
                        support_20d=UP["sma50"] * 0.9, rsi14=45, rel_strength_3m=-0.05, up_down_volume_ratio=0.9)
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


def test_a_new_data_question_lists_a_quiet_holding_once():
    row = holding(evaluated("technical", UP), evaluated("fundamental", GOOD))
    row["data"] = {"status": "verify", "verify": ["one-off items are 80% of ..."], "verify_keys": ["one-off items in the year to 2026-03-31"]}
    first = decide.decide(row, {}, None, CFG, TODAY, "v1")
    assert first["action"] == "HOLD / ADD ON DIPS" and first["action_required"]
    assert first["why_listed"] == ["new data question: one-off items in the year to 2026-03-31"]
    last = {"decision": {"action": first["action"]}, "principles_version": "v1", "data": row["data"],
            "technical": row["technical"], "fundamental": row["fundamental"]}
    again = decide.decide(row, {}, last, CFG, TODAY, "v1")
    assert not again["action_required"] and again["data_questions"] == []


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
    for shares, expect in ((100.0, False), (105.0, False), (140.0, True), (30.0, False)):   # 30: a depositary receipt
        b = bundle(st) | {"shares": shares}
        fm, ctx = metrics.fundamental(b, close=30.0)
        assert any("share count is +40%" in v for v in quality(b, fm, ctx)["verify"]) is expect
    # no valuation principle in use (an insurer): nothing to distort
    assert quality(b | {"shares": 140.0}, fm, dict(ctx, share_count_change=0.4), "insurer")["verify"] == []


def test_a_split_the_source_has_not_yet_restated_is_not_a_new_share_issue():
    px = PX.assign(**{"Stock Splits": 0.0})
    px.iloc[-30, px.columns.get_loc("Stock Splits")] = 2.0          # two-for-one, after the fiscal year-end
    b = bundle(healthy_statements()) | {"shares": 200.0, "prices": px}
    fm, ctx = metrics.fundamental(b, close=30.0)
    assert ctx["share_count_change"] == 0 and quality(b, fm, ctx)["verify"] == []
    b["shares"] = 100.0                                              # already restated: still no alarm
    assert metrics.fundamental(b, close=30.0)[1]["share_count_change"] == 0


def test_a_detected_kind_is_questioned_where_the_figures_look_like_another():
    st = healthy_statements()
    st["balance"].loc["Total Assets"] = [24000, 21000, 19000, 17000]   # twenty times revenue: a financier's balance sheet
    b = bundle(st)
    fm, ctx = metrics.fundamental(b, close=30.0)
    doubt = quality(b, fm, ctx)
    assert "kind of holding" in doubt["verify_keys"]
    row = holding(evaluated("technical", UP), evaluated("fundamental", fm)) | {"data": doubt}
    d = decide.decide(row, {}, None, CFG, TODAY, "v1")                  # no view on a company it may be mis-reading
    assert d["action"] == "MANUAL REVIEW" and "kind of holding is unconfirmed" in d["reasons"][0]
    assert "kind of holding" not in quality(b, fm, ctx, kind_source="holdings.csv")["verify_keys"]   # the owner has said
    labelled = bundle(healthy_statements(), {"industry": "Credit Services"})
    fm, ctx = metrics.fundamental(labelled, close=30.0)
    assert any("set kind to 'lender'" in v for v in quality(labelled, fm, ctx)["verify"])


def test_a_one_day_move_the_size_of_a_corporate_action_is_marked_for_checking():
    b = bundle(healthy_statements())
    fm, ctx = metrics.fundamental(b, close=30.0)
    assert not any(k.startswith("price gap") for k in quality(b, fm, ctx)["verify_keys"])
    px = PX.copy()
    px.iloc[-40:] *= [0.35, 0.35, 0.35, 0.35, 1.0]                      # every price falls 65% in one session: a demerger
    day = str(px.index[-40].date())
    doubt = quality(b | {"prices": px}, fm, ctx)
    assert f"price gap on {day}" in doubt["verify_keys"] and any("-65% in one session" in v for v in doubt["verify"])
    results_day = PX["Close"].copy()
    results_day.iloc[-1] *= 1.2
    assert metrics.price_gap(PX.assign(Close=results_day), 0.30) is None  # a 20% day is trading, not a corporate action
    results_day.iloc[-1] *= 1.25                                         # +50%: the rise that undoes a fall of a third
    assert metrics.price_gap(PX.assign(Close=results_day), 0.30)[1] == pytest.approx(0.5, abs=0.01)
    broken = PX.assign(High=PX["Close"] * 3)                             # a daily range wider than the price itself
    assert metrics.technical(broken, None, 3.0)["atr_stop"] is None


def test_debt_that_cannot_be_tested_for_interest_cover_is_marked_for_checking():
    st = healthy_statements()
    st["income"] = st["income"].drop(index="Interest Expense")
    st["balance"].loc["Total Debt"] = [650, 170, 180, 190]             # net debt of twice EBITDA
    b = bundle(st)
    fm, ctx = metrics.fundamental(b, close=30.0)
    assert fm["interest_coverage"] is None and "debt with no interest line" in quality(b, fm, ctx)["verify_keys"]
    st["balance"].loc["Total Debt"] = [150, 170, 180, 190]             # a third of EBITDA: not worth a question
    fm, ctx = metrics.fundamental(b, close=30.0)
    assert "debt with no interest line" not in quality(b, fm, ctx)["verify_keys"]


def test_cross_check_flags_material_disagreement_only():
    used = {"roe", "pe_ttm"}
    m = dict(GOOD, roe=0.012, pe_ttm=16.3)
    disagreements, _ = principles.data_checks(m, used, {"returnOnEquity": 0.016, "trailingPE": 21.8}, CAT)
    assert len(disagreements) == 1 and disagreements[0].startswith("pe_ttm")          # 1.2% vs 1.6% is below the floor
    disagreements, _ = principles.data_checks(m, used, {}, CAT)
    assert disagreements == []                                                       # no snapshot, nothing to compare


def test_oddities_are_reported_only_for_metrics_in_use():
    m = dict(GOOD, roe=1.42, cash_conversion=-4.0)
    _, oddities = principles.data_checks(m, {"roe"}, {}, CAT)
    assert len(oddities) == 1 and oddities[0].startswith("roe")
