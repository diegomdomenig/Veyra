# Round 2, batch 2: making the working edges cheaper and sharper (`r2_sharpen`)

In-sample 2012-2019 only; nothing from 2020 on was loaded or evaluated. All figures are per trade at $25k, gross unless marked, with t-stats clustered by day.

**Costs:**
- Auction trades (MOO / MOC) pay 1 bp a side plus the SPY hedge; a 3 bp a side stress is shown.
- Continuous-trading entries use `CostModel(spread_model="quote")`.
- "Capped" means the trade exceeds 10% of the auction's or the bucket's dollar volume.

**Where things are:**
- Code: `src/veyra/research/intraday/alphas/r2_sharpen.py`.
- Tests: `tests/test_r2_sharpen.py` (27 tests, timing of every new signal).
- Data products: `data/research/intraday/r2_sharpen/`, which holds the pre-market arrays, retail share, short ratio, Wikipedia jumps, and the I3 / I4 / I5 trade logs and tables.
- Scratch drivers: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\r2_sharpen\`.
- Run log: **83 runs logged** in `runs.parquet` under family `r2_sharpen`.

**Counting every comparison:** the 83 logged runs, plus about 32 I17 / I27 split tests, 36 M31 gate tests (3 gates x 6 books x 2 halves), 48 I5 / M5 half-sample bin cells and 4 venue checks. That is **about 200 comparisons**, so read single-cell t-stats of 2-2.5 as weak.

No Jev / OpenRouter calls were made ($0), and no shared module was edited.

## 1. Candidates (results first)

| candidate | trades/day | gross bp (t) | cost | net | hit | Sharpe g / n | yrs + | capped | top-5% days | by year 2012 ... 2019 (gross bp) |
|---|---|---|---|---|---|---|---|---|---|---|
| **I1 z3**: Jev-confirmed pre-market gap, MOO -> MOC | 1.04 | **47.3 (2.99)** | 3.3 | **43.9** (3 bp/side: 37.3) | .55 | 1.46 / 1.36 | 8/8 | <0.5% | 1.54 | 62 18 13 74 45 91 82 7 |
| I1 z2 (pre-registered primary), MOO -> MOC | 1.54 | 30.0 (2.36) | 3.2 | 26.8 (3 bp: 20.4) | .52 | 1.21 / 1.09 | 7/8 | 0.5% | 1.78 | 40 11 20 44 41 68 37 -15 |
| I1 z2, MOO -> next MOO | 1.54 | 34.2 (2.77) | 3.2 | 31.0 | .53 | 1.34 / 1.22 | 8/8 | 3% | 1.63 | |
| **I3 confirmed**: J-C article after a 30-min pre-move in its direction (m > 2), +1 min 3-min VWAP -> MOC | 0.73 | **32.2 (3.50)** | 7.0 | **25.2** | .54 | 1.25 / 0.98 | 7/8 | 4% | 1.67 | 72 29 45 14 -23 56 30 2 |
| I3 all J-C, held to MOC (instead of 60 min) | 4.52 | 13.4 (5.48) | 6.9 | 6.5 | .53 | 1.98 / 0.96 | 8/8 | 10% | 1.04 | 19 14 8 17 2 30 15 3 |
| **I4 C1'**: overextension fade, Jev no-news (a2) + no 8-K, quote costs | 8.12 | 18.3 (7.98) | 6.8 | 11.5 | .57 | 1.91 / 1.20 | 8/8 | 4% | 0.89 | 29 30 33 16 22 11 6 2 |
| (reference: liq C1, same run) | 7.54 | 17.4 (6.87) | 6.9 | 10.6 | .57 | 1.81 / 1.10 | 8/8 | 5% | 0.95 | 26 26 31 15 22 12 4 6 |
| **I4 C2'**: C1' on names with sigma >= 1.8% | 2.71 | 35.7 (7.43) | 9.0 | 26.7 | .59 | 1.51 / 1.14 | 8/8 | 3% | 0.99 | 41 49 75 23 52 30 13 4 |
| (reference: liq C2, same run) | 2.45 | 34.1 (6.26) | 9.1 | 25.0 | .58 | 1.40 / 1.04 | 8/8 | 3% | 1.06 | 36 38 68 21 52 35 7 15 |
| M31: C2' gated on trailing 5-day book P&L above its 2012-15 median | 1.10 | 55.5 (4.65) | 9.1 | 46.5 | .62 | 1.09 / 0.93 | 8/8 | 3% | 1.18 | 44 43 82 39 111 24 19 4 |
| M31: C1' gated the same way | 3.23 | 26.8 (5.38) | 6.9 | 19.9 | .58 | 1.30 / 0.98 | 8/8 | 4% | 1.18 | 28 41 33 15 73 20 7 1 |
| **M6**: retail-attention MOO fade (pm gap > 1.5 sigma, attention top decile), short MOO -> MOC | 3.05 | 19.5 (2.28) | 4.0 | 15.5 (3 bp: 7.5) | .54 | 1.42 / 1.13 | 7/8 | 7% | 1.40 | 26 33 25 12 19 20 27 -12 |
| (M6 control B: gap > 1.5 sigma, tug-of-war top decile only) | 2.65 | 19.2 (3.04) | 4.0 | 15.2 | .54 | 1.24 / 0.98 | 6/8 | 10% | 1.69 | -5 6 15 28 44 31 37 -4 |
| I5 class: news-gap follow, `jump_sh` in the 2012-15 middle tercile, 09:35 -> MOC | 1.95 | 14.0 (2.16) | 9.6 | 4.4 | .51 | 0.85 / 0.27 | 7/8 | 0.3% | 2.44 | 21 4 8 17 26 36 -7 7 |
| C3' overextension gap fade, Jev no-news (a2) + no 8-K (no gain over liq C3) | 7.75 | 18.9 (2.64) | 9.2 | 9.7 | .55 | 1.00 / 0.54 | 7/8 | 8% | 1.45 | 25 31 46 22 1 15 16 -7 |

**Update 2026-12-13: MOC cut-off check** (rows above unchanged). An MOC exit needs the order in before the listing exchange's cut-off (NYSE 15:45 until 2019-03-29, then 15:50; Nasdaq 15:50 / 15:55; Arca 15:59). I3 is re-run through the shared `minute_events.MSpec(exit="close")`, which reproduces `minute_close_trades` trade for trade (9,095 trades, gross identical, cost within 1e-12 bp), with and without `close_exit="auto"` (a trade entered after its cut-off exits at the 15:55-16:00 VWAP instead):

| candidate | close exit | trades/day | late share | gross bp (t) | cost | net | Sharpe g / n | yrs + |
|---|---|---|---|---|---|---|---|---|
| I3 confirmed | MOC always (old) | 0.73 | | 32.2 (3.50) | 7.0 | 25.2 | 1.25 / 0.98 | 7/8 |
| I3 confirmed | auto | 0.73 | 0% | 32.2 (3.50) | 7.0 | 25.2 | 1.25 / 0.98 | 7/8 |
| I3 all J-C, to MOC | MOC always (old) | 4.52 | | 13.4 (5.48) | 6.9 | 6.5 | 1.98 / 0.96 | 8/8 |
| I3 all J-C, to MOC | auto | 4.52 | 0% | 13.4 (5.48) | 6.9 | 6.5 | 1.98 / 0.96 | 8/8 |

No I3 trade is affected: J-C entries end by 15:00 at the latest. The C1' / C2' rows inherit the liq books' exposure (about 0.5% of trades late; see `reports/intraday/liq.md`, same date).

### Verdicts against the pre-registered kill criteria

| idea | verdict | why |
|---|---|---|
| **I1** Jev-confirmed gap at the auctions | **passes** | z2 makes 30.0 bp, against a kill line of 12. It is positive in 7/8 years (line: 6) and 0.5% of trades are capped (line: 30%). z3 is better: 47.3 bp, 8/8 years. **Caveat (section 2): most of the edge is on names with an earnings release that morning.** |
| I17 busy vs quiet mornings | **killed** | No tercile spread passes. I1: quiet 31.2 / mid -4.4 / busy 47.6, not monotone, busy - quiet t 0.75. J-A has the opposite sign (-3.3). The auction earnings gap C splits +5.9 (t 0.24), the earnings open book -10 (t -0.54). The one significant cell (J-A on 08:30 macro days, -10.2, t -2.5) is not a tercile test and runs against the hypothesis. |
| I27 pre-positioning (run-up, short volume, retail flow) | **killed** | No split exceeds 6 bp at t > 2 with the 4-test allowance (t > 2.5). The biggest are J-A after a run-up in the news direction, +10.9 at t -2.31 (the wrong sign), and I1 negative news after retail buying, +31.9 at t 1.37. |
| **I3** fresh vs confirmed | **passes (the confirmed cell)** | Confirmed: 32.2 bp (t 3.50), against a line of 14 bp at t > 2.5. At 60 min it is 22.3 (t 3.66, 8/8). Fresh 12.0 (t 3.81), other 9.6, contradicted 5.2 (t 0.95). **The ordering is the reverse of the "fresh is best" prior.** |
| **I4** (a) Jev no-news, (b) 8-K filter | **widening kept** | C1 goes from 18.89 to 19.73 bp (table, bar costs) with 7.5% more trades. With quote costs end to end: 18.32 vs 17.43, net 11.48 vs 10.56, Sharpe net 1.20 vs 1.10. C2 goes from 34.07 to 35.69. For C3 it adds nothing (18.86 vs 18.98). |
| I4 (c) news stop | **killed** | It subtracts: C1 18.89 -> 18.32, C1' 19.73 -> 19.01. Stopped trades lose -56 bp to the close against -69 at the stop. The stop adds < 1 bp, but the widened book's gross stays above C1's, so the conjunction does not kill I4 itself. |
| M31 capital-state gating | **not confirmed** | **book5 gate:** the kept half beats the rest in 2016-19 by +19 (C1) and +43-47 bp (C2), well above the expected +5. But the **day-clustered** t of the difference is only about 1.2 in the confirm half and 0.4-1.3 in the fit half. Most of it is 2016, where the kept half makes 73-113 bp. **spy5 gate:** reverses sign in both halves. **Trigger-count gate:** the fit half is flat; the confirm half is +40 (C1) and +92 (C2), at t 1.3. **Not established; watch-list.** (An earlier per-trade Welch t of about 4 overstated it.) |
| I5 gap anatomy | **not killed, but its predictions failed** | **Predictions:** C3's "traded" gaps (low jump share) underperform in 2012-15 (-22 bp vs the rest, t -4.3) but are the best tercile in 2016-19 (+9). The late-share middle tercile underperforms in both halves (-12, -15; Welch t -2.3 / -3.2). **Surviving class:** news-gap follow with a middle-tercile jump share beats the rest by +19 / +21 bp in both halves (day-clustered t 2.0 / 2.1). End to end it makes 14.0 bp (parent 0.6), net 4.4. Its edge is all on the short side: 35.4 bp on shorts vs -6.1 on longs. |
| M5 opening participation | **killed** | **C3 by opening-auction participation:** 2012-15 high participation fades most (+28.8, t 4.9; the opposite of the prediction); 2016-19 is flat (t <= 1.1). **News follow:** high participation 11.1 / 2.1, not significant. |
| **M6** retail-attention MOO fade | **passes against its control, adds little** | 19.5 bp (t 2.28) vs 11.3 (t 2.68) for the plain tug-of-war short-intraday leg at the same daily count (control A). But control B, the same pre-market pop with only the tug-of-war decile, makes 19.2 (t 3.04). M6 trades that are also in B make 46.2 bp; the rest make 7.6. **The attention parts add little beyond tug-of-war x pre-market pop.** |

## 2. Reading

**I1 is J-B moved into the auctions, and it is mostly an earnings-morning trade.**
- 91% of I1 z2's name-days are J-B name-days (same side). 49% are in the auction earnings gap C book and 38% in the earnings open book.
- On the same name-days, MOO -> MOC makes 30.4 bp against 22.3 for the 09:35 -> 15:35 bucket version. The bar costs are 3.2 vs 13.2 bp.
- The 09:30-09:35 leg is about -1.7 bp, so the auction captures the first five minutes for free, and the closing auction adds the last 25 minutes.
- **The surprise:**
  - On names with an earnings release that morning, I1 z2 makes 40.6 bp. Without one it makes 18.0 (t 1.31, 5/8 years, 2019 -61). z3 ex-earnings: 26.6 (t 0.97).
  - J-B splits the same way: 35.5 vs 16.6.
  - So the Jev-confirmed overnight trade is largely "earnings gap, confirmed by a non-earnings article the model is sure about": analyst notes, guidance and deal news on earnings mornings.
  - Its overlap with the earnings gap books is high. Treat I1 as an execution upgrade of J-B / auction earnings gap C, not new alpha.
- **Other cuts:**
  - Shorts 40.2 vs longs 12.5.
  - Liquidity groups (1-100 / 101-300 / 301-600 / 601+): 31.6 / 27.2 / 28.8 / 32.4, so not a small-cap effect.
  - Sigma from overnight returns instead of close-to-close lets in about twice the trades at half the edge (15.7).
  - With no gap filter (J-A at the auctions): 7.7 bp, 12.8 trades/day, net 5.1 at 1 bp and 0 at 3 bp.

**I3: the price move before the article is the confirmation, not the staleness.**
- Articles that arrive after the stock has already moved > 2 ToD-sigma in their direction over 30 minutes carry on to the close (32 bp).
- "Fresh" articles (no pre-move) make 12 bp, and "contradicted" ones 5 bp.
- Holding all of J-C to the close rather than 60 minutes takes it from 9.1 gross / -0.6 net to 13.4 / +6.5.
- **Liquidity:** the confirmed cell holds in the top 100 (40.5 bp, net 35.7) but is noisy by group: 40.5 / 21.6 / 39.2 / 27.5.
- **Overlap:** small (J-B 10%, earnings books 9-10%, daily P&L correlation with J-B .25). This is **the most independent of the new candidates**.
- **Weak years:** 2016 (-22.8) and 2019 (+2.1); about 185 trades a year.

**I4: Jev's no-news definition is slightly better than "no article at all", and an 8-K filter helps a little.**
- The gain comes from letting back in trades whose only articles are non-informative: price commentary, or unscored multi-ticker lists. Definition (a) alone lets back in 265 trades that make about 57 bp; (a2) also admits unscored lists of 3+ tickers (1,781 more trades than liq C1 before the 8-K filter).
- Overlap with the liq book is 90%, so C1' replaces liq C1 rather than adding to it.
- **Liquidity (C1'):** 13.6 / 16.4 / 17.8 / 20.4 gross against costs of 4.2 / 5.2 / 6.3 / 8.4, so net is flat across groups at 9.4-12.0. **C2'**: 36 bp in every group.
- **Decay is the main risk.** C1' falls from about 30 bp (2012-14) to 6 (2018) and 2 (2019). C2' falls from 41-75 bp to 13 and 4.
- **The news stop is wrong-signed.** A material article after a fade usually marks the low (or high). The stopped trades recover 13 bp by the close.

**M31: the trailing-P&L gate looks right in spirit, but the evidence is one year.**
- Kept-half gross by year for C1' book5 is 28 41 33 15 **73** 20 7 1, against the ungated 29 30 33 16 22 11 6 2.
- Outside 2016 the gate adds 0-12 bp, and nothing in 2018-19.

**M6 and control B say the same thing.** A large pre-market pop in a stock whose overnight return has been persistently high fades MOO -> MOC. The retail-share, retail-imbalance and Wikipedia parts reshuffle which names are picked but do not raise the edge. The plain tug-of-war leg (control A) has 29% capped trades; M6 has 7%.

**I5 / M5:** the anatomy of the gap does not sort C3's fade in a stable way. C3 itself fell from 32.4 bp (2012-15) to 8.9 (2016-19) in the table. The one stable class (news-gap follow, mid jump share) earns only on its shorts and in names ranked 301+.

## 3. Overlap with existing candidates

Overlap is the share of the candidate's name-days also traded by the existing book, same side; daily P&L correlation is shown where it matters.

| candidate | J-B | earnings open book | auction earnings gap C | news C | liq C1 / C2 / C3 | tug of war (id leg) |
|---|---|---|---|---|---|---|
| I1 z2 | **91%** (daily corr .82) | 36% | 49% (corr .48) | 4% | 0 / 0 / 0 | 2% |
| I1 z3 | **98%** (corr .80) | 47% | 59% | 4% | 0 / 0 / 0 | 2% |
| I3 confirmed | 10% (corr .25) | 9% | 10% | 1% | 0.5% / 0.3% / 0.3% | 2.5% |
| I4 C1' | 0 | 0 | 0 | 0 | **90%** (corr .97) / 29% / 10% | 1% |
| I4 C2' | 0 | 0 | 0 | 0 | 87% / **87%** (corr .98) / 8% | 2% |
| M6 | 0 | 0 | 0 | 0 | 2% / 1% / 6% (corr .18) | 4% (corr .10); 31% of name-days shared with control B |
| I5 class | 21.5% (corr .26) | 0.2% | 0.4% | 6.5% | 0 / 0 / 0 (C3 daily corr -.29) | 2% |
| C3' | 0 | 0 | 0 | 0.4% | 10% / 3% / **90%** | 1% |

## 4. Look-ahead (decision times)

**Opening decisions (I1, I17, I27, M6, I5 / M5 auction features):**
- They use only articles published by 09:20 New York time and pre-market prints in 1-minute bars starting before 09:25.
- Inputs:
  - after-hours prints at or after 12:00 of the previous session;
  - 04:00-08:00 and 08:00-09:25 prints;
  - SPY's pre-market print at the same cutoff;
  - the trailing sigma to d-1;
  - retail share, short ratio and Wikipedia views to d-1;
  - earnings and macro calendars known in advance.
- `assign_open_session` rolls anything from the cutoff to the close into the next session (unit-tested with early closes).
- **One exception is a feature, not a trade:** `oa_part` (opening-auction volume) is used only for I5 / M5 bins on C3 / news trades that enter at 09:35, after the auction is printed.

**I3:**
- The entry is a 3-minute VWAP starting 1 minute after publication.
- The pre-window ends the minute *before* publication (tested).
- The ToD sigma uses the previous 60 sessions.

**I4:**
- News and 8-K blocks count items published from the previous close to the end of bucket k-1 (one bucket of latency, as in liq).
- 8-Ks use the EDGAR acceptance time.
- The news stop reacts to articles in buckets >= k and exits at the next bucket's VWAP.

**M31:** gates use the book's P&L through d-1 (`shift(1)`, tested), SPY to d-1 and the trigger count through the decision bucket.

Medians and tercile edges are fit on 2012-15 only.

## 5. Risks

1. **Earnings-day concentration (I1, and J-B).** Ex-earnings I1 is 18 bp at t 1.3 and lost 61 bp in 2019. If the earnings books are already traded, I1's marginal value is the venue, not the signal.
2. **A weak 2019 almost everywhere:** I1 z2 -15, M6 -12, C3' -7, I3 confirmed +2, C1' +2, C2' +4. The fades (C1 / C2 / C3) have been decaying since 2014. The 2020-21 pseudo-holdout is the real test.
3. **Small t-stats on the auction trades.** I1 is at t 2.4-3.0 with 1-1.5 trades a day; the top 5% of days carry 1.5-1.8x total P&L. M6 is at t 2.3.
4. **Selection.** About 200 comparisons, and z3 > z2 > z1 was looked at after the fact (z3 was a pre-registered variant). The I5 class was found by scanning 24 bins.
5. **The bucket-VWAP bug** (`reports/intraday/eod.md`) does not affect the end-to-end numbers. They use v2 bars, which are already clean; a rerun under `eod.robust_vwap()` is identical (section 7). I1 and M6 use auction prints only, and I3 uses 1-minute bars plus auction prices.
6. **Welch per-trade t** was used for the I17 / I27 / I5 split screens. It is inflated against day clustering for clustered gap events, which only makes the kills safer. The two claims that survive (I5 class, M31) were re-tested day-clustered: I5 holds at about 2.0-2.1; M31 falls to about 1.2.

## 6. Levers (cost gaps)

- **I1:** cost is already 3.2 bp at the auctions. Next-open exit adds +4 bp, z3 +17 bp. Stress at 3 bp a side still nets 20-37 bp. Lever: size up on earnings mornings, or merge with auction earnings gap C as one book with Jev confirmation as a size multiplier.
- **I3 confirmed:** cost 7.0 bp (spread 4.8 in the top 100, 9.8 in 601+). Levers:
  - limit the universe to the top 300: 693 trades at 30.4 bp gross, 5.3 cost, about 25 net, the same net on half the turnover;
  - enter with a passive limit in the first minute;
  - exit MOC (already done).
- **I4 C1':** cost 6.8 bp against 18 gross. The levers are those in `liq.md`: enter at the closing auction for late triggers, or trade the top 300 only (net 9-11 bp either way).
- **I5 class:** cost 9.6 against 14 gross. Restricting to short side and ranks 301-600 gives 25 bp gross, but that is two more choices made after the fact.
- **M6:** 4 bp cost; capped 7%. At 3 bp a side it nets 7.5. The opening auction's depth is the binding constraint, as for the tug of war.

## 7. Clean-VWAP check of C1'

- I reran C1' end to end inside `eod.robust_vwap()`. The result is identical to the cent: 16,333 trades, 18.32 bp (t 8.0), net 11.48. By year: 29.0 29.5 32.9 15.5 21.9 11.0 6.1 2.2.
- The reason is that the current bars (`bars5` version 2) already build bucket VWAPs from minute prices with out-of-range minute VWAPs dropped. Only 6 out-of-range buckets remain in 2016.
- So every end-to-end number here is clean. The "table" rows (bar costs) come from the liq agent's v1 cache. They reproduce liq's C1 18.89 and are used only for relative comparisons inside the same table.

## 8. Requested shared-module changes

1. **`minute_events`:** an `exit="close"` (MOC) and `exit="next_open"` option using the official auction prints. I wrote `minute_close_trades` for I3. The same goes for a per-event hold that ends at the close.
2. **`events`:** a per-trade variable exit (exit bucket per event, e.g. a news stop or first-signal exit) and an auction-to-auction mode (MOO entry), so that auction books do not need a separate evaluator.
3. **A shared pre-market snapshot product**, built once per year and aligned to the auction dataset:
   - per (session, name): previous after-hours last print; last print and shares for 04:00-08:00 and 08:00-09:25; the same for SPY.
   - Mine is `r2_sharpen.build_premarket`.
   - Other agents rebuild variants of this.
4. **`liq.news_grid` / `calibrate.news_counts`:** take an item table plus flags (Jev informative, materiality, 8-K items) instead of the raw Benzinga ticker table. Also expose the cutoff (end of bucket k-1) as a parameter.
5. **`Result.trades`** should carry `dv_rank` (liquidity) and the entry-bucket dollar volume, so liquidity groups and capacity checks need no re-attach.
6. **`jev`:** score articles naming 3+ tickers, at least those with one primary ticker. The unscored multi-ticker articles are the bulk of what the (a2) definition lets back in.
7. **`eod.md` / `eod.robust_vwap`:** note that `bars5` v2 already fixes the VWAP bug, so the workaround is now a no-op and need not be used.
