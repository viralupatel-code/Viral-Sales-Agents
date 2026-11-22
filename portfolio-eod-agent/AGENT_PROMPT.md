# Daily end-of-day portfolio review (instructions for the scheduled Claude run)

Run on NSE trading days after 6:30 PM IST, from this `portfolio-eod-agent` folder on the computer that holds `holdings.csv`.

1. **Compute signals**
   ```
   python -m eod_agent run --holdings holdings.csv
   ```
   - The first line prints the last Nifty session. If that date is not today (IST), it was a market
     holiday: send the push text `No NSE session today` and stop.
   - If the command fails (network, Python packages), report the error in the push text and stop.
     Never invent prices or signals.

2. **Read** `reports/latest/summary.json` and `reports/latest/signals.json`.

3. **Review the news** (this is the judgment the keyword scorer can't make). Do it for every holding that has either:
   - headlines in `news`, or
   - an alert of type `stop_breach`, `52w_low`, `52w_high`, `volume_spike`, `big_move`, or
   - an absolute `chg_pct` of 4% or more.

   For each one:
   - Read the headlines. Where a big move or volume spike has no headline, web-search
     `"<company name>" share news` for today.
   - Decide whether the news is material and what it means for the investment case.
     Set `news_score` from -2 (damages the thesis: fraud, probe, profit collapse, order loss, promoter
     dumping) to +2 (improves it: large order, upgrade with substance, strong results). Use 0 for noise,
     recycled stories, or headlines that only restate the price move.
   - Write all decisions to `reports/latest/news_review.json`:
     `{"SYMBOL": {"news_score": 1.5, "note": "Rs1,200 Cr defence order, 15% of revenue"}}`
     Keep each note to 12 words or fewer.

4. **Rebuild with the reviewed news and set the push text**
   ```
   python -m eod_agent rescore --overrides reports/latest/news_review.json --push-text "<text>"
   ```
   The push text must be 280 characters or fewer. Include:
   - the day's portfolio P&L against Nifty and the bullish/bearish counts;
   - then the 3 items that matter most, weighted by position size. Priority goes to conflicts between
     the signal and the long-term verdict: a BUY MORE name breaking down, a TRIM/REDUCE name at new
     highs ("trim into strength"), a stop breach, or material news.

5. **Final message** (this becomes the push notification body and the record of the run):
   - one portfolio line;
   - the top 5 alerts, each with the suggested action from `signals.json`;
   - any news that changed a signal;
   - the path to `reports/latest/report.html`.

   State plainly that the indicator is rule-based and not a trade instruction.
