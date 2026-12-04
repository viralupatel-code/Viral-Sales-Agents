# Weekly stock review - orchestration framework

Answers one question every weekend: **which of my holdings need action next week, and what action?**

It combines fundamental and technical analysis in a pipeline where code does the arithmetic and
agents do the judgement, so the same holding gets the same score every time and research effort is
spent only on the names that are flagged.

## The pipeline

```
holdings.csv ─┐
config.yaml ──┤
              ▼
 1 COLLECT      prices (2y daily), fundamentals, earnings/dividend dates, FX      review/data.py
              ▼
 2 ANALYSE      technical score 0-100          fundamental score 0-100
                review/technical.py            review/fundamental.py
              ▼
 3 DECIDE       3x3 matrix -> proposed action, then risk overrides,               review/decide.py
                event flags, week-over-week changes, next-week price triggers
              ▼
                reports/<date>/scorecard.json + report.md      ── triage: flagged vs. not
              ▼
 4 RESEARCH     per flagged holding, in parallel:                                 .claude/agents/
                fundamental-analyst (results, news, thesis)   technical-analyst (levels, execution)
              ▼
 5 CHALLENGE    risk-reviewer argues the other side of every proposal,
                checks concentration and correlated bets
              ▼
                Final action sheet appended to report.md
```

Stages 1-3 run with `python run_weekly.py`. Stages 4-5 run when you ask Claude Code for the
`/weekly-stock-review` skill, which runs stages 1-3 first.

## Setup

1. Replace the example rows in `holdings.csv` with your holdings. Tickers use Yahoo Finance symbols:
   `RELIANCE.NS` (NSE), `500325.BO` (BSE), `AAPL` (US). `thesis` is one line on why you own it - the
   fundamental analyst tests the stock against it every week.
2. `pip install -r requirements.txt`
3. Review `config.yaml` - the position cap, hard stop and score thresholds are defaults, not your risk tolerance.

## How a holding is scored

**Technical (0-100)** - trend 40 (price vs 50/200DMA, 50 vs 200, 200DMA slope), momentum 30 (RSI, MACD
histogram, 3-month return), relative strength vs benchmark 20, up/down volume 10.
Bullish >= 60, bearish <= 40.

**Fundamental (0-100)** - quality (ROE, operating margin), growth (revenue, earnings), balance sheet
(debt/equity, current ratio), valuation (trailing and forward P/E, P/B), analyst target upside. Each
metric is interpolated between a `bad` and a `good` value in `config.yaml`. Leverage and margin metrics
are skipped for financials. Strong >= 65, weak <= 40.

## How the action is chosen

| Fundamentals \ Technicals | Bullish | Neutral | Bearish |
|---|---|---|---|
| **Strong** | HOLD / ADD ON DIPS | HOLD | HOLD - WATCH |
| **Neutral** | HOLD - TRAIL STOP | HOLD | TRIM |
| **Weak** | SELL INTO STRENGTH | TRIM | EXIT |

Fundamentals decide *whether* to own it; technicals decide *when* to act.

Risk overrides beat the matrix:

- loss vs. cost beyond `hard_stop_pct` -> **EXIT REVIEW**
- weight above `max_position_weight` -> **TRIM TO CAP**

A holding is flagged for next week when its action is anything other than plain HOLD, an override
fired, earnings or ex-dividend fall inside `event_window_days`, or a score moved by
`score_shift_alert` or more since the previous run. Every holding also gets two price triggers for the
week: the level that downgrades it and the level that upgrades it.

## Limits

- Data is Yahoo Finance: free, unofficial, sometimes missing or stale for Indian small caps. Low
  `coverage` on the fundamental score means treat it as unknown.
- The fundamental thresholds are sector-agnostic apart from the financials carve-out. A utility and a
  software company are judged on the same P/E scale; tune `config.yaml` or lean on the analyst's
  "score sanity" line.
- Keep `reports/` committed - week-over-week comparison reads the previous scorecard.
- This is decision support, not investment advice, and it never places trades.
