# News, earnings and EDGAR books on the pseudo-holdout (2020-2021)

**Books:**
- N10: convertible issuance, day-0 short;
- N1 + N2: insider purchases, overnight and in session;
- N3: J-B at the auctions, with round 1's 09:35 J-B as a reference;
- N4: earnings-call reversal;
- N9: peer earnings read-through.

**One frozen run each, 2026-12-14 02:18-02:44 UTC.** Each book is logged once in [`reports/pseudo_holdout_log.md`](../pseudo_holdout_log.md), under the names `N1+N2 insider purchases`, `N3 J-B at the auctions`, `N4 earnings-call reversal`, `N9 peer earnings read-through` and `N10 convertible day-0 short`. Every engine evaluation is logged with `window="ph"` in `data/research/intraday/ph/runs.parquet`, apart from the in-sample trials. The full result tables, including 2020 and 2021, are in [`news_books/*.json`](news_books/).

**Code identity.**
- All five runs logged `8a9eeae+dirty:617c9723`.
- The exact source of each run is in [`code/{n1n2,n3,n4,n9,n10}.diff`](code/). Each file holds `git diff HEAD -- src` plus the full text of the untracked files under `src`, saved immediately before the run.
- `ph.commit()` hashes the tracked diff and the *names* of untracked files, not their contents. Edits to `ph_news.py` between runs therefore kept the same tag. The `.diff` files are the authoritative record.
- One code change happened between runs: the first N1 + N2 attempt crashed before any evaluation, on a missing `filed` column in `n1_events`. Nothing was computed or logged. The fixed code is in `n1n2.diff`.

**Reading rule (fixed in advance, same as the ix run).**
- Gross bp per trade on the PH ≥ ½ of in-sample: **held up**.
- Positive but below that: **faded**.
- ≤ 0: **flipped**.

Gross comes first. Net uses the in-sample cost model:
- auction legs: 1 bp a side plus the SPY hedge (`CM1`);
- continuous legs: the quote-calibrated model.

Positions are $25k a trade.

**How t and gross are computed.** t is the engine's day-clustered t: the mean over sessions of each session's per-trade mean gross. When a few busy days carry large moves, this can disagree in sign with the trade-weighted gross. The engine flags that (`sign_flip`), and the "day-weighted" column below shows it.

Nothing was re-tuned and no variant was added after the results were seen. The descriptive splits below (March-April 2020, event composition) are diagnostics of the logged runs, not new variants.

## In-sample reproduction (ported code, window="is")

| book | in-sample reference (`finalists.md` / round-2 caches) | ported code, IS | verdict |
|---|---|---|---|
| N10 all convertibles, MOO→MOC | 51.1 (3.2), n 400, net 47.1 | 51.111836 (3.2317), n 400, net 47.1118 | exact (all 4 rows match `i14.json` to 1e-6) |
| N1 all, MOO→MOC (+ k = 1, 3; drop2s; first2y) | 37.8 (6.9), n 2483, net 33.8 | 37.8204 (6.874), n 2483 | exact (all 9 rows match `i11_on*.json`) |
| N2 all, +1 min → close | 36.0 (6.3), n 640, net 25.4 | 36.0405 (6.311), net 25.406 | exact. first2y 42.59 (3.80) exact; +5: 30.96 (5.89) / net 20.4 against the report's 31.0 (5.9) / 20.4; +15: 22.46 (4.98) / 11.9 against 22.5 (5.0) / 11.9 |
| N3 I1 z2 / z3, MOO→MOC | 30.0 (2.36) net 26.8 / 47.3 (2.99) net 43.9 | 30.0047 (2.357) net 26.82 / 47.266 (2.993) net 43.94 | exact, by year too (40 11 20 44 41 68 37 −15) |
| J-B 09:35 reference, quote costs | 25.9 (4.6), net 13.3; by year 35 17 18 44 31 34 38 −10 | 25.889 (plain t 4.57; day-clustered t 3.40), net 13.25, n 4144 | exact |
| N4 `i16_call` | 51.9 (3.0), n 867, net 48.5 | 51.9314 (3.0356), net 48.490 | exact; `path_table` equals the cached one |
| N9 `i18_untyped` | 13.3 (11.2), n 52855, net 10.6 | 13.2969 (11.217), net 10.595 | exact; `peer_lists` equals the cached `peers.pkl` |

N2 was reproduced from the I11 in-session events alone. In-sample they were pooled with I12 before subsetting, and both ways give identical numbers.

Test: `tests/test_ph_news.py::test_n10_reproduces_in_sample` pins the N10 rows to 1e-9.

## Results

IS t is the day-clustered t. For J-B the in-sample report quoted a plain t over trades (4.6); the table shows the day-clustered 3.40 for comparability.

### N1 + N2 insider purchases (Form 4, EDGAR acceptance time)

Headline rows are **all MOO→MOC (k = 0)** for N1 and **all +1 min → close** for N2.

| variant | IS gross (t) | IS n / day | **PH gross (t)** | PH day-weighted gross | PH n / day | PH net | 2020 gross (t) n | 2021 gross (t) n | net 2020 / 2021 | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| **N1 all, MOO→MOC+0** | 37.8 (6.87) | 2483 / 1.23 | **12.2 (2.37)** | 33.9 | 683 / 1.35 | 8.2 | 7.2 (1.94) 402 | 19.3 (1.37) 281 | 3.2 / 15.3 | **faded** |
| N1 all, MOC+1 | 44.2 (5.91) | 2482 / 1.23 | 9.4 (3.04) | 67.3 | 683 / 1.35 | 5.4 | −37.5 (1.42) 402 | 76.4 (3.75) 281 | −41.5 / 72.4 | faded |
| N1 all, MOC+3 | 62.2 (5.15) | 2481 / 1.23 | −20.8 (2.63) | 77.7 | 682 / 1.35 | −24.8 | −90.1 (1.34) 402 | 78.6 (3.06) 280 | −94.1 / 74.6 | flipped |
| N1 drop2s, MOC+0 | 56.6 (3.53) | 243 / 0.12 | −62.2 (−0.80) | −45.1 | 91 / 0.18 | −66.2 | −88.8 (−0.86) 62 | −5.5 (−0.10) 29 | −92.8 / −9.5 | flipped |
| N1 drop2s, MOC+1 | 56.8 (2.60) | 243 / 0.12 | −114.9 (−0.49) | −50.4 | 91 / 0.18 | −118.9 | −168.5 (−0.52) 62 | −0.3 (−0.03) 29 | −172.5 / −4.3 | flipped |
| N1 drop2s, MOC+3 | 27.6 (1.37) | 243 / 0.12 | −377.0 (−1.73) | −219.1 | 91 / 0.18 | −381.0 | −527.0 (−1.64) 62 | −56.5 (−0.59) 29 | −531.0 / −60.5 | flipped |
| N1 first2y, MOC+0 | 61.6 (4.69) | 285 / 0.14 | 46.3 (1.78) | 76.3 | 94 / 0.19 | 42.3 | 74.4 (1.82) 45 | 20.6 (0.53) 49 | 70.4 / 16.6 | held up |
| N1 first2y, MOC+1 | 77.3 (4.50) | 285 / 0.14 | 94.2 (2.28) | 121.6 | 94 / 0.19 | 90.2 | 124.3 (2.00) 45 | 66.6 (1.14) 49 | 120.3 / 62.6 | held up |
| N1 first2y, MOC+3 | 83.0 (3.63) | 284 / 0.14 | 96.6 (1.64) | 122.8 | 94 / 0.19 | 92.6 | 150.0 (1.41) 45 | 47.6 (0.83) 49 | 146.0 / 43.6 | held up |
| **N2 all, +1 min → close** | 36.0 (6.31) | 640 / 0.32 | **134.6 (2.30)** | 97.1 | 123 / 0.24 | 120.4 | 156.3 (1.62) 91 | 72.6 (2.30) 32 | 140.7 / 62.9 | **held up** |
| N2 first2y, +1 min | 42.6 (3.80) | 86 / 0.04 | 616.7 (1.43) | 616.7 | 13 / 0.03 | 604.1 | 831.8 (1.19) 8 | 272.6 (1.55) 5 | 817.6 / 262.5 | held up (13 trades) |
| N2 all, +5 min | 31.0 (5.89) | 639 / 0.32 | 123.6 (2.23) | 87.2 | 124 / 0.25 | 109.5 | 147.4 (1.67) 92 | 55.1 (1.99) 32 | 131.8 / 45.4 | held up |
| N2 all, +15 min | 22.5 (4.98) | 640 / 0.32 | 91.6 (1.73) | 59.2 | 124 / 0.25 | 77.6 | 116.6 (1.51) 92 | 19.7 (0.93) 32 | 101.1 / 10.2 | held up |

**Reading.**
- **N1 faded.** The overnight Form 4 book makes 12.2 bp a trade against 37.8 in-sample, at about the same rate (1.35 a day).
  - Its day-weighted gross is 33.9: per-trade losses concentrate on a few busy days.
  - 2021 (19.3) is better than 2020 (7.2).
  - The multi-day holds swing with 2020: −37.5 and −90 bp a trade in 2020 against +76 and +79 in 2021. The t is positive while the trade-weighted mean is negative, which points to a handful of 2020 crash days.
  - Of the legs:
    - "first purchase in two years" held up (46 / 94 / 97 bp for k = 0 / 1 / 3);
    - "after a 2σ drop" flipped at every horizon, mostly in 2020.
- **N2 held up**, at 134.6 bp a trade (t 2.3, 123 trades), well above in-sample.
  - It rests on few trades and on 2020 (156 bp); 2021 gives 72.6.
  - The decay with entry delay is as in-sample: 135 → 124 → 92 bp for +1 / +5 / +15 minutes.
  - The first2y slice has only 13 trades, and its 617 bp mean is driven by a few large moves.
  - In-session costs are 14.1 bp a trade against 10.6 in-sample, and 11% of trades are above the participation cap against 5% in-sample.

### N3 J-B at the auctions (Jev agrees with a > 2σ pre-market gap)

| variant | IS gross (t) | IS n / day | **PH gross (t)** | PH day-weighted gross | PH n / day | PH net | 2020 gross (t) n | 2021 gross (t) n | net 2020 / 2021 | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| **I1 z2, MOO→MOC** | 30.0 (2.36) | 3093 / 1.54 | **84.2 (2.00)** | 58.3 | 420 / 0.83 | 80.9 | 129.3 (0.94) 181 | 50.1 (1.90) 239 | 125.9 / 46.8 | **held up** |
| I1 z3, MOO→MOC | 47.3 (2.99) | 2099 / 1.04 | 133.3 (2.19) | 90.9 | 271 / 0.54 | 129.8 | 173.3 (1.00) 120 | 101.4 (2.16) 151 | 169.8 / 98.1 | held up |
| J-B 09:35 → about 15:35 (reference) | 25.9 (3.40) | 4144 / 2.06 | 10.0 (0.83) | 17.4 | 599 / 1.19 | −4.7 | 7.8 (−0.65) 248 | 11.7 (1.52) 351 | −7.4 / −2.9 | faded |

**Reading.**
- **The auction version held up**: z2 makes 84 bp (t 2.0) and z3 133 bp (t 2.2). Both years are positive.
- March-April 2020 carries 46% of z2's total P&L (and 43% of z3's).
  - Outside those two months, z2 averages 48.6 bp and z3 82.5 bp a trade. This split is descriptive.
- **Trades are fewer than in-sample**: 0.83 a day against 1.54.
  - Jev name-days fell to about 2,700 a year from about 4,000, even though there were more Jev-scored articles.
  - Fewer of them pass the 2σ agreement test: σ is trailing and was high in 2020.
  - This was checked from counts, not returns, and is not a pipeline artefact. Pre-market coverage of the PH arrays is higher than in-sample: 51-53% of member-days have 08:00-09:25 volume, against 28-34% in 2017-19.
- **The 09:35 reference faded**: 10.0 bp gross and −4.7 net. The auction execution is what carried the PH result, as in-sample.

### N4 earnings-call reversal

| variant | IS gross (t) | IS n / day | **PH gross (t)** | PH day-weighted gross | PH n / day | PH net | 2020 gross (t) n | 2021 gross (t) n | net 2020 / 2021 | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| **`i16_call`, MOO→MOC** | 51.9 (3.04) | 867 / 0.43 | **45.9 (1.32)** | 36.0 | 312 / 0.62 | 42.6 | 34.4 (1.31) 149 | 56.3 (0.57) 163 | 31.3 / 53.0 | **held up** |

**Reading.**
- **Held up**: 45.9 bp a trade against 51.9, positive in both years.
- The t is low (1.3) on 312 trades. Trades are more frequent than in-sample (0.62 a day against 0.43), consistent with the larger extended-hours tape.
- The PH path table has no news open book, so `in_book` is empty. That flag is a diagnostic only and is not part of `i16_call`.

### N9 peer earnings read-through (untyped)

| variant | IS gross (t) | IS n / day | **PH gross (t)** | PH day-weighted gross | PH n / day | PH net | 2020 gross (t) n | 2021 gross (t) n | net 2020 / 2021 | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| **`i18_untyped`, MOO→MOC** | 13.3 (11.22) | 52855 / 26.3 | **15.4 (1.20)** | 7.1 | 9183 / 18.2 | 12.6 | 8.7 (−0.09) 3868 | 20.3 (2.56) 5315 | 5.8 / 17.5 | **held up** |

**Reading.**
- **Held up on the rule**: 15.4 bp a trade against 13.3, net 12.6, with a gross daily Sharpe of 3.2.
- The day-clustered t is only 1.2 (in-sample 11.2), and the day-weighted gross is 7.1. Busy read-through days do much better than thin ones.
- 2020 is flat on the t (8.7 bp, t −0.1). 2021 is solid (20.3 bp, t 2.6).
- Trades are fewer: 18 a day against 26.
- 9% of trades are above the auction participation cap.

### N10 convertible issuance, day-0 short

| variant | IS gross (t) | IS n / day | **PH gross (t)** | PH n / day | PH net | 2020 gross (t) n | 2021 gross (t) n | net 2020 / 2021 | reading |
|---|---|---|---|---|---|---|---|---|---|
| **all convertibles, short MOO→MOC** | 51.1 (3.23) | 400 / 0.20 | **45.3 (1.14)** | 174 / 0.34 | 41.3 | −23.6 (−0.58) 92 | 122.5 (2.16) 82 | −27.6 / 118.5 | **held up** |
| all convertibles, reversal MOC d → MOC d+5 (killed in-sample) | 27.1 (0.96) | 400 / 0.20 | 0.7 (0.09) | 174 / 0.34 | −3.3 | 111.1 (0.88) 92 | −123.3 (−0.72) 82 | 107.1 / −127.3 | faded |
| size ≥ 3%, no buyback, short MOO→MOC | 55.2 (2.03) | 166 / 0.08 | 6.6 (−0.50) | 59 / 0.12 | 2.6 | −48.7 (−1.34) 33 | 76.6 (2.00) 26 | −52.7 / 72.6 | faded |
| size ≥ 3%, no buyback, reversal (killed) | 27.7 (0.45) | 166 / 0.08 | 157.7 (1.09) | 59 / 0.12 | 153.7 | 332.3 (1.42) 33 | −63.9 (−0.38) 26 | 328.3 / −67.9 | held up (59 trades, t 1.1) |

**Reading.**
- **The headline held up on the rule**: 45.3 bp against 51.1, on 174 trades, which is about 87 a year against 50 in-sample, as 2020-21 issuance was heavy.
- It is split by year: 2020 lost 23.6 bp a trade and 2021 made 122.5 (t 2.2). The overall t is 1.1.
- The size ≥ 3% filter did worse than all convertibles (6.6 bp), as in-sample, where it did not help either.
- The killed reversal stayed near zero for all convertibles. The size ≥ 3% reversal shows a large but insignificant 158 bp, all from 2020.
- **Event composition** (2020-21 PH sessions):
  - overnight 8-Ks typed "convertible" by Jev: 147;
  - 424B covers: 30;
  - in-session 8-Ks (dedup only): 5.
  - The in-sample counts were 319 / 85 / 14 over 8 years.
- The market cap now comes from the development panel at the event's own date: the PH median is $8.7bn for 8-Ks. It is no longer the 2019-12-31 figure (trap fixed).

## Inputs built for the PH (all under `data/research/intraday/ph/`, never in an in-sample root)

**N10 EDGAR fetch** (`veyra.sec.r2_overnight.download("8k", accns=...)`, the existing fetcher, ≤ 6 requests/s, User-Agent from `.env` via `SecClient`).
- 16,321 overnight 8-Ks of 2020-21:
  - the members of the development panel at the trade session ±1-2 sessions, a superset of the PH dataset's members;
  - 0 errors and 0 missing, in 45.6 minutes;
  - 5.5 GB streamed and 176 MB stored (gzipped, trimmed to the 8-K and EX-99s).
- 10 more filings accepted 2019-12-31 to 2020-01-01. Their trade session is 2020-01-02, so the in-sample fetch had skipped them.
- One 2021-12-31 evening filing is *filed* 2022-01-03. It was excluded: its trade session is in 2022.
- Raw files are in the standard layout `data/raw/sec/eightk_overnight/8k/{2020,2021}` and the same manifest (as the 424B and NT files already were). Readers filter by year.

**N10 typed Jev scoring.**
- Same model (`typesafe/jev-1.14`; the snapshot `jev-1.14-20261014` is identical to the in-sample one), same `TYPED_QUESTIONS`, `r2_edgar.jev_custom`.
- Into `ph/news_jev/r2_edgar/typed/anon`.
- Units scored:
  - 2,051 overnight typed units (PH-dataset members, `typed_prefilter(text, text[:150])` exactly as in-sample);
  - 215 in-session typed units;
  - 84 December-2019 units, which reuse their in-sample answers.
- **Cost: $0.118 for 2,182 units.** A 40-unit sample priced first: $0.0021, an estimate of $0.117. The hard cap was $2.
- 253 units were typed "convertible".

**Other PH inputs.**
- N10:
  - `ph/r2_edgar/offer_events.parquet`: 424Bs from 2019-12-01, typed by `offering_type`;
  - `typed_units_{insession,overnight}.parquet`;
  - `i14_events.parquet`.
- N1 / N2: `ph/r2_edgar/i11_events.parquet`, the Form 4 purchases placed on the PH dataset, with `second` / `drop_z`.
- N3: `ph/r2_sharpen/pm_*.npy`, the pre-market arrays for 2020-21 on the PH dataset grid.
- N4: `ph/r2_earnings/paths.parquet`, built by the group-A agent with the same `build_paths(earn=news.earnings_releases(2019-12-01, 2021-12-31))`. It was reused, not rebuilt.
- N9 used it too, and recomputed `peer_lists` on the PH view.
- The PH auction dataset (`ph/auction/v2`, 2018-01-02 .. 2021-12-31) was used only through `AU.View(window="ph", allow_ph=True)`.

## Frozen parameters (all code constants or in-sample choices; nothing estimated on 2020-21)

- **N1 / N2:**
  - Form 4 code P, non-derivative, original forms, no 10b5-1 flag;
  - ≥ $250k, or ≥ $100k for a CEO or CFO (regex `_CXO`);
  - 10%-owner funds dropped;
  - first2y = 730 days, point in time; second = 7 days;
  - drop_z: w = 5, z < −2 on the trailing 63-session `sig_cc`;
  - overnight cut 09:20; MOC lead 10 minutes; last in-session entry 30 minutes before the close;
  - k ∈ {0, 1, 3}; delays 1 / 5 / 15 minutes.
- **N3:**
  - Jev v1 anon, conf ≥ 0.8, P(max) ≥ 0.5, not earnings or price commentary, news cut 09:20;
  - z ∈ {2, 3} on the 09:25 gap minus SPY's, over the trailing 63-session `sig_cc`;
  - late volume ≥ 2,000 shares.
  - The 09:35 reference: conf 0.8, not earnings, gap z > 2 (trailing 63-session daily σ from the panel), 3-minute VWAP from 09:35, held 360 minutes, quote costs.
- **N4:**
  - headline [t_r+5, t_r+30); call [t_r+90, t_r+120); pre-open [08:55, 09:25);
  - `t_r` from Benzinga refined by the 8-K anchor rule, capped at 09:10;
  - ≥ 3 trades per window; frac 0.5, min_c 1σ, min_vol 0.2% of ADV.
- **N9:**
  - |gap z| > 4 with earnings or a Jev earnings / guidance article;
  - peers: top-5 10-K text peers plus all named competitors, point-in-time segments;
  - β 0.25; max_follow 0.5; per-day median demeaning; untyped (s = +1).
  - Driver labels are not used: PH sources carry `nolabel`, and no new Jev spend was needed.
- **N10:**
  - `_RX` cover regexes in a 2,500-character window; `typed_prefilter`; `TYPED_QUESTIONS` (Jev 1.14);
  - first event per company within 5 days;
  - size = parsed amount over the prior session's market cap, ≥ 3%; buyback regex;
  - short MOO→MOC; reversal MOC d → MOC d+5.

## Traps handled

- **r2_edgar:**
  - `_sessions`, `hold_log`, `eval_overnight`, `_run_logs`, `run_to_close`, `subset` and `_log` take the context's window;
  - `Ctx(window="ph", allow_ph=True)` loads the PH dataset;
  - `panel_for("ph")` replaces `panel_is()` in the PH, giving the development panel through 2021-12-31;
  - `market_cap_at(ev, window)` uses that panel, with fundamentals cut at 2021-12-31;
  - `report_row(n_years=)`.
- **N1 k = 0 was restored**: k ∈ {0, 1, 3} are all run.
- **`r2_earnings.peer_lists`** maps an open-ended last segment to `len(v.dates)`, so 2021-12-31 is kept. This is byte-identical in-sample: the cached `peers.pkl` is reproduced.
- **N3:**
  - `jb_book` (the in-sample trade cache) is not reused. The 09:35 reference was rebuilt from scratch with `minute_events.run_many(window="ph")`.
  - `r2_sharpen.auction_trades` / `in_sessions` take a window.
  - `build_premarket(ad=, root=)` builds the PH arrays and refuses the in-sample root.
- **Jev coverage**: scored articles total 75,021 in 2020 and 92,371 in 2021, equal to the units in the scoring log. Nothing is unscored.

## Caveats

- **Jev soft look-ahead (N3, N9, N10).** Jev (`typesafe/jev-1.14`) is a model trained after 2021, so it may know 2020-21 outcomes. Its text is anonymised (Company A / B), which limits this but does not remove it.
  - N3 uses Jev's direction.
  - N9 uses only Jev's "earnings / guidance" category flag to admit sources.
  - N10 uses Jev's filing type.
- **March 2020.** Several books are dominated by the crash weeks (N3: 46% of P&L in March-April 2020; N1's multi-day legs and drop2s; N2's 2020).
  - Spreads and auction conditions then lie outside the 2012-19 quote-cost calibration, so 2020 net figures are less reliable than gross.
  - The trade-weighted and day-weighted grosses disagree for several N1 rows.
- **Small samples.** Several readings rest on fewer than 130 trades (N2: 123 trades; N2 first2y: 13; N10 size: 59). Most PH t-stats are between 1 and 2.4.
- **Boundary night.** Trades from the 2019-12-31 → 2020-01-02 overnight count in the PH (exit session), as in the shared auction convention.

## Code and tests

- New module `src/veyra/research/intraday/ph_news.py`, one function per book with `window="is"` by default:
  - `n10`, `n1`, `n2`, `n3`, `jb_0935`, `n4`, `n9`;
  - builders `n10_inputs`, `n3_arrays`, `earnings_paths`;
  - Jev scoring `n10_score`;
  - `log_book` / `save_code_diff`.
- Additive window parameters:
  - `alphas/r2_edgar.py` (see "Traps handled"); also `offering_events(start, end)`, `eightk_units(years, cx=, start=)`, `jev_cached` / `jev_custom(root=)`;
  - `alphas/r2_sharpen.py`: `build_premarket(ad=)`, `auction_trades(window=)`, `in_sessions(window=)`;
  - `alphas/r2_earnings.py`: the `peer_lists` fix.
- In-sample defaults are unchanged and reproduce exactly.
- Tests: `tests/test_ph_news.py`.
  - The PH path needs `allow_ph`.
  - 2022 is refused by `eightk_units`, `offering_events` and `build_premarket`.
  - In-sample roots are refused for PH builds.
  - The cache roots are separate.
  - The N10 in-sample pin.
- Full suite: 721 passed.
