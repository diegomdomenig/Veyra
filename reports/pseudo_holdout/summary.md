# Pseudo-holdout 2020-2021: summary of the finalist run

The finalists picked in [finalists.md](../intraday/finalists.md) were each run once on 2020-01-02 to 2021-12-31: 14 intraday books plus the 13 daily ix alphas. The in-sample state was frozen in commit `7c1f3bb` and the 2020-21 safeguards in `8a9eeae`.

Each book was ported with one window setting. Each reproduced its in-sample number before its single 2020-21 run, and nothing was estimated on 2020-21. Every run has one line in [pseudo_holdout_log.md](../pseudo_holdout_log.md). The exact code of each run is in [code/](code/).

**Reading rule, fixed before any run:**
- **held up:** 2020-21 gross is at least ½ of in-sample (per trade for books, Sharpe for daily alphas);
- **faded:** above 0 but below that;
- **flipped:** 0 or below.

Detailed reports: [auction_books.md](auction_books.md), [news_books.md](news_books.md), [other_books.md](other_books.md). (The report on the 13 daily alphas was deleted on 2026-12-31: git tag `daily-alphas-final`.)

## Intraday books

Gross bp per trade; t is the engine's day-clustered t. "IS" is 2012-2019; "PH" is 2020-21.

| book | IS gross (t) | PH gross (t) | PH trades | 2020 / 2021 | reading | comment |
|---|---|---|---|---|---|---|
| A1 dividend pay date | 12.5 (8.2) | 11.7 (2.9) | 767 | 7.6 / 16.7 | held up | Positive in both years; the clearest book result. |
| A7 close seasonality | 5.7 (15.0) | 7.0 (6.1) | 2,846 | 6.7 / 7.2 | held up | Strongest statistically; net about 0, so it needs a cost lever. |
| N2 insider purchase, in session | 36.0 (6.3) | 134.6 (2.3) | 123 | 156 / 73 | held up | Small sample; 2020 is crash-heavy. |
| N1 insider purchase, overnight (MOO→MOC) | 37.8 (6.9) | 12.2 (2.4) | 683 | 7.2 / 19.3 | faded | The "first 2 years" variant held up; "drop2s" flipped. |
| N7 earnings gap at the auctions | 23.8 (3.8) | 23.9 (1.4) | 1,610 | 17.6 / 28.4 | held up | Same edge per trade. |
| N8 = N7 + pre-open tape filter (post hoc) | 45.1 (5.8) | 24.4 (1.2) | 1,067 | 26.4 / 23.0 | held up (0.54) | The filter added nothing over N7. |
| N3 J-B at the auctions, z2 / z3 | 30.0 (2.4) / 47.3 (3.0) | 84.2 (2.0) / 133.3 (2.2) | 420 / 271 | 129 / 50 (z2) | held up | March-April 2020 is 46% of the P&L; about 49 bp a trade outside it. The 09:35 J-B reference faded. |
| N4 earnings-call reversal | 51.9 (3.0) | 45.9 (1.3) | 312 | 34 / 56 | held up | |
| N9 peer earnings read-through | 13.3 (11.2) | 15.4 (1.2) | 9,183 | 8.7 / 20.3 | held up | Low t on PH despite many trades; the trades are clustered in time. |
| N10 convertible day-0 short | 51.1 (3.2) | 45.3 (1.1) | 174 | −24 / 123 | held up | 2020 negative; the size/no-buyback cut faded. |
| N5 J-C to MOC: confirmed / all | 32.2 (3.5) / 13.4 (5.5) | 16.5 (1.5) / 17.1 (2.4) | 216 / 1,787 | −17 / 57 (confirmed) | held up (0.51) / held up | "Confirmed" was no better than all J-C. |
| N6 earnings open book | 28.1 (4.0) | 27.8 (1.8) | 2,525 | 48.8 / 6.6 | held up | 2021 is weak, continuing the in-sample decay. |
| L1/L2 liquidity fades C2′ / C1′ | 35.6 / 18.3 | 35.2 (1.2) / 22.5 (1.6) | 3,610 / 6,123 | | held up | The 10 best days make about 200% of gross, led by 2020-03-12; no better than plain C1/C2. |
| A3 auction composite B | 8.4 (8.1) | 4.8 (1.3) | 19,320 | 1.8 / 7.8 | held up (0.57) | The tug-of-war variant flipped. |
| A4 LOO ladder | 11.3 (4.4) | 5.7 (0.3) | 4,368 | 11.4 / 1.2 | held up (0.51) | Net negative; at the threshold. |
| A2 S&P 500 deletions | 40.7 (3.7) | 101.5 (0.07) | 18 | | no evidence | 10 event days. |
| A6 SPY momentum | 6.2 (3.9) | −0.5 (−0.1) | 151 | 3.9 / −9.4 | flipped | Made money only in March 2020. |

## Daily ix alphas (13)

- **Held up (3):** `vs_pre_cut_shock`, `rev_pre_cut` and `trf_chg1_1530`. The last has an IC of about 0.
- **Faded (6)** and **flipped (4)**.
- Net of costs, 11 of 13 are negative.


## Overall reading

- **Strongest evidence:** A1 dividend pay date, A7 close seasonality, N7 earnings gap at the auctions, and N2 insider purchases in session. Of these, only A7 has a t above 3; two years is a short test.
- **Held up, but the result rests on the 2020 crash or a few days:** N3, the L1/L2 fades and the overnight N1 legs. 2020 trading costs lie outside the 2012-19 quote calibration, so 2020 net is optimistic.
- **Pattern:**
  - Books built on forced or mechanical flows, or on information events, mostly kept their edge per trade: dividend reinvestment, close-auction imbalance, earnings and insider filings, convertible hedging.
  - Post-hoc filters (N8, N10 size, J-C "confirmed"), price-pattern signals (A6, most ix) and refinements over plain versions mostly did not add anything.
- **Caveats:**
  - **Jev soft look-ahead:** N3, N5, N9, N10 and the L1/L2 no-news filter use Jev, an LLM trained after 2021, on anonymised text.
  - **Per-trade vs day-clustered t:** several rows have a positive per-trade mean but a day-clustered t of the opposite sign, or the reverse. See the detailed reports.
- **What next is the owner's call.** The candidates to carry forward toward the sealed 2022+ holdout are listed above.

## Known issue with the logged code identity

All book runs are logged as `8a9eeae+dirty:617c9723`. `ph.commit()` hashes the tracked diff plus only the *names* of untracked source files, so that tag does not tell the runs apart. The per-run `.diff` files in [code/](code/) are the authoritative record, and the commit that follows this run contains the final state of that code. `ph.commit()` should hash file contents before any future pseudo-holdout or holdout run.
