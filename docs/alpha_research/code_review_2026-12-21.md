# Code review, 2026-12-21: what changed and what is left for the owner

Five reviewers went through the repository: the data layer (A), SEC and alternative data (B), the
research engine (C), the intraday code (D) and the daily alpha libraries (E). Faults that would
change published or frozen results were first left alone and listed here. **The owner then approved
fixing them, and all eleven were fixed on 2026-12-22** (see the end of this page).

Coverage: E read about a quarter of the round-2 library closely;
most of it, and the dx, rx and ix alpha modules, were not read line by line.

## Changed

| Commit | What |
|---|---|
| 531f80f | READMEs and docs brought up to date, a stale test stub fixed |
| ee46489 | SEC and alternative data: safer downloads and resumes, null dates, faster passes |
| d8ca7f9 | Data layer: failures in downloads and builds no longer pass silently; the AI spending cap is safer |
| 719c583 | Intraday engine: faster minute backtests, hedge and calendar fixes |
| db6ff9b | Research engine: evaluation about 1.8 times faster, identical results |
| 8239181 | Two analyst families (AN78, AN79) that crashed on every variant; a smoke test that calls every round-2 alpha once |

Tests after all changes: 1,646 passed, 380 skipped.

## Faults that touch Strategy 1 or published results (fixed 2026-12-22)

| # | Fault | Size | Fix |
|---|---|---|---|
| 1 | `eps_sue` ignores stock splits. `r2/fu_changes.py` seems to do the same and feeds two Strategy 1 features (FC12, FC6) | 3,163 of 119,176 rows (2.7%); 1,340 have the wrong sign. Effect on the alphas not measured | adjust the year-ago figure for splits, rebuild |
| 2 | Expected dates after the last session count as the next session, or are dropped (FC12, FS90, EA24 in Strategy 1; EA71, FC82, `dx_ea_seasonality`) | only the last 1 to 30 rows of a panel. Small in a backtest, **matters when run live** | ready, not applied |
| 3 | MA26 (Strategy 1) and MA25 never flag "event tomorrow" on the last row | a live run would never get an MA26 score | take scheduled dates from `releases.parquet` |
| 4 | IN1 and IN61 (both Strategy 1): when two related owners report the same trade, the lower owner id is kept even if it was filed later. A small look-ahead | 121 of 192,237 purchase lines, 98 of 95,055 gift lines | keep the copy filed first |

## Faults in the data (fixed 2026-12-22)

| # | Fault | Size |
|---|---|---|
| 5 | Company names matched to the wrong security on one shared word | USAspending 39,179+ rows ($37.1bn of $2,781bn), DoD contracts 487 rows ($28.0bn), lobbying 3,621 rows |
| 6 | 13D/G "less than 5%" stored as 5.0 | 519 rows |
| 7 | Congressional trades counted twice | 2,577 of 53,817 (4.8%) |
| 8 | Merger proxy rows that use a later S-4 | 17 of 3,669 |
| 9 | O5 uses the filer's first filing date where a later one exists | 2,558 of 270,554 filer-quarters |
| 10 | EA15 and EA17 ignore when the year-ago value became available; IN8 uses sales without checking the filing date | not measured |
| 11 | `relations.py` `from_links("customer")` handles only one fiscal year | no caller found |

## Weak spots in the checks

- **The leak gate checked nothing for 4,042 of 5,824 round-2 alphas (69%).** They were recorded as
  "untestable" and let through. Proposal: before the full library re-run, report that share and test
  those alphas on a small slice of real data from before 2024.
- The gate misses look-ahead that enters through survival. `leak.assert_no_future_availability`
  catches it but isn't switched on. Proposal: call it from `check_alpha`.
- AI spending: a request that times out counts as $0, and `news/jev.run` is outside the ledger.
- The guard in `tests/conftest.py` misses native polars writes into existing folders.

## Smaller points

- "Cost / yr" in the composite strategy reports includes borrow (about 0.25% a year at gross 1).
- Published overnight hedges ignore ETF dividends and splits (`auction.py`, `eod.auction_days`,
  `r2_flows.etf_trades`).
- The round-2 dashboard tab stays empty until the full library re-run.
- If a trade-bucket build dies between a month's last day and its assembly, that month is never
  assembled. It did not happen in this build.

## What was done on 2026-12-22

The owner's decisions: fix all eleven faults, rescore Strategy 1, delete the old backups. AI reading
waits for more OpenRouter credit.

| # | Fix | Check |
|---|---|---|
| 1 | EPS is put on one share basis before quarters are compared (`eps_adj_q`) | Apple's June 2014 quarter, after its 7-for-1 split: -4.07 before, +0.98 now |
| 2 | Expected dates after the last session get their own row (`research/ahead.py`) | scores on a panel cut in August 2016 equal those of the full panel for FC12, FS90, EA24, EA71 and FC82; 1 to 6 cells differ in `dx_ea_seasonality` |
| 3 | The last row can be the eve of a macro release; later dates come from the published schedule | 58 of 58 eves flagged, 0 of 58 before |
| 4 | Of two related owners, the copy filed first is kept, in all five places | unit test; IN1 and IN61 pass the cut-panel test |
| 5 | 67 common words no longer name a company on their own | wrong matches 39,179 to 0 (USAspending), 487 to 0 (DoD), 3,621 to 0 (lobbying) |
| 6 | "Less than 5%" is 4.99 | 540 filings changed, nothing else in the table |
| 7 | A trade a member had already reported counts once | 53,817 to 51,058 trades (the review had counted 2,577 repeats; the rule drops 2,759) |
| 8 | Only an S-4 filed by the proxy's date decides its side | 23 event rows changed |
| 9, 10 | O5, EA15, EA17 and IN8 wait until what they read was public | not measured |
| 11 | Customer and supplier links use each supplier's latest filing | existing tests only; no caller |

**Strategy 1 rescored** on the corrected data. Of its 34 alphas, 29 came out identical. The largest
change is FC6: gross Sharpe 0.83 to 0.89 on 2012-2023. The same frozen models and settings, walk-forward
on 2016-2023 (gross / net Sharpe):

| Model | Frozen 2026-12-20 | Rescored |
|---|---|---|
| Equal weight | 1.96 / 1.23 | 1.98 / 1.24 |
| Ridge regression | 1.57 / 0.80 | 1.59 / 0.82 |
| XGBoost | 1.30 / 0.43 | 1.34 / 0.48 |
| LightGBM | 1.19 / -0.01 | 1.30 / 0.11 |

A control run on the old scores gives the frozen numbers exactly, so the changes come from the data.
LightGBM moves the most, but it also moved from -0.01 to 0.17 on nearly equal inputs in the holdout
run, so its gain is within its own noise. The conclusions stand, and equal weight still wins. The
frozen files stay as they are, and 2024-2026 was not looked at again.

MA26 needs one more thing before live use: the stored release calendar holds no future payroll or
CPI dates today, so it has to be refreshed from FRED regularly.

**Deleted:** the `u1000` backups (about 3.8 GB, each with a current version beside it) and `prof.out`
(a timing profile of one alpha from 2026-12-18). The dashboard still reads
`alpha_results_u1000_is2012_2019.parquet`, so that file stays. The three cache files stay.

**Seen on the way, not changed:** the SEC events build breaks a few ties in random order, so two
builds from the same files differ in some hundred of 1.66 million rows.
