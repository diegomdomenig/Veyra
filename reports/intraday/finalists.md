# Intraday finalists for the 2020-21 pseudo-holdout: proposal (2026-12-13)

**Scope:** both agent rounds. Round 1 has six families plus Jev (`summary.md`); round 2 has five batches (`r2_*.md`). Every number below is in-sample, 2012-2019. Nothing has been run on 2020 or later.

**Reading the table:**
- Gross and net are bp per trade at $25k.
  - Auction legs cost 1 bp a side plus the SPY hedge.
  - Continuous-session legs use the quote-calibrated cost model, now the default.
- t is clustered by day.
- **pre** means the test was registered before it was run. **post hoc** means it was found while slicing a pre-registered test. Post-hoc rows are the ones the pseudo-holdout matters most for.

**Fixes since the round-1 summary.** These numbers already include them:
- Closing-auction decisions now come before NYSE's 15:45 cut-off (before April 2019). Composite B goes from 8.6 to 8.4.
- Close exits after the cut-off now go to the last 5 minutes in continuous trading. C1 and C2 change by less than 0.1 bp.
- The quote cost model is the default.
- No candidate changed in the duplicate-assignment audit.

## Ranked candidates

### News and filings

| # | candidate | source | status | trades/day | gross bp (t) | net | yrs + | notes |
|---|---|---|---|---|---|---|---|---|
| N1 | **Insider open-market purchase, Form 4 filed overnight**: MOO → MOC | r2_edgar I11 | pre | 1.23 | **37.8 (6.9)** | 33.8 | 8/8 | Strongest new idea. ≤ 3.5% overlap with other books. To d+3: 62.2. The top 100 names make −0.4. |
| N2 | **Insider purchase in session**: +1 min → close | r2_edgar I11 | pre | 0.32 | **36.0 (6.3)** | 25.4 | 8/8 | Decays with delay: 31.0 at +5 min, 22.5 at +15 min. |
| N3 | **J-B at the auctions**: Jev agrees with a > 2σ pre-market gap, MOO → MOC | r2_sharpen I1 | pre | 1.54 | 30.0 (2.4) | 26.8 | 7/8 | The same trades as round 1's J-B (#3), executed at about a quarter of the cost. z3: 47.3 (3.0). Mostly earnings mornings; 2019 −15. |
| N4 | **Earnings-call reversal**: the call window moves against the headline, trade the call's direction | r2_earnings I16 | pre | 0.43 | 51.9 (3.0) | 48.5 | 8/8 | Call window is a fixed offset (no call times). Top-100 names are negative. |
| N5 | **J-C confirmed by a > 2σ pre-move**: +1 min → MOC | r2_sharpen I3 | pre | 0.73 | 32.2 (3.5) | 25.2 | 7/8 | Most independent news book (about 10% overlap). All J-C trades held to MOC: 13.4 (5.5) / +6.5. |
| N6 | Earnings open book, to next close | news (round 1, #2) | pre | 5.3 | 28.1 (4.0) | 19.1 | 8/8 | Decays from 25 to 12 by 2019. |
| N7 | **Earnings gap follow \|z\| > 4**, MOO → MOC | auction (round 1, #4) | pre | 4.2 | 23.8 (3.8) | 21.2 | 8/8 | Parent of N8. |
| N8 | N7 kept only with ≥ 30 pre-open trades (08:55-09:25) | r2_earnings | post hoc | 2.49 | **45.1 (5.8)** | 42.3 | 8/8 | The gross rises steadily with pre-open activity; pre-market dollar volume agrees. |
| N9 | **Peer earnings read-through**: top-5 text peers follow a member's > 4σ earnings gap, MOO → MOC | r2_earnings I18 baseline | post hoc | 26.3 | 13.3 (**11.2**) | 10.6 | 8/8 | Random-peer placebo 1.3. Halves in 2019 (6.8). 19% of trades above the auction cap. |
| N10 | Convertible issuance, short on day 0 | r2_edgar I14 | post hoc (second trial) | 0.20 | 51.1 (3.2) | 47.1 | 8/8 | About 50 events a year. |
| N11 | Follow the extended-hours move after the earnings headline | r2_earnings M30 | post hoc | 3.07 | 30.8 (4.2) | 28.1 | 7/8 | |
| N12 | Unprompted downgrade with a ≤ −1σ gap, short MOO → MOC | r2_earnings I19 | post hoc | 2.30 | 17.4 (4.6) | 13.4 | 7/8 | Unfiltered E3: 9.4 (2.9). |
| N13 | Distress 8-Ks (non-reliance, acceleration, CFO exit), short | r2_edgar I8 | pre, marginal | 0.44 | 17.4 (2.1) | 13.4 | 7/8 | Rests on rare filings. |
| N14 | Short MOC → MOO after a −3σ Jev-negative earnings day | r2_earnings I19 E1 | post hoc | 0.97 | 15.3 (3.4) | 11.3 | 7/8 | Re-checked after the cut-off fix. |
| N15 | Price-target innovation, top/bottom decile | r2_earnings I20 | pre, weak | 2.29 | 10.9 (2.0) | 7.9 | 6/8 | Mostly the short side. |
| N16 | J-A, J-C as designed, news C, news B | round 1 #9, #10, #7, #8 | pre | | 9-17 | about 0 to +9 | | Superseded by N3 and N5. |

### Liquidity and no-news fades

| # | candidate | source | status | trades/day | gross bp (t) | net | yrs + | notes |
|---|---|---|---|---|---|---|---|---|
| L1 | **C2'**: overextension fade, σ ≥ 1.8%, no-news defined by Jev plus no 8-K | r2_sharpen I4 | pre | 2.71 | **35.7 (7.4)** | 26.7 | 8/8 | Replaces C2 (34.1 / 25.0). Weaker 2018-19. |
| L2 | **C1'**: the same at every σ | r2_sharpen I4 | pre | 8.12 | 18.3 (8.0) | 11.5 | 8/8 | Replaces C1. Decaying: about 30 bp in 2014, 6 and 2 in 2018-19. |
| L3 | C3: no-news gap fade ≥ 3σ, 09:35 → close | liq (round 1, #5) | pre | 7.3 | 19.0 (3.0) | 9.8 | 7/8 | |
| L4 | Retail-attention MOO fade | r2_sharpen M6 | pre | 3.05 | 19.5 (2.3) | 15.5 | 7/8 | Adds little beyond tug of war × pre-market pop. |
| L5 | J4: stock lags an ETF shock, to close | leadlag (round 1, #11) | pre | 11.3 | 8.8 (4.3) | 1.2 | 8/8 | 42% of P&L on 61 shock days. |

### Auctions, flows and the calendar

| # | candidate | source | status | trades/day | gross bp (t) | net | yrs + | notes |
|---|---|---|---|---|---|---|---|---|
| A1 | **Dividend pay date**: long MOC the evening before, out at the pay-date MOO | r2_flows M13A | pre | 2.8 (153 event days/yr) | 12.5 (**8.2**) | 8.5 | 8/8 | Placebos about 0.7. Rises with yield. **Decaying: 21.9 → 3.5 by 2019.** |
| A2 | **S&P 500 deletions**: sell 15:30 → MOC on the trade day | r2_flows M9a | pre | 8 days/yr | 40.7 (3.7) | 33.5 | 6/8 | Tiny sample. The announcement-morning fade (39 / 79 bp) is post hoc. |
| A3 | **Auction composite B** (1% tails, both legs) | auction (round 1, #12) | pre | 38 | 8.4 (8.1) | 6.4 | 8/8 | After the cut-off fix. Tug of war A (#15, 7.2 / 5.2) is its plain version. |
| A4 | **LOO ladder**, k = 2, exit at the 10:00-10:05 VWAP | r2_auction_orders M2 | pre | 2.7 | 11.3 (4.4) | 5.2 | 7/8 | About 33 names a day. Expiry days earn about 3×. |
| A5 | Opening-auction seasonality | eod (round 1, #13) | pre | 10.7 | 8.0 (7.5) | 1.6 | 8/8 | |
| A6 | Big-day SPY intraday momentum | eod (round 1, #16) | pre | 0.16 | 6.3 (3.9) | 4.7 | 7/8 | |
| A7 | Close seasonality | eod (round 1, #17) | pre | 6.1 | 5.7 (**15.0**) | 0.0 | 8/8 | Highest t. A passive-execution candidate. |
| A8 | Leveraged-ETF rebalance; vol-control clock | r2_flows M10, M11 | pre | | 3.1 (2.8); 2.9 (2.1) | ≤ 1.5 | 6/8 | Inputs for a closing-flow forecaster, not books. |

### ix daily alphas
The 13 alphas the ix agent recommended run as one set through the existing daily holdout path (`ix.md`).

## Proposed finalists

**Rules for the run:**
- One frozen run each on 2020-21.
- A family's variants are run together (parent, filter and sensitivity) and reported side by side. Running them together costs nothing extra in multiple-testing terms, as long as nothing is re-tuned afterwards.

**Proposed (14 books):**

| # | finalist | variants run alongside |
|---|---|---|
| 1 | N1 + N2 insider purchases | overnight and in session; first purchase in 2 years; to d+3 |
| 2 | N3 J-B at the auctions | z2 and z3; round 1's 09:35 version for reference |
| 3 | N4 earnings-call reversal | |
| 4 | N5 J-C confirmed to MOC | all J-C to MOC |
| 5 | N6 earnings open book | |
| 6 | N7 + N8 earnings gap at the auctions | parent and the pre-open tape filter |
| 7 | N9 peer earnings read-through | |
| 8 | N10 convertible day-0 short | |
| 9 | L1 + L2 C2' and C1' | C1 and C2 for reference |
| 10 | A1 dividend pay date | |
| 11 | A2 S&P deletions into the close | |
| 12 | A3 auction composite B | tug of war A |
| 13 | A4 LOO ladder | |
| 14 | A6 SPY momentum and A7 close seasonality | |

**Plus:** the ix set (13 daily alphas).

**Optional:**
- the post-hoc slices N11, N12 and N14;
- N13, L3, L4, L5 and A5.

**Not proposed:**
- N15: weak;
- N16: superseded;
- A8: features rather than books;
- J11: about 0 by 2019;
- the no-news jump fade: a feature.

## What the 2020-21 run needs first
1. **Auction dataset for 2020-21.** `_auction_data` v2 stops at 2019. It needs a pseudo-holdout build kept apart from the in-sample cache. This applies to N1, N3, N7-N10, A1-A4.
2. **Pre-market and Jev inputs.** Jev scores already cover 2012-2021 for Benzinga; N3 and N5 need no new spend. N4 and N8 need the pre-market snapshot for 2020-21.
3. **EDGAR for 2020-21:**
   - Form 4 purchases (N1, N2). Check that the index covers 2020-21.
   - Convertible prospectus heads (N10). The offering targets already include 2020-21.
4. **Panels.** Each finalist module must read 2020-21 through an explicit pseudo-holdout window, so that its in-sample code paths keep their 2019 cut.
5. **Logging.** Every run is logged once in `reports/pseudo_holdout_log.md`.
