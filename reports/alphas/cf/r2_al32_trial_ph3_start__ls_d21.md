# r2_al32_trial_ph3_start__ls_d21

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held from 21 to 62 sessions after the registration; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 14% / -23% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | -0.0199 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 2.30% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | -0.03 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.16 | -0.32 |
| residual Sharpe after momentum and reversal | 0.42 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.22 |
| rank IC x 100 | 0.45 | 1.41 |
| IC t-stat | 1.07 | 2.10 |
| P&L t-stat, gross, unsmoothed | -0.23 | -0.48 |
| Sharpe, gross, best-net half-life | 0.42 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | -0.10 |
| best-net half-life | 60 | 40 |
| style R² | 0.04 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.42** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.16 | -0.15 | -0.09 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.04 | 0.05 | 0.02 | -0.07 | -0.02 | 0.01 | -0.02 | 0.10 | -0.01 | 0.03 | 0.01 | 0.10 | 0.04 | 0.04 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.16 | -2.43% | 1.02% | 8.1% |
| 2 | -0.39 | -0.26 | -2.91% | 0.75% | 5.9% |
| 5 | -0.49 | -0.37 | -3.64% | 0.65% | 5.2% |
| 10 | -0.34 | -0.22 | -2.51% | 0.60% | 4.7% |
| 20 | -0.05 | 0.06 | -0.34% | 0.54% | 4.3% |
| 40 | 0.28 | 0.38 | 2.08% | 0.50% | 3.9% |
| 60 | 0.32 | 0.42 | 2.30% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.54 | 0.54 | 0.32 | 0.38 | 0.35 | 0.23 | 0.05 | 0.10 | 0.17 | -0.09 | -0.16 | -0.28 | -0.30 | -0.34 | -0.29 | -0.28 | -0.49 | -0.37 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.82 | 1.11 | 1.01 | -0.35 | -0.53 | 1.11 | 1.01 |
| 2023 | 0.08 | -0.37 | -0.47 | 0.02 | -0.14 | -0.37 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -1% of the gross P&L (14% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 3.70% against 3.02%).
- Against the market: long side 1.47% a year (Sharpe 0.15), short side 1.41% (Sharpe 0.16; positive = its names lagged the market); long share 51%. Raw: long 2.44%, short 0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 2.86% | 0.63 | 0.26 |
| mid | -10% | -0.31% | -0.06 | 0.29 |
| high | 15% | 0.47% | 0.13 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 1.861% | 61.6% | 501 |
| AERI@2013-10-25 |  | 1.797% | 59.4% | 231 |
| NVAX@2004-01-02 | NVAX | -1.380% | -45.6% | 501 |
| APLS@2017-11-09 | APLS | -1.350% | -44.7% | 501 |
| VRX@2004-01-02 | BHC | 1.306% | 43.2% | 164 |
| RYTM@2017-10-05 | RYTM | -1.172% | -38.8% | 437 |
| LNTH@2015-06-25 | LNTH | 0.986% | 32.6% | 264 |
| IMGN@2004-01-02 | IMGN | -0.981% | -32.4% | 210 |
| KOD@2018-10-04 | KOD | -0.887% | -29.3% | 40 |
| PTGX@2016-08-11 | PTGX | -0.885% | -29.3% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.01289 | 268.1% | 3.4567% | 57.5% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.04909 | -49.9% | -2.4519% | -40.8% |  |
| 2022-12-20 | RCUS@2018-03-15 | RCUS | 0.04527 | -32.5% | -1.4719% | -24.5% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.01716 | 82.5% | 1.4165% | 23.6% |  |
| 2022-08-23 | AERI@2013-10-25 | AERI | 0.03451 | 36.0% | 1.2412% | 20.6% |  |
| 2023-10-31 | AVII@2004-01-02 | SRPT | 0.03178 | -37.5% | -1.1911% | -19.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.01205 | 97.0% | -1.1694% | -19.5% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.01708 | 68.4% | -1.1681% | -19.4% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.01749 | 65.7% | 1.1497% | 19.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.01364 | 82.8% | -1.1291% | -18.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: -47% of the gross P&L (15% of the absolute contributions); top 10 names: -100%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 1.22% against -1.16%).
- Against the market: long side 0.92% a year (Sharpe 0.09), short side -2.22% (Sharpe -0.24; positive = its names lagged the market); long share -71%. Raw: long 1.91%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | 0.12% | 0.02 | 0.22 |
| mid | -126% | 1.46% | 0.28 | 0.31 |
| high | 236% | -2.73% | -0.69 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | 2.344% | -202.5% | 501 |
| DNLI@2017-12-08 | DNLI | 2.051% | -177.2% | 409 |
| AVII@2004-01-02 | SRPT | -1.799% | 155.5% | 501 |
| BTAI@2018-03-08 | BTAI | -1.469% | 126.9% | 419 |
| ALEC@2019-02-07 | ALEC | 1.140% | -98.5% | 501 |
| PTGX@2016-08-11 | PTGX | -1.118% | 96.6% | 480 |
| PTCT@2013-06-20 | PTCT | -1.001% | 86.5% | 501 |
| LNTH@2015-06-25 | LNTH | 0.942% | -81.4% | 264 |
| LLY@2004-01-02 | LLY | 0.919% | -79.4% | 501 |
| TGTX@2013-05-30 | TGTX | -0.852% | 73.7% | 416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.03397 | 82.5% | 2.8042% | -121.9% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.04466 | -49.3% | -2.2015% | 95.7% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.04121 | -49.9% | -2.0584% | 89.5% |  |
| 2023-10-31 | AVII@2004-01-02 | SRPT | 0.04332 | -37.5% | -1.6234% | 70.6% |  |
| 2022-12-20 | RCUS@2018-03-15 | RCUS | 0.04816 | -32.5% | -1.5659% | 68.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00567 | 268.1% | -1.5202% | 66.1% |  |
| 2023-07-10 | NVAX@2004-01-02 | NVAX | 0.04771 | 29.5% | 1.4057% | -61.1% |  |
| 2023-12-14 | GKOS@2015-06-25 | GKOS | 0.04730 | 25.4% | 1.1992% | -52.1% |  |
| 2022-11-28 | AXSM@2015-11-19 | AXSM | 0.03602 | 31.5% | 1.1358% | -49.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00424 | 259.7% | -1.1021% | 47.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **2,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
