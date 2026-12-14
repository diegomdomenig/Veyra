# Round 2, batch 5: earnings and analysts (I16 + M30, I19, I20, I18)

**Window:** in-sample 2012-2019 only. No 2020+ return, bar or article was read for an evaluation (the Jev cache file holds 2020-21 scores; they are filtered out on load).
**Execution:** every trade is auction to auction through the auction family's evaluator (`auction.evaluate`): MOO -> MOC of session d ("id") or MOC of d-1 -> MOO of d ("on"), SPY-hedged at the auctions, $25k a trade, 1 bp a side (3 bp a side shown as "net @3bp"). "Capped" = $25k above 10% of the smaller auction's dollar volume.
**Code:** `src/veyra/research/intraday/alphas/r2_earnings.py`; tests `tests/test_r2_earnings.py` (12 tests, synthetic data, all timing rules). Cached tables: `data/research/intraday/r2_earnings/` (`paths.parquet`, `path_table.parquet`, `analyst_articles.parquet` (structured fields only, no text), `pt_events.parquet`, `driver_sources.parquet`, `i18_trades.parquet`). Scratch scripts: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\r2_earnings\`.
**Trials:** 68 runs logged under `family="r2_earnings"` in `runs.parquet`, plus about 60 diagnostic slice tables (not logged; listed where used).
**Jev spend:** $0.153 of the $2 budget (OpenRouter key usage $33.017 before, $33.169 after): 5,463 driver labels for I18 plus three pilots of 40-60 units; about $0.000024 a unit. Cache: `data/research/news_jev/v1/r2_driver/anon` (`source="r2_driver"`), anonymised text only. No Benzinga text or headline is quoted here.

## Results first

| # | candidate | idea | status | trades/day | gross bp (t) | net bp (1 bp / 3 bp a side) | Sharpe g / n | yrs + | top-5% days | capped | outside C and the open book |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **C restricted to an active pre-open tape** (C = earnings gap \|z\| > 4 at 09:25, follow, MOO->MOC; active = at least 30 trades in 08:55-09:25) | M30 (post hoc) | **candidate** | 2.49 | **45.1 (5.8)** | 42.3 / 36.7 | 2.27 / 2.14 | 8/8 | 1.01 | 0.4% | n/a (a filter of C) |
| 1' | same, at least 100 trades | M30 (post hoc) | variant | 1.78 | 54.0 (5.5) | 51.1 / 45.3 | 2.31 / 2.19 | 8/8 | 1.00 | 0.3% | |
| 2 | **Follow the post-headline path**: every earnings release reached through the extended-hours tape; side = sign of the move from the headline point (release + 5-30 min VWAP) to the 08:55-09:25 VWAP, when it is at least 1 overnight sigma | M30 (post hoc) | **candidate** | 3.07 | **30.8 (4.2)** | 28.1 / 22.6 | 1.85 / 1.69 | 7/8 | 1.23 | 0.8% | **29.1 (3.0)**, 0.83/day |
| 3 | **Call window against the headline** (after-close releases: the release + 90-120 min VWAP moved against the headline move by at least half of it, at least 1 sigma, on 0.2% of ADV): trade the call's direction | I16 (pre-registered) | **passes** | 0.43 | **51.9 (3.0)** | 48.5 / 41.6 | 1.21 / 1.13 | 8/8 | 1.96 | 0.6% | **53.9 (2.8)**, 0.23/day |
| 4 | **Unprompted downgrade with an agreeing gap** (downgrade usable at the open, previous day calm and no earnings; 09:25 gap at most -1 sigma): short MOO->MOC | I19 E3 (gap filter post hoc) | candidate | 2.30 | **17.4 (4.6)** | 13.4 / 5.4 | 1.50 / 1.16 | 7/8 | 1.48 | 1.2% | 11.0 (3.2) outside a J-B-like set |
| 4' | E3 as specified (no gap filter) | I19 E3 | passes, small | 5.61 | 9.4 (2.9) | 5.4 / -2.6 | 1.26 / 0.73 | 6/8 | 1.60 | 2.2% | |
| 5 | Short overnight (MOC -> MOO) after a -3 sigma, Jev-negative **earnings** day (as first run: decided at 15:45 for every name) | I19 E1 (post hoc slice) | candidate, weak | 0.97 | 15.4 (3.5) | 11.4 / 3.4 | 1.68 / 1.25 | 7/8 | 1.32 | 4.3% | |
| 5 | **Re-run 2026-12-13, decided before the MOC cut-off** (15:40 for NYSE listings before 2019-04-01: the move and the Jev article window end at 15:40) | I19 E1 (post hoc slice) | candidate, weak (unchanged) | 0.97 | 15.3 (3.4) | 11.3 / 3.3 | 1.67 / 1.25 | 7/8 | 1.33 | 4.2% | |
| 6 | Price-target innovation, top / bottom decile (trailing 12-month cut-offs), MOO->MOC | I20 | passes the 6 bp kill, weak | 2.29 | 10.9 (2.0) | 7.9 / 1.9 | 0.88 / 0.64 | 6/8 | 2.36 | 4.2% | |
| 7 | **Earnings-gap read-through to 10-K text and named-competitor peers, at the auctions** (the I18 "untyped" baseline: a member gaps beyond 4 sigma at 09:25 on earnings or an earnings / guidance article; its top-5 text peers and named competitors without their own release that have made less than half of 0.25 x its gap: follow the source's direction MOO->MOC) | I18 baseline | **candidate (strongest of the batch)** | 26.3 | **13.3 (11.2)** | 10.6 / 5.2 | 4.71 / 3.82 | 8/8 | 0.53 | 18.9% | no overlap with C (peers have no release) |
| - | I18 typed (Jev driver: industry demand / costs follow, share shift opposite) | I18 (pre-registered) | **killed**: share-shift subset not opposite | 1.05 | 14.4 (2.3) | 10.5 / 2.8 | 1.06 / 0.78 | 7/8 | 2.26 | 17.2% | |

"In book" in the detailed tables = the share of trades also taken by the news family's earnings open book (which decides at 09:40, after the open, so it is a reference, not an alternative at the auction). Reference, the existing leg: **auction candidate C** (earnings pre-market gap follow, \|z\| > 4): 4.20/day, 23.8 bp (t 3.8), net 21.2 / 15.9, Sharpe 1.59 / 1.42, 8/8.

**Killed or not supported:**
- **M30 as specified** ("trade confirmed, skip rejected" inside C): confirmed 43.1 bp vs rejected **59.8 bp** on C's side, so confirmed minus rejected is -16.7 bp, below the +8 bp kill. A gap whose later path retraced the headline is still a good trade on the 09:25 gap's side; what kills C's edge is not the path shape but a missing path (row 1).
- **I19 E1** (short every -3 sigma Jev-negative day overnight): 3.2 bp (t 0.4), below the 5 bp kill; the upgrade mirror is -2.3 bp. *2026-12-13:* decided strictly before the MOC cut-off (NYSE's was 15:45 until 2019-03-29, so the 15:45 trigger sat at it), 4.9 bp (t 0.6) and the mirror -2.7 bp: still killed. Runs under family `bundle_cutoff`.
- **I19 E2** (buy the echo gap): 97 trades in 8 years (0.05/day), 18.7 bp (t 0.4): untestable. The upgrade mirror: 62 trades, -42 bp.
- **I19 upgrades** in every form (E3 up -3.0 bp, 2/8 years).
- **I20's broker-skill filter**: skill above the trailing median *lowers* the decile book from 10.9 to 9.4 bp (t 0.7); skill plus gap 11.4 bp (t 0.8).
- **I18 as specified** (typed read-through): the typed book makes 14.4 bp (t 2.3), no better than the untyped 13.3 bp, and the share-shift subset does **not** reverse: traded opposite it makes -0.9 bp (the same-sign version +1.7 bp). Kill criterion met. Jev typed only 362 of 5,463 labelled sources (industry demand 256, costs 48, share shift 58); 58% were "unclear" and 32% "execution", because the articles available before 09:20 are mostly formulaic results headlines.

## Reading

1. **Candidate C's edge lives entirely in names with a real pre-open tape.** C trades the last pre-market print before 09:25. When the 08:55-09:25 window has at least 30 trades (60% of C's trades) it earns 45 bp (t 5.8, 8/8 years, every liquidity group: 20 / 39 / 40 / 74 bp); when it has fewer, it loses 10 bp (t -2.4). The bins are monotone (fewer than 3 trades -7 bp, 3-10 -13, 10-30 -11, 30-100 +23, 100+ +54). Within each liquidity group the active half beats the thin half (top 100: 20 vs -8 bp; 301-600: 40 vs -25; 601+: 74 vs -5). A stale or odd-lot last print makes a bad gap estimate, and thin pre-open trading also means the news has not been absorbed. This came from M30's "no path" class, so it is post hoc, but the effect is large and monotone, the active half beats the thin half in 7 of 8 years (not 2012), and an independent measure agrees: C split by terciles of pre-market dollar turnover (04:00-09:25, from the auction dataset, over the 21-day ADV) gives -14.9 bp (t -2.8), 28.9 (1.6) and 57.6 (5.1).
2. **After an earnings release, the extended-hours path after the headline predicts the session.** Following the move from the headline point to 09:25 (row 2) earns 31 bp at 3 trades a day, and 29 bp (t 3.0) on the trades that neither C nor the open book takes. The same fact explains M30's classes: following the headline when the later path rejected it loses 42 bp (t -3.4), and confirmed headlines earn 45 bp. The market's first 30 minutes after a release are not the last word; the late after-hours and pre-market tape is better informed.
3. **I16 passes as pre-registered** (52 bp, t 3.0, 8/8 years, 54 bp outside the existing legs), with three caveats: it is sparse (0.43 a day, 867 trades, almost all after-close releases), its 27-point neighbourhood ranges 33-62 bp with t 1.6-3.1 (every point at least 7/8 years), and the liquidity groups are uneven (top 100: -10 bp; 101-300: 68; 301-600: 17; 601+: 136). The call window is a proxy: Benzinga's release times are rounded to the hour (16:00 for 83% of after-close releases) and no call times are available (see the requests). The edge sits in the cases where the 09:25 gap still points the headline's way (109 bp, n 288) rather than where the gap already follows the call (15 bp, n 547): the call's direction beats the remaining gap. That split is post hoc.
4. **Analyst echoes are predictable, but trading them is not.** After a -3 sigma Jev-negative material day, a downgrade headline reaches the next open 13.8% of the time, against 0.73% on an average member-day (19x), 3.2% after a Jev-negative day without the move and 4.4% after a -3 sigma move without a Jev-negative article. Upgrades after +3 sigma days: 7.1% (base 0.67%). Including price-target cuts the echo rate is 22%. Ex post, the overnight return when the echo arrives is +94 bp in the trade's favour (t 5.6) and -11 bp when it does not, so E1's average is about zero: the 86% of no-echo nights reverse. The echo probability barely varies with the trigger article's Jev category (14-23%), so it cannot be predicted at 15:45 with what we have. Only earnings-driven trigger days continue overnight (row 5, post hoc).
5. **Reconciling "analyst gaps reverse" (news family) with "analyst news continues" (J-B).** Downgrades continue and upgrades do not. Unprompted downgrades (no big move the day before, no earnings) earn 9.4 bp short MOO->MOC; with the 09:25 gap agreeing (at most -1 sigma) 17.4 bp, and with a gap beyond -2 sigma 28.8 bp (t 3.8). Downgrades that follow a big down day ("prompted") or go against the previous day's move are noise (12.7 bp t 0.8; -4.1 bp t -0.4). Upgrades lose in almost every slice (calm upgrades -3.0 bp, 2/8 years). So J-B's continuation is the short side of unprompted analyst news with a confirming gap, about 85% shorts as J-B found, and the news family's small reversal comes from pooling both sides and prompted actions at a 09:40 entry. 36% of row 4's trades are in a J-B-like set (Jev conf >= 0.8 down, not earnings, gap below -2 sigma: 28.7 bp); the other 64% still earn 11.0 bp (t 3.2).
6. **Price-target innovation is mostly the short side and adds little to the raw target change.** Bottom-decile innovation shorts earn 16.6 bp, top-decile longs 4.7 bp. Raw target-change deciles give a similar spread (-19 bp bottom, +8 top), so adjusting for the return since the broker's last target adds little. Broker skill (shrunk trailing mean of the broker's signed MOO->MOC outcomes) does not persist. Coverage is uneven: Benzinga's single-ticker analyst headlines carry a target far more often in 2012-2013 and 2018-2019 (8,647 events in 2012, 302 in 2017).
7. **The plain peer read-through of a big earnings gap is the strongest result of the batch** (row 7, details in the I18 section): 13.3 bp at t 11.2 and 26 trades a day, 8/8 years, against 1.3 bp for a random-peer placebo. The lead-lag family's J11 found 3.8 bp entering at 09:35; at the opening auction it is three times that. Jev's driver typing does not improve it.

## Candidates in detail


### Earnings path (I16 + M30)

| set | trades/day | gross bp (t) | cost | net | net @3bp | hit | Sharpe g / n | yrs + | top-5% days | capped | in C | in book |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C (reference, `auction.run_candidate`) | 4.20 | 23.8 (3.8) | 2.6 | 21.2 | 15.9 | 0.532 | 1.59 / 1.42 | 8/8 | 1.37 | 1.0% |  |  |
| m30_c_confirmed | 1.21 | 43.1 (3.6) | 3.0 | 40.1 | 34.1 | 0.559 | 1.63 / 1.52 | 7/8 | 1.43 | 0.7% | 100% | 67% |
| m30_c_middle | 1.06 | 25.2 (1.7) | 3.1 | 22.1 | 15.8 | 0.530 | 0.96 / 0.84 | 8/8 | 2.31 | 0.0% | 100% | 66% |
| m30_c_rejected | 0.18 | 59.8 (2.7) | 3.7 | 56.1 | 48.6 | 0.563 | 0.90 / 0.85 | 8/8 | 2.66 | 0.3% | 100% | 57% |
| m30_c_na | 1.62 | 3.8 (-0.1) | 2.9 | 1.0 | -4.8 | 0.511 | 0.17 / 0.04 | 4/8 | 11.96 | 1.9% | 100% | 51% |
| m30_h2_confirmed | 1.08 | 44.6 (3.4) | 3.1 | 41.6 | 35.4 | 0.563 | 1.59 / 1.48 | 8/8 | 1.48 | 0.7% | 92% | 67% |
| m30_h2_rejected | 0.43 | -42.5 (-3.4) | 3.4 | -45.9 | -52.8 | 0.443 | -1.03 / -1.11 | 1/8 |  | 0.6% | 20% | 34% |
| i16_call | 0.43 | 51.9 (3.0) | 3.4 | 48.5 | 41.6 | 0.554 | 1.21 / 1.13 | 8/8 | 1.96 | 0.6% | 26% | 36% |
| i16_call_outside | 0.23 | 53.9 (2.8) | 3.6 | 50.3 | 43.1 | 0.568 | 1.04 / 0.98 | 8/8 | 2.30 | 0.9% | 0% | 0% |
| c_tape30 | 2.49 | 45.1 (5.8) | 2.8 | 42.3 | 36.7 | 0.555 | 2.27 / 2.14 | 8/8 | 1.01 | 0.4% | 100% | 67% |
| c_tape100 | 1.78 | 54.0 (5.5) | 2.9 | 51.1 | 45.3 | 0.565 | 2.31 / 2.19 | 8/8 | 1.00 | 0.3% | 100% | 70% |
| c_thin | 1.59 | -10.2 (-2.4) | 2.8 | -13.1 | -18.7 | 0.497 | -0.49 / -0.62 | 4/8 |  | 1.9% | 100% | 50% |
| m30_later1 | 3.07 | 30.8 (4.2) | 2.7 | 28.1 | 22.6 | 0.538 | 1.85 / 1.69 | 7/8 | 1.23 | 0.8% | 61% | 53% |
| m30_later2 | 1.99 | 35.6 (4.0) | 2.8 | 32.7 | 27.0 | 0.546 | 1.67 / 1.54 | 7/8 | 1.36 | 0.5% | 69% | 58% |

| set | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| C (ref) | 67.8 | 6.5 | 13.4 | 17.1 | 4.6 | 42.1 | 24.8 | 27.2 |
| m30_c_confirmed | 104.2 | 44.3 | 24.4 | 38.6 | -3.9 | 66.0 | 50.0 | 43.8 |
| m30_c_middle | 22.5 | 20.2 | 33.4 | 35.9 | 41.4 | 10.5 | 23.8 | 20.7 |
| m30_c_rejected | 111.8 | 12.5 | 33.2 | 160.1 | 17.7 | 14.0 | 37.8 | 129.6 |
| m30_c_na | 61.6 | -26.8 | -6.2 | -19.7 | -12.9 | 48.3 | 2.3 | 0.8 |
| m30_h2_confirmed | 86.8 | 37.5 | 37.6 | 47.1 | 0.8 | 75.1 | 40.4 | 43.6 |
| m30_h2_rejected | -93.9 | -6.8 | -64.6 | -100.8 | 6.6 | -3.4 | -65.8 | -40.1 |
| i16_call | 111.2 | 34.6 | 72.6 | 35.2 | 53.6 | 20.6 | 72.3 | 54.0 |
| i16_call_outside | 35.7 | 106.8 | 65.8 | 90.4 | 56.7 | 16.0 | 86.4 | 7.7 |
| c_tape30 | 57.0 | 35.1 | 14.6 | 69.5 | 43.7 | 58.2 | 46.9 | 41.6 |
| c_tape100 | 66.5 | 37.7 | 21.1 | 60.5 | 53.6 | 61.4 | 66.0 | 61.7 |
| c_thin | 78.9 | -38.4 | 12.9 | -48.9 | -55.7 | 15.7 | -12.7 | 1.6 |
| m30_later1 | 74.3 | 33.6 | 31.5 | 43.0 | -7.2 | 40.6 | 34.3 | 17.2 |
| m30_later2 | 92.9 | 20.1 | 27.2 | 63.1 | -1.6 | 39.9 | 45.4 | 22.5 |

| set | top 100 | 101-300 | 301-600 | 601+ |
|---|---|---|---|---|
| C (ref) | 19.2 | 29.3 | 15.4 | 29.0 |
| m30_c_confirmed | 21.5 | 48.2 | 42.6 | 53.6 |
| m30_c_middle | 14.9 | 40.1 | 30.7 | 13.4 |
| m30_c_rejected | -1.8 | 66.6 | 9.2 | 140.4 |
| m30_c_na | 39.3 | -1.0 | -17.4 | 17.3 |
| m30_h2_confirmed | 30.9 | 52.4 | 45.0 | 47.1 |
| m30_h2_rejected | 4.7 | -55.3 | -34.0 | -75.9 |
| i16_call | -9.6 | 68.1 | 16.7 | 136.1 |
| i16_call_outside | -4.1 | 68.4 | 33.6 | 130.2 |
| c_tape30 | 20.3 | 39.5 | 40.2 | 73.9 |
| c_tape100 | 23.0 | 47.1 | 55.8 | 95.4 |
| c_thin | -7.8 | 2.7 | -24.7 | -5.1 |
| m30_later1 | 12.6 | 26.8 | 36.5 | 42.8 |
| m30_later2 | 14.1 | 38.6 | 37.8 | 44.5 |

### Analysts (I19, I20)

| set | trades/day | gross bp (t) | cost | net | net @3bp | hit | Sharpe g / n | yrs + | top-5% days | capped | in C | in book |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i20_decile | 2.29 | 10.9 (2.0) | 3.0 | 7.9 | 1.9 | 0.514 | 0.88 / 0.64 | 6/8 | 2.36 | 4.2% |  |  |
| i20_decile_skill | 1.19 | 9.4 (0.7) | 3.2 | 6.2 | -0.1 | 0.510 | 0.56 / 0.37 | 6/8 | 3.94 | 4.4% |  |  |
| i20_decile_gap | 1.30 | 12.1 (1.9) | 3.1 | 9.0 | 2.7 | 0.511 | 0.66 / 0.49 | 7/8 | 3.12 | 2.1% |  |  |
| i20_decile_skill_gap | 0.67 | 11.4 (0.8) | 3.3 | 8.1 | 1.4 | 0.500 | 0.48 / 0.34 | 5/8 | 4.58 | 2.1% |  |  |
| e1_down | 1.62 | 3.2 (0.4) | 4.0 | -0.8 | -8.8 | 0.555 | 0.29 / -0.07 | 5/8 | 6.16 | 4.6% |  |  |
| e1_up | 1.98 | -2.3 (-0.6) | 4.0 | -6.3 | -14.3 | 0.480 | -0.37 / -1.01 | 3/8 |  | 2.7% |  |  |
| e2_down | 0.05 | 18.7 (0.4) | 4.0 | 14.7 | 6.7 | 0.505 | 0.16 / 0.12 | 6/8 | 6.51 | 0.0% |  |  |
| e2_up | 0.03 | -42.0 (-1.2) | 4.0 | -46.0 | -54.0 | 0.403 | -0.45 / -0.49 | 3/8 |  | 0.0% |  |  |
| e3_down | 5.61 | 9.4 (2.9) | 4.0 | 5.4 | -2.6 | 0.491 | 1.26 / 0.73 | 6/8 | 1.60 | 2.2% |  |  |
| e3_up | 5.37 | -3.0 (-0.4) | 4.0 | -7.0 | -15.0 | 0.485 | -0.50 / -1.15 | 2/8 |  | 1.3% |  |  |
| e3_down_gap | 2.30 | 17.4 (4.6) | 4.0 | 13.4 | 5.4 | 0.487 | 1.50 / 1.16 | 7/8 | 1.48 | 1.2% |  |  |
| e1_down_earn | 0.97 | 15.4 (3.5) | 4.0 | 11.4 | 3.4 | 0.587 | 1.68 / 1.25 | 7/8 | 1.32 | 4.3% |  |  |

| set | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| i20_decile | 4.8 | 26.0 | 16.5 | 28.3 | -3.3 | 10.2 | 14.7 | -2.4 |
| i20_decile_skill | 10.9 | 33.1 | 4.2 | 13.7 | -59.4 | -76.6 | 22.3 | 1.9 |
| i20_decile_gap | 10.8 | 27.4 | 33.1 | 37.1 | 8.4 | 32.4 | 7.3 | -22.7 |
| i20_decile_skill_gap | 27.5 | 37.8 | 8.9 | 25.8 | -37.8 | -37.3 | 3.7 | -26.7 |
| e1_down | -13.8 | 0.7 | 19.5 | 9.8 | -21.0 | 25.5 | -7.3 | 14.5 |
| e1_up | -10.7 | -2.7 | -8.0 | -14.9 | -5.1 | 6.8 | 9.6 | 3.5 |
| e2_down | 1.2 | 71.2 | 18.3 | 65.9 | 108.9 | -10.2 | -178.3 | 17.0 |
| e2_up | 61.1 | -63.3 | -73.1 | -102.6 | -213.9 | -187.7 | 29.8 | 122.7 |
| e3_down | 17.6 | -0.7 | 12.2 | 9.0 | 19.0 | 25.4 | 3.8 | -8.0 |
| e3_up | -2.8 | 9.2 | -9.7 | -4.7 | -1.1 | 1.6 | -12.1 | -4.3 |
| e3_down_gap | 29.6 | 3.1 | 26.1 | 34.5 | 34.2 | 39.6 | 1.9 | -17.7 |
| e1_down_earn | 5.7 | -0.2 | 24.2 | 21.0 | 5.0 | 32.6 | 16.0 | 14.8 |

| set | top 100 | 101-300 | 301-600 | 601+ |
|---|---|---|---|---|
| i20_decile | 23.0 | 4.2 | 10.8 | 9.9 |
| i20_decile_skill | 26.1 | 3.0 | 0.9 | 13.9 |
| i20_decile_gap | 24.1 | 0.2 | 13.2 | 14.4 |
| i20_decile_skill_gap | 27.2 | 1.3 | -8.9 | 35.7 |
| e1_down | -3.3 | 7.4 | 5.2 | 1.5 |
| e1_up | -9.7 | -13.6 | 2.7 | 5.7 |
| e2_down | 6.8 | 11.4 | 7.4 | 73.1 |
| e2_up | -12.4 | -71.8 | -68.5 | -24.0 |
| e3_down | 11.3 | 5.0 | 10.5 | 11.5 |
| e3_up | 12.1 | -3.9 | -13.6 | 1.4 |
| e3_down_gap | 14.9 | 6.0 | 23.3 | 24.2 |
| e1_down_earn | 10.2 | 10.0 | 16.9 | 19.9 |

### Typed read-through (I18)

| set | trades/day | gross bp (t) | cost | net | net @3bp | hit | Sharpe g / n | yrs + | top-5% days | capped | in C | in book |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| i18_untyped | 26.27 | 13.3 (11.2) | 2.7 | 10.6 | 5.2 | 0.533 | 4.71 / 3.82 | 8/8 | 0.53 | 18.9% |  |  |
| i18_typed | 1.05 | 14.4 (2.3) | 3.9 | 10.5 | 2.8 | 0.529 | 1.06 / 0.78 | 7/8 | 2.26 | 17.2% |  |  |
| i18_typed_industry_demand | 0.70 | 19.8 (2.5) | 3.9 | 15.9 | 8.1 | 0.541 | 1.14 / 0.92 | 8/8 | 2.07 | 18.4% |  |  |
| i18_typed_costs | 0.13 | 10.4 (0.8) | 4.0 | 6.4 | -1.6 | 0.538 | 0.31 / 0.19 | 3/8 | 3.47 | 16.8% |  |  |
| i18_typed_share_shift | 0.21 | -0.9 (-0.4) | 4.0 | -4.9 | -12.9 | 0.484 | -0.03 / -0.18 | 4/8 |  | 13.7% |  |  |
| i18_typed_soft | 2.15 | 13.2 (3.4) | 3.7 | 9.5 | 2.2 | 0.528 | 1.41 / 1.02 | 7/8 | 1.68 | 16.6% |  |  |

| set | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 |
|---|---|---|---|---|---|---|---|---|
| i18_untyped | 16.1 | 11.0 | 15.7 | 15.9 | 15.4 | 15.3 | 11.1 | 6.8 |
| i18_typed | 8.6 | 4.5 | 16.2 | 15.8 | 26.4 | -2.5 | 36.0 | 3.9 |
| i18_typed_industry_demand | 12.4 | 7.6 | 19.1 | 25.0 | 33.8 | 12.1 | 39.0 | 4.3 |
| i18_typed_costs | 23.1 | -136.2 | 34.0 | -1.1 | -31.3 | 12.3 | -2.6 | -15.5 |
| i18_typed_share_shift | -11.5 | 2.5 | -27.8 | -11.4 | 9.8 | -30.3 | 44.8 | 20.4 |
| i18_typed_soft | 15.0 | 5.8 | 14.1 | 11.8 | 20.3 | -6.6 | 45.8 | 7.6 |

| set | top 100 | 101-300 | 301-600 | 601+ |
|---|---|---|---|---|
| i18_untyped | 3.0 | 9.3 | 14.4 | 21.3 |
| i18_typed | 10.7 | 6.1 | 15.4 | 22.8 |
| i18_typed_industry_demand | 6.2 | 11.3 | 22.5 | 33.6 |
| i18_typed_costs | 12.4 | -6.7 | 31.8 | 2.0 |
| i18_typed_share_shift | 20.1 | -3.6 | -21.3 | -7.4 |
| i18_typed_soft | 8.7 | 9.3 | 14.9 | 18.4 |

Definitions (all decisions by 09:25 for MOO, 15:45 for MOC):

- **Earnings path** (`path_table`, `earnings_sets`). Events: Benzinga releases with a time (`news.earnings_releases` cache), timing before the open or after the close, member names, reaction sessions 2012-2019 (28,452 events). Release anchor `t_r` (`release_anchor`): Benzinga's time, refined by the same-day 8-K item 2.02 acceptance (the 8-K usually lags the wire by about 15 minutes; if it came at most 30 minutes after Benzinga's time or before it, the release is min of the two; if 30-180 minutes after, 8-K minus 15 minutes), never before 16:00 for after-close releases. VWAP points on 1-minute extended-hours bars (REST bars with Massive's VWAP, flat files for the rest; `bars.minute_price`): headline [t_r + 5, t_r + 30), end of call [t_r + 90, t_r + 120), pre-open [08:55, 09:25) of d; at least 3 trades per window. Windows ending after 08:55 are dropped (most before-open releases have no call window). Moves are log returns minus SPY's over the same windows, over the 63-session overnight sigma; the base is the previous close in d's share basis (`open / (1 + r_on)`, as in `pm_gap`). `later` = everything after the headline point (c + r).
- **Coverage** (2015 check). About a third of member events have no pre-market trade at all; for after-close releases with \|z\| > 4 the headline / call / pre-open points exist 84% / 71% / 86% of the time. Before-open releases rarely have a call window (7%).
- **C-tape** (`tape_active`): C's trades with at least 30 (100) trades in the 08:55-09:25 bars.
- **I16** (`call_disagree(frac=0.5, min_c=1, min_vol=0.002)`): sign(c) != sign(h), \|c\| >= 0.5 \|h\|, \|c\| >= 1, dollar volume from the headline point to the end of the call window >= 0.2% of the 21-day ADV. Side = sign(c). Grid (26 neighbours, logged): frac {0.25, 0.5, 1}, min_c {0.5, 1, 2}, min_vol {0, 0.2%, 0.5%}: 32.5-61.6 bp, t 1.6-3.1, every point 7/8 or 8/8 years.
- **M30 classes** (`path_class`): confirmed = later x sign(h) >= 0.25 \|h\|; rejected = later x sign(h) <= -0.5 \|h\|; middle otherwise; "na" = no headline or no pre-open point.
- **Analyst headlines** (`parse_rating`, `analyst_articles`): single-ticker articles in Benzinga's analyst channels, 2010-2019 (283,925), parsed locally into broker (normalised `broker_key`), action (upgrade / downgrade / maintain / initiate) and old / new target. The broker is found for 68-94% a year; target direction agrees with old -> new on 99.6% of headlines that carry both. The parser keeps no text.
- **Article timing** (`open_session`): an article counts for session d's open when published from 15:45 of d-1 to 09:20 of d (articles inside d-1's 09:20-15:45 window are not "overnight"). For the 15:45 MOC decision (`day_session`): published from 15:45 of d-1 to before 15:45 of d.
- **I19** (`echo_panels`, `echo_signals`): trigger at 15:45 of d0 = a Jev article (anonymised v1 scores) since 15:45 of d0-1 with P(down) >= 0.5 and materiality >= 2, and the return from d0-1's close to 15:45 of d0 (minus SPY, over the close-to-close sigma) <= -3. E1: short MOC d0 -> MOO d0+1. E2: a downgrade usable at d0+1's open and the 09:25 gap <= -1 sigma: buy MOO -> MOC. E3: a downgrade at d's open, \|close-to-close z of d-1\| < 2, no earnings at d-1's or d's open, d-1 not a trigger: short MOO -> MOC. Mirrors for upgrades. The "E2-E3 spread" (E2 gross + E3 gross, the difference in post-downgrade continuation between unprompted and prompted downgrades) is 28 bp, but E2 has 97 trades, so it cannot carry a verdict.
- **I20** (`pt_events`, `pt_sets`): old target = the headline's "from" target, else the same broker's previous target on the stock (at most 400 days old). Innovation = log(new / old) minus the stock's log return from the last close before the previous target to d-1's close. Deciles from the previous 12 calendar months' events (own month excluded). Skill = the broker's sum of signed outcomes over its calls in earlier sessions / (n + 30). One trade per session and name (the largest \|innovation\|).

## Risks

- **Post hoc selection.** Rows 1, 2, 4 and 5 were found while reading the pre-registered tests' slices. They are not pre-registered and need the 2020-21 pseudo-holdout before anyone believes them. Row 1 is the cleanest (one threshold, monotone bins, 8/8 years, every liquidity group); row 2 generalises M30 and is consistent with M30's own classes.
- **Overlap with C.** Rows 1 and 2 are mostly inside C (row 1 is a subset; 61% of row 2's trades are in C). Row 1 is best read as "replace C with C-tape", not as a new book. Row 3 overlaps C on 26% and C-tape on 22% of trades.
- **Release times.** Benzinga's times are rounded to the hour; 8-K acceptance refines about a third. A release earlier than the anchor puts some of its first reaction into the "headline" point, which is harmless (the headline move is measured from the close); a later one can put the release inside the call window (I16 then sees a headline-like move). No window ever ends after 09:25 (`test_path_windows_never_pass_0925`).
- **Thin extended-hours tape.** The windows need only 3 trades; prints are odd lots on thin names. Row 1 exists precisely because thin prints mislead. I16's best liquidity group is 601+ (136 bp on 200 trades), which is where prints are least reliable; its top-100 group is negative.
- **Costs.** The auction cost (1 bp a side) is an assumption; long-only or short-only books (C, rows 4-6) pay the SPY hedge at the auctions (cost 3-4 bp in the table). At 3 bp a side every row except 4' and 6 stays clearly positive. Shorts at MOO need a locate (rows 4 and 5 are short-only; C is half shorts).
- **2019 decay.** Rows 4 and 6 are negative in 2019, like J-B; the earnings rows are not. Row 7 halves in 2019 (6.8 bp).
- **Row 7 capacity.** 19% of its trades exceed 10% of the smaller auction at $25k (small peers, thin opening auctions); the trades within the cap earn 12.2 bp. It is unbalanced on many days and pays the SPY hedge.
- **Data.** Benzinga's surprise fields are not used. The Jev triggers use the anonymised v1 scores (category, direction, materiality). Analyst-channel coverage varies a lot by year.

## Levers

- **Row 1 for C now:** C's net Sharpe goes from 1.42 to 2.14 at the same cost by skipping thin-tape names; with 100 trades the per-trade edge doubles.
- **Pre-open quotes:** a 09:25 NBBO mid instead of the last print (the auction family suggested it) would test whether row 1 is about stale prints (fixable) or about attention (not fixable).
- **Call times:** EX-99.1 exhibits of after-close 8-Ks state the call time; downloading them (about 25k filings, network) would let I16 use the real call window.
- **Earnings-trigger overnight short (row 5)** and **E3-gap (row 4)** are cheap to run at the auctions but need locates; row 4 costs 4 bp at 1 bp a side because it is short-only: pairing it with the long side of another book removes the SPY hedge leg.
- **Row 7:** text peers alone and bigger source gaps are better per trade (z 6, txt10: 19.2 bp, 12 a day); a next-close exit (requested evaluator change) and the 600+ names (21 bp) are the obvious extensions; capacity in the opening auction is the limit.
- **I20:** restrict to the short side (16.6 bp) and to brokers with targets in the headline; more years of target-bearing headlines would help (Benzinga's 2014-2017 ratings headlines often omit the target).

## Requested shared changes

- **`_auction_data`:** add a pre-open trade count and VWAP (08:55-09:25) per security-session next to `pm_last`/`pm_vol`, so the C-tape filter is a standard field. `earn` there and `news.earnings_releases` define earnings sessions slightly differently (`known_best` vs Benzinga time placement); one shared definition would remove that wrinkle.
- **`jev.run`:** accept a `questions` argument (and record the question set in the cache path). I wrote a small runner (`label_drivers`) that reuses `jev.units`, `jev._texts` (the masking pipeline), `jev.decide` and `jev._flatten` because `run` hard-codes `QUESTIONS`.
- **`auction.evaluate`:** a multi-day exit (MOO d -> MOC d+1) for event books that want to hold to the next close (I18's spec).
- **`news.earnings_releases`:** document that Benzinga times are mostly on the hour (16:00 for 83% of after-close and 08:00 for 62% of before-open releases, 2012-2019) and offer the 8-K refinement (`release_anchor`).
- **Numpy duplicate assignment:** `arr[r, c] = s` with duplicate (r, c) does not reliably keep the last value; my first `to_signal` relied on it and a test caught it. `news._signal` deduplicates first and is fine; other signal builders that write event rows into arrays should do the same.

## I18 typed read-through to peers

**What was run.** Sources: member names whose 09:25 pre-market gap is beyond 4 sigma with an earnings release at the open or a Jev earnings / guidance article in the open window: 9,915 source events in 2012-2019. The article sent to Jev is the longest Jev-scored text in the window from the earnings, guidance, analyst, price-commentary, product or other categories, if at least 300 characters (5,463 sources; the rest stay unlabelled). Question (`DRIVER_Q`, new cache `source="r2_driver"`): the main driver of the news for Company A: industry demand, costs, own execution, share shift, one-off, or unclear. Text is anonymised by `jev._texts` (Company A / B masks). Peers: the lead-lag family's cached point-in-time graphs, top-5 10-K business-text peers (`txt10`) plus all 10-K named competitors (`comp`), members without their own earnings release that session and not sources themselves. Implied peer move = s x 0.25 x the source's demeaned pre-market gap; trade when the peer's own 09:25 gap is less than half of it (a peer with no pre-market trade counts as not moved). One trade per peer and session (the largest source gap wins). MOO -> MOC only: the evaluator has no next-close exit (requested).

**Labels.** unclear 3,166, execution 1,741, industry demand 256, one-off 194, share shift 58, costs 48. Soft typing from the probabilities (post hoc: industry demand + costs >= 0.15) gives 583 industry and 133 share-shift sources; the soft share-shift subset still shows no reversal (+0.8 bp on the opposite side).

**The untyped baseline is the result.** Following the source's direction in every peer makes 13.3 bp gross (t 11.2), 26 trades a day, 8/8 years (16, 11, 16, 16, 15, 15, 11, 7 bp), net 10.6 bp at 1 bp a side and 5.2 at 3 bp, Sharpe 4.7 gross / 3.8 net. The idea's prior for "untyped" was 3.8 bp (the lead-lag family's J11 entered at 09:35); at the opening auction it is three times that, so most of the peer catch-up happens in the opening print and the first five minutes.

| check | gross bp (t) | trades/day |
|---|---|---|
| base (z 4, txt10 + comp, follow < 0.5) | 13.3 (11.2) | 26.3 |
| **placebo: same sources, random members as "peers"** | 1.3 (1.4) | 34.1 |
| shorts / longs | 16.6 (9.1) / 9.7 (4.7) | 13.5 / 12.7 |
| text peers / named competitors | 16.0 (11.3) / 7.2 (5.1) | 18.4 / 7.9 |
| peer had no pre-market trade / had one | 14.3 (10.0) / 11.7 (6.7) | 16.3 / 9.9 |
| within the auction cap / capped (19% of trades) | 12.2 / 17.8 | |
| by liquidity: top 100 / 101-300 / 301-600 / 601+ | 3.0 / 9.3 / 14.4 / 21.3 | |
| same-sign, by Jev driver: industry demand / execution / unclear / one-off / share shift / unlabelled | 20.1 / 11.8 / 11.2 / 7.2 / 1.7 / 15.6 | |

Neighbourhood (11 more logged runs: source z {3, 4, 6} x follow filter {0.5, none} x graphs {txt10 + comp, txt10}): 10.7-19.2 bp, t 7.9-11.2, 12-36 trades a day, all 8/8 years. Text peers alone are better than with competitors added (z 4: 15.9 bp, t 11.2; z 6: 19.2 bp, 12 a day).

**Reading.** Jev's driver labels carry a little information in the expected direction for industry demand (20 bp vs 13), and share-shift sources are the only ones whose peers do *not* follow (+1.7 bp same-sign): that is half of the I18 hypothesis (share shift breaks the read-through) without the other half (no reversal). With 58 share-shift sources the test is weak. The tradable thing is the plain read-through at the auction. It decays (2019: 6.8 bp), is strongest in small peers (21 bp in 601+, 3 bp in the top 100) and 19% of trades are above 10% of the smaller auction at $25k, so capacity, not cost, is the limit, as for the auction family's other books.

**Risks specific to it.** The text graph is built monthly from 10-Ks known at month end (point in time, `rx._sim_build`); competitor edges from 10-K text snapshots. Source gaps are known at 09:25; peers' own releases are excluded via `known_best`. The book is directionally unbalanced on many days (mean |net side| / trades = 0.53) and is SPY-hedged at the auctions; the random-peer placebo (1.3 bp) shows the result is not a market or size tilt on earnings mornings. Overlap with the lead-lag family's J11 (09:35 entry, same idea) is by construction; this is its auction version.

