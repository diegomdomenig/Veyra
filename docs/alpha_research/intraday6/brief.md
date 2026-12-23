# Round 6: trades inside the day

*2026-12-22. For the idea pairs, the critics and the judges of round 6.*

## What the owner wants

Rounds 3 to 5 found many true effects, but the trades that pay are almost all **auction to auction**: in at the open, out at the close, or
overnight. The owner now wants trades that **start or end during the session**: momentum and reversal within the day, news and filings that arrive
while the market is open, prices that react to each other minute by minute. Also wanted: ways to **rescue true effects that costs eat** by choosing the
stocks, the hours, the triggers or the way the order is filled. Be maximally ambitious and creative. New ideas, not a safe variation of a known one.

**The hurdle in one line:** an idea must plausibly earn more per trade than its cost, or say how the cost is avoided.

## Read first

1. This page to the end.
2. `docs/alpha_research/intraday6/ideas_taken.md`: 924 ideas already had, one line each, tested ones with their best number. Search it (Grep) for
   every idea you have. "Nobody has had it" is a claim you check, not a feeling.
3. `docs/alpha_research/intraday6/results_2012_2017.tsv`: all 3,238 tested variants on 2012-2017 (gross bp, t, cost bp, years up out of 6). Look at
   raw numbers in your area, above all at controls, wrong signs and odd sizes. Rules of the tested ideas: `intraday3/ideas/*.md`,
   `intraday4/ideas/*.md` (search by id), code in `src/veyra/research/intraday/rules/`.
4. `docs/alpha_research/intraday3/data_card.md` (what data we hold, and when each thing is known) and the docstring of
   `src/veyra/research/intraday/r3_data.py` (what a rule can read).
5. If your question is "when does this effect earn?": the trade store. `uv run --no-sync python -m veyra.research.intraday.r6_store list [text]` and
   `... show <id> --by hour,rank --where "rank<500 and vix>20" --value gross|p5|p15|p30|p60|p120|pc` cut the single trades of older rules (2012-2017)
   by hour, size, price, volatility, volume, news and retail share, and show the path after entry. It is still filling up during the night; a missing id
   isn't there yet. Every look is logged: ask a question first, then look. At most 25 looks per pair.

## Hard limits

- **Only 2012-2017 exists for you.** 2018-2021 will judge your ideas, 2022 and later is sealed. Do not open: `intraday3/results_2012_2021.md`,
  `intraday3/summary*`, `intraday4/results.md`, `summary.md`, `digest*`, `merge.md`, `overlap_with_book.md`, `intraday5/` (except `ideas.md` and
  the "Rule" parts of `talks/*/theses.md`), any `check*_2022_2023.md`, `book_2012_2023.md`, `PROJECT_CONTEXT.md`, `r3_confirm.py`, `r3_book.py`,
  the folder `live_trading/`, `data/research/intraday/r3/book*`, `r3/runs.parquet`, `r5/judged*`, git history, or logs in the scratchpad. If you
  see such a number by accident, say so in your report and don't use it.
- **No back-tests in this round.** The PC's memory is needed by the tests that are running. Never call `r3.run`, `r3_run`, `r5_run` or load `r3_data.load`.
  You may count events and coverage from parquet files with polars (lazy scans, a few columns, under 1 GB, one job at a time), without returns after the event.
- No downloads, purchases or paid services. No git command that changes anything. Edit only your own area's files. Never read `.env`. Never quote headlines,
  articles or filings. Never stop a process. Web search for papers is allowed in general terms (nothing about this project or its results).
- No trained models (trees, networks, regressions fitted to returns). Averages, shrunken means, betas, ranks and fixed weights are fine.

## What a trade costs (round trip, bp)

Median quoted spread (= round-trip spread cost of a trade in and out with marketable orders), 2013 / 2017:

| Size rank | 09:30-10:00 | 10:00-10:30 | midday | 15:30-16:00 |
|---|---|---|---|---|
| 1-100 | 4.4 / 4.6 | 2.9 / 2.8 | 2.4 / 2.2 | 1.7 / 1.5 |
| 101-200 | 5.7 / 7.3 | 3.8 / 4.2 | 3.0 / 3.1 | 2.2 / 2.2 |
| 201-500 | 7.1 / 8.9 | 4.9 / 5.2 | 3.8 / 4.0 | 2.7 / 2.7 |
| 501-1000 | 11.0 / 13.0 | 7.4 / 7.8 | 5.7 / 6.0 | 4.1 / 4.1 |
| 1001-1500 | 17.8 / 23.0 | 11.9 / 13.3 | 9.0 / 10.0 | 6.4 / 6.7 |
| 1501-2000 | 29.8 / 38.9 | 19.8 / 21.7 | 15.0 / 16.0 | 10.8 / 10.8 |

- **ETFs:** SPY 0.5, DIA, QQQ, IWM, TLT, GLD, HYG about 0.7-1.2, XLE and SMH 1.3-2.5, KRE 1.8-2.6, XLK 1.6-2.8, XBI 3-7, XLF 3.5-4.7, all day long.
- **Auctions** cost about 1.2 bp a side whatever the stock. So a trade entered at 11:00 and sold in the closing auction pays half a spread plus 1.2.
- **Limit orders** pay no spread, but fill when you are wrong. In our fill model a bar must trade through the limit. What we know: resting orders in the
  first minutes lose heavily (TS102: -4.9, t -30); resting far from a fair value in ranks 1-200 earns a little (LL77: 7.1 before 2.2 of cost).
- Impact is small at our size ($25,000 a trade); commissions are zero (Alpaca); the hedge (sector ETF or SPY) adds about 0.5-2 bp. A net or basket hedge
  over many simultaneous trades is cheaper than one per trade. ETFs outside our list of 33 have no intraday data.
- Orders: marketable, limit, market/limit-on-open (in by 09:28) and on-close (in by 15:50). Shorts need borrow; after a fall of 10% on the day before's close
  Rule 201 allows shorts only on an uptick for that day and the next. Reaction time: assume 5-60 seconds, never milliseconds.

## What rounds 3 to 5 taught (2012-2017 numbers)

1. **Real but too small:** the last half hour repeats a stock's habit (FL7 2.2, t 22); a score of short-term reversal (PF23 3.9, t 11.5, cost 5.4;
   beyond 2.5 deviations 5.6 at 6.3); heavy breakouts of ten-session highs (PF33 8.4 at 7.3, t 8.3); peers that lag at 09:45 (LL23 7.8 at 12.4);
   half-hour index momentum in ETFs (TS2 4.8 at 3.1, TS1 2.2 at 2.0); fades when the market moved, not the stock (PF6 6.5 at 4.3).
2. **Paid within the day:** insider purchases filed during the session (EV110 25 to the close, 21 in the first hour, 63 in three sessions, cost 12); big
   falls that begin in the session come back (TS60 73 to the close, PF45), dividend raises (EV34 30 same day); correlated pairs that part without news
   (LL57 10 same day, 21 in three sessions, cost 5.5); one leg follows after news on the other (LK64 13 at 5.5).
3. **Speed:** most reactions to news in large stocks are over in seconds; what lasts is in smaller names, unclear news, and prices that *should* react but
   haven't (linked companies, peers). Half of the peers' reaction comes in the first five minutes after the opening print.
4. **Selection beats prediction.** Agreement of independent reasons multiplies the gain (link graphs 1/2/3 agreeing: 5/13/22). Extreme tails of a good
   score sometimes help (reversal), sometimes only add noise.
5. **Signs flip with the clock.** The same move goes on overnight and reverses within the session. Falls on news before the open go on (71 to the
   close); falls that start in the session come back.
6. **Text pays when it gives a number** (dollars against sales), not by tone.
7. **What always looked good and wasn't:** effects only in ranks 1501-2000 before 10:00 (cost 30-40), entries at a price that was already gone, first touch
   triggers (they select local extremes), and thin cells found after many cuts.
8. Retail flow comes from sub-penny marks (`retail_ok` says when they can be trusted; the tick pilot of October 2016 to September 2018 disturbed
   many small stocks). Trade signs mean little when a stock is under Rule 201 (`locked`).

## An idea, written down

Every area ends with `talks/<area>/theses.md`: 12-20 ideas, best first, each with
- **id** `<PREFIX>-01` and a title in plain words;
- **story:** who is on the other side, why they pay, why it lasts, why it isn't arbitraged at our speed;
- **rule**, exact enough to code without asking: universe, trigger, minute it is known, entry (order type), exit, hedge, sizing, how many per day;
- **control** that would refute the story (same trade without the reason), and what number would kill the idea;
- 1-3 variants, fixed now;
- **arithmetic:** expected gross in bp, cost in bp from the table above for that size and hour, expected trades a year, capacity;
- **data:** have / must be built (how) / must be bought (at most two ideas per area);
- **nearest taken idea** (id) and what is really different.
Then one line each for the ideas you rejected, with the reason.

At least two thirds of the ideas must enter **or** leave between 09:35 and 15:55, and at least a third must do both.
