# r2_al32_trial_ph3_start

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + the company's Phase 3 trials known in the previous 756 sessions), held 63 sessions (catalogue main).

Family AL, catalogue idea AL32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 18% / 15% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | -0.0220 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 4.02% |
| daily turnover | 5.6% |
| cost-model cost a year | 4.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.29% / 1.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.78 |
| residual Sharpe after momentum and reversal | 0.88 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.94 |
| rank IC x 100 | 0.13 | 2.03 |
| IC t-stat | 0.38 | 2.72 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.19 |
| Sharpe, gross, best-net half-life | 0.87 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.70 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.88** | -0.04 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.87 | 0.88 | -0.04 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.01 | -0.07 | 0.01 | 0.05 | -0.02 | 0.03 | -0.03 | -0.04 | 0.03 | 0.05 | -0.03 | 0.13 | 0.09 | 0.05 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.87 | 4.02% | 0.71% | 5.6% |
| 2 | 0.64 | 0.78 | 3.69% | 0.55% | 4.4% |
| 5 | 0.56 | 0.69 | 3.15% | 0.50% | 4.0% |
| 10 | 0.60 | 0.73 | 3.29% | 0.47% | 3.7% |
| 20 | 0.64 | 0.76 | 3.59% | 0.44% | 3.5% |
| 40 | 0.65 | 0.76 | 3.58% | 0.41% | 3.2% |
| 60 | 0.69 | 0.81 | 3.66% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.20 | 0.13 | 0.10 | 0.13 | 0.13 | 0.03 | 0.07 | 0.06 | 0.07 | 0.07 | -0.01 | -0.03 | -0.02 | -0.01 | 0.10 | 0.07 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.97 | 1.98 | 1.80 | 1.98 | 1.80 | 1.98 | 1.80 |
| 2023 | -0.70 | -0.21 | -0.37 | -0.21 | -0.37 | -0.21 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 94% of the gross P&L (18% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 5.41% against 4.98%).
- Against the market: long side 3.29% a year (Sharpe 0.36), short side 1.68% (Sharpe 0.23; positive = its names lagged the market); long share 66%. Raw: long 4.14%, short 0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 2.17% | 0.56 | 0.27 |
| mid | 60% | 2.98% | 0.79 | 0.32 |
| high | -3% | -0.16% | -0.05 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | 1.812% | 36.4% | 501 |
| AVII@2004-01-02 | SRPT | -1.168% | -23.4% | 501 |
| PTGX@2016-08-11 | PTGX | -1.080% | -21.7% | 480 |
| DNLI@2017-12-08 | DNLI | 0.964% | 19.3% | 501 |
| RDUS@2014-06-06 |  | 0.833% | 16.7% | 168 |
| TGTX@2013-05-30 | TGTX | -0.815% | -16.3% | 416 |
| ALEC@2019-02-07 | ALEC | 0.766% | 15.4% | 501 |
| AERI@2013-10-25 |  | 0.739% | 14.8% | 231 |
| PTCT@2013-06-20 | PTCT | -0.646% | -13.0% | 501 |
| AUPH@2014-09-02 | AUPH | -0.643% | -12.9% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.02207 | 82.5% | 1.8218% | 18.4% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.02942 | -49.3% | -1.4502% | -14.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.01866 | 68.4% | 1.2763% | 12.9% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.02552 | -49.9% | -1.2748% | -12.9% |  |
| 2022-08-23 | AERI@2013-10-25 | AERI | 0.02927 | 36.0% | 1.0527% | 10.6% |  |
| 2023-07-10 | NVAX@2004-01-02 | NVAX | 0.03199 | 29.5% | 0.9424% | 9.5% |  |
| 2022-12-20 | RCUS@2018-03-15 | RCUS | 0.02700 | -32.5% | -0.8779% | -8.9% |  |
| 2023-10-31 | AVII@2004-01-02 | SRPT | 0.02231 | -37.5% | -0.8358% | -8.4% |  |
| 2022-11-28 | AXSM@2015-11-19 | AXSM | 0.02482 | 31.5% | 0.7827% | 7.9% |  |
| 2022-08-09 | NVAX@2004-01-02 | NVAX | 0.02598 | -29.6% | -0.7702% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.11 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **2,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
