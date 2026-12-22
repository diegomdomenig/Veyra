# Code review, 2026-12-21: what changed and what is left for the owner

Five reviewers went through the repository: the data layer (A), SEC and alternative data (B), the
research engine (C), the intraday code (D) and the daily alpha libraries (E). Faults that would
change published or frozen results were **left alone and are listed here**, as decided on
2026-12-21. Everything else was fixed.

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

## Faults that touch Strategy 1 or published results (nothing applied)

| # | Fault | Size | Fix |
|---|---|---|---|
| 1 | `eps_sue` ignores stock splits. `r2/fu_changes.py` seems to do the same and feeds two Strategy 1 features (FC12, FC6) | 3,163 of 119,176 rows (2.7%); 1,340 have the wrong sign. Effect on the alphas not measured | adjust the year-ago figure for splits, rebuild |
| 2 | Expected dates after the last session count as the next session, or are dropped (FC12, FS90, EA24 in Strategy 1; EA71, FC82, `dx_ea_seasonality`) | only the last 1 to 30 rows of a panel. Small in a backtest, **matters when run live** | ready, not applied |
| 3 | MA26 (Strategy 1) and MA25 never flag "event tomorrow" on the last row | a live run would never get an MA26 score | take scheduled dates from `releases.parquet` |
| 4 | IN1 and IN61 (both Strategy 1): when two related owners report the same trade, the lower owner id is kept even if it was filed later. A small look-ahead | 121 of 192,237 purchase lines, 98 of 95,055 gift lines | keep the copy filed first |

## Faults in the data (nothing applied)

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

## Decisions for the owner

1. Fix 1 to 4 now, and score Strategy 1 again? It would no longer match the frozen version.
2. Fix 5 to 11 before the full library re-run?
3. Delete the old `u1000` backup folders, and `prof.out` in the repository root (origin unknown)?
4. Keep three cache files a reviewer wrote into `data/research` (`fs88/switch_v1_2023_*`,
   `fs88/switchin_v1_2023_*`, `dx_ev2/fb6_measures_v1_2023_*`)? They look like valid builds.
