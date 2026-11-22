# Portfolio EOD agent

Every trading evening it scores each stock you hold and gives one end-of-day indicator per stock:
**STRONG BULLISH / BULLISH / NEUTRAL / BEARISH / STRONG BEARISH**. It also gives a suggested action,
a trailing stop and a list of alerts. Delivery is a push notification via a scheduled Claude run
(see `AGENT_PROMPT.md`).

## How the indicator is built

| Block | Weight | What it looks at |
|---|---|---|
| Technicals | 65% | Trend (price vs 50/200-DMA, 50 vs 200), momentum (RSI-14, MACD), 20-day and 52-week breakouts or breakdowns, **volume** (volume vs 20-day average on up/down days, NSE delivery % vs its 20-day average, OBV), 3-month relative strength vs Nifty 50 |
| News | 20% | Google News headlines since the previous close, keyword-scored, then reviewed by Claude in the scheduled run |
| Your verdict | 15% | Long-term call per holding in `holdings.csv` (BUY MORE +, HOLD 0, TRIM / REDUCE -, SELL / EXIT -) |

Score cut-offs: at least +40 is STRONG BULLISH, +15 BULLISH, between -15 and +15 NEUTRAL, -40 BEARISH, below that STRONG BEARISH.
Every point awarded is written into the `reasons` column, so each signal can be audited.

**Alerts:**
- 52-week high or low
- golden or death cross
- 200-DMA break
- volume spike (2x or more)
- move or gap of 4-5% or more
- RSI extremes
- MACD crosses
- trailing-stop breach (22-day high minus 3 x ATR)

## Setup (once, on your computer)

```bash
git clone <this repo> && cd Viral-Sales-Agents/portfolio-eod-agent
python -m pip install -r requirements.txt      # Python 3.10+
```

Put your `holdings.csv` in this folder. It is git-ignored, so your positions are never committed.

To rebuild `holdings.csv` from a new broker statement (Zerodha Console holdings .xlsx):

```bash
python -m eod_agent convert path/to/holdings-XXXX.xlsx --out holdings.csv
```

Then fill the `verdict` column. Optional columns:
- `yahoo_symbol` forces a ticker, e.g. `543xxx.BO` for a BSE SME stock.
- `news_query` gives a better Google News query for ambiguous names, e.g. `"BSE Ltd" OR "BSE shares"`.

## Run

```bash
python -m eod_agent run                       # full run: prices, delivery %, news, report
python -m eod_agent run --no-news --limit 10  # quick smoke test
python -m eod_agent rescore --overrides reports/latest/news_review.json   # after the news review
```

Output goes to `reports/<date>/` and is copied to `reports/latest/`:
- `report.html`: the dashboard
- `signals.csv` / `signals.json`: one row per holding with all features, the indicator and the reasons
- `summary.json`: day P&L vs Nifty, breadth, label counts, alerts
- `push.txt`: the 300-character notification text

## Scheduling

Run after **6:30 PM IST**, once NSE has published the delivery file.

- **With push to the Claude app:** share this folder in the Claude desktop app (Settings → Claude Code →
  Remote Control). A Claude scheduled task then runs `AGENT_PROMPT.md` here every weekday and pushes the result.
- **Without Claude (report only):**
  - macOS/Linux cron: `40 18 * * 1-5 cd /path/to/portfolio-eod-agent && python -m eod_agent run >> run.log 2>&1`
  - Windows Task Scheduler: action `python`, arguments `-m eod_agent run`, start in this folder, weekdays 18:40.

## Data sources and limits

- **Prices:** Yahoo Finance chart endpoint (unofficial, free). Tickers resolve automatically: `SYMBOL.NS`,
  then `.BO`, then an ISIN search, cached in `data/symbol_map.json`. Some BSE-SME stocks may need a
  manual `yahoo_symbol`. Unresolved names show as NO DATA.
- **Delivery %:** NSE `sec_bhavdata_full` file (available in the evening; skipped if not yet published).
- **News:** Google News RSS. Keyword scoring is a first pass; the scheduled Claude review corrects it.
- **Skipped:** debt (G-Secs, NCDs) and unlisted lines.

Rule-based signals, not investment advice.
