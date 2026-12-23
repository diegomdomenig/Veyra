# Progress report: the paper trading system, 2026-12-23, 11:30 New York time

*From the agent that built `veyra_live/`, for the agent that takes over (owner's decision, 2026-12-23).
`HANDOFF.md` says what to build, `DESIGN.md` how the parts fit and how to run them, `AUDIT.md` what to fix. This file says what was done,
what was tested, and where things were left.*

> **If you are a research agent looking for or testing trade ideas, stop here.** Same reason as in `HANDOFF.md`.

## 1. Where it stands

- **Built, committed and pushed.** The last change to `veyra_live/` and its tests is `28a9c427`; the audit read the same code.
- **Trades in the code:** EV111 and EV110 (always on), EV122, EV39, EV12 and LL58 (only with `--news`). Of these, EV12, EV122 and LL58 have left the
  strategy, and are still in the code.
- **No strategy order has ever gone to Alpaca.** Only one-share tests have, plus one two-share sell that was refused.
- **None of the 14 fixes in section 3 of `AUDIT.md` has been started.** Nor have I checked its findings one by one.
- **Nothing of mine is running.** On the owner's word I stopped the simulated day at about 11:23, and the closing-auction test and two measurements
  that were waiting.
- **The paper account holds four test positions:** CSCO +1, KO +1, XLV +1, XLU -1. No probe order is open. See section 5.

## 2. What was done

1. Connection and order types (handoff steps 1 and 2), with `probe.py`. Everything but the closing auction is tested.
2. The insider trades: EDGAR reader, rules, daily norms, live prices, engine, journal, guard, simulated broker, report, supervisor (`watch`).
3. The four news trades: Benzinga, 8-K and results-time reader, rules, and the first 15 minutes of a session.
4. Four reviews by independent subagents. Every finding of the last one (7) was reproduced on the simulator and fixed.
5. The last change, `28a9c427`: what the opening auction leaves unfilled is bought at the market, until 09:40. Reason in section 4.

## 3. Tests and their results

| Test | Result |
|---|---|
| Unit tests, run again today at 11:25 | 325 passed; ruff clean |
| Rules against research's trades, 2012-2021 (`replay.py`) | No unexplained difference |
| Whole past sessions with failures on purpose (`rehearse.py`) | 24 weeks passed, 22 of them with failures; after the last review's fixes 14 and then 5 more; after `28a9c427` 6 more |
| Six deliberate faults put into the engine | The rehearsal caught all six, and passed the unbroken engine. Last run before `28a9c427` |
| Random orders and failures, by the last reviewer (about 1,000 simulated sessions) | No double and no oversized order |
| Random tester, 48 runs | Only expected leftovers: part-filled closing auctions, stocks halted at the close, the program off at the close |
| Simulated day | Stopped halfway, see section 4 |

What these do **not** cover:

- Rehearsals switch the limit of 100 orders a minute off, and the simulated broker answers at once. They say nothing about order speed (`AUDIT.md`, section 5).
- The shadow day's broker fills every auction order in full, at the quote after the auction.
- Rehearsals with failures are not exactly repeatable, even with a fixed seed, because of threads.

## 4. Today so far (23 December)

**Simulated day** (07:05 to about 11:23, all six trades, no orders sent)

- The start worked: 2,012 names, clock within 0.1 s, 588 Forms 4 in the daily index and none missed. Eight members are not listed at Massive: TECH, AES, MKTX, VAL, HZO, IRDM, PSNL, OGN.
- Decisions:

| Trade | Stock | Outcome |
|---|---|---|
| EV111 | KOD, 223 shares | Bought, hedged with XLV |
| EV111 | NAT, 2,381 shares | Bought, hedged with SPY |
| EV111 | IE, 786 shares | Bought, hedged with XLB |
| EV12 | CHDN, 262 shares | Bought at 09:45:05, hedged with SPY |
| EV122 | HUBG, short | Skipped: not easy to borrow |

- The opening hedges went out at 09:31:05, a second after the simulated fills.
- One alert, at 07:05: the first request for filings timed out. The log has 41 failed filings requests by 11:18; the later ones raised no alert (`AUDIT.md`, points 2 and 14).
- **Not seen: exits, release of the hedges, and the day's report.** No live day has gone through its close yet.

**News reader alone, 05:50-07:00:** 689 polls, median 0.78 s, longest 1.70 s. Items arrived about 4 s after publication. 16 filings requests timed out; all were caught up and nothing was missing.

**Price data (Massive)**

| What | How late |
|---|---|
| Opening prints | 0.9 s after the trade |
| 1,008 openings in one go | 1.3-1.9 s, none missing |
| Finished minute bars | 1.2-2.0 s after the minute in the session, 3.8 s at 09:25 |
| Quotes, 200 largest names | Median age 1.2 s at 09:32 and 0.9 s at 10:30; 33 s at 09:25 |

**Orders on the paper account**

| Test | Result |
|---|---|
| Opening auction: SPY and XLF long, XLE short, one share each | **All three expired unfilled**, between 09:30:30 and 09:31:51 |
| Opening order sent after 09:28 | Refused (403) |
| Market buy, sell and short around 10:00, six orders | All filled |
| Selling two with one held | Refused (403): going from long to short takes two orders |
| Time until Alpaca accepted an order | 0.5-0.7 s at 09:15; **2.3-7.3 s around 10:00** |
| Time from then to the fill | 0.7-1.6 s |
| Reads | Median 0.09-0.35 s, longest about 0.66 s |

- `AUDIT.md` (section 2) says that paper fills auction orders at the quote after the open. That is how Alpaca describes it. In our three tests they did not fill.
- So paper buys the opening trades at the market a little later. By the audit's figures that costs much of the edge, and paper profit will read too low.
- Order speed at 09:25-09:28 has not been measured.
- Raw log: `data/live/probe/log.jsonl`.

## 5. Left half done

1. **Closing-auction test.** It was due at 15:42 today. From `live_trading/`, between 15:40 and 15:50:
   `../.venv-live/Scripts/python -m veyra_live.probe closing`, then `... probe show` after 16:05. It sends one `cls` order for each of the four test positions. If those don't fill
   either, positions would stay overnight, so the exits have to change before any paper order of the strategy (for example to the market shortly before 16:00).
2. **The four test positions must be gone before the engine runs with `--orders`.** It opens nothing new while the account and its book differ.
3. **The shadow journal still holds four simulated positions and their hedges** (`data/live/shadow/journal.sqlite`). They were due out at today's close. The next shadow `watch` takes them
   over as overdue. For a clean start, move the journal aside first.
4. **Bar lag at 15:40** was not measured (`barlag.py`, below).
5. **24 December closes at 13:00**; the engine opens no trades on half days. The next full session is Monday 28 December.

## 6. Known gaps that are not in `AUDIT.md`

- An 8-K list with a gap at the start, as after a long weekend (28 December may be one), stops all news trades for that day.
- The research data lacks the opening auctions of names listed on the Texas Stock Exchange (DDS, CFR, CECO, TXCP, IBOC). The live side handles them.
- $2M of buying power is just enough for a full $1M book and its hedges.
- The 5% cap on auction volume is per stock and opening here, and per trade in the backtest.
- The shared universe table needs a refresh within about 11 months.
- Purchases under a 10b5-1 plan are treated like any other, as in the tested rule.

## 7. Waiting for the owner

Asked, and not answered as of this report:

1. Paper orders for EV111 and EV110 from Monday 28 December. I tied this to two conditions: the 14 fixes are tested, and closing orders work.
2. A Windows scheduled task that starts `watch` at 07:05 on weekdays.
3. Phone alerts through ntfy.sh. Built; on once `NTFY_TOPIC` is in `.env`. The text of each alert would go to that service.
4. Windows active hours. An update may restart the PC between 11:00 and 17:00 now; I suggested 06:00-23:00. I have not touched the setting.
5. Alpaca's plan for auction orders, and the questions for its support (`AUDIT.md`, section 2).

What the owner told me for this work: "Paper account only. Ask me before any purchase or sign-up."

## 8. Test scripts

They were in temporary folders; copies are in `data/live/tools/2026-12-23/` (not in git). Run them from `live_trading/`. Some of the reviewers' scripts contain paths to their old folders.

| Script | What it does |
|---|---|
| `reh5.sh "2018-02-05 5 0.1 3" ...` | Several rehearsals side by side: first date, sessions, failure rate, seed. `P=` how many at once, `T=` time limit in seconds |
| `mut.py <fault>` | A rehearsal with one fault in the engine: `no_1030`, `no_hedge_till_15`, `tenth_size`, `entries_lost`, `sides`, `exit_at_open`; `none` for the unbroken engine. Then the arguments of `rehearse` |
| `dbg4.py` | Orders and hedges of one ETF after a rehearsal |
| `dryn.py` | The whole runner on real data with a moved clock; needs `PYTHONPATH=.` |
| `barlag.py 15:40` | How late minute bars and quotes are at that time |
| `review_last/`, `review_state2/` | The reviewers' random testers and proofs |

The simulated day's log is `data/live/shadow/watch.log`, and the copy of the code it ran is `data/live/code/20261223-070503/`.
