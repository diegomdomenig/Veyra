# r2_al32_trial_ph3_start__ls_h126

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 126 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.32 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.66 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 13% / 52% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 60% |
| event IC (scored names only), mean / t-stat | -0.0252 / -1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 3.9% |
| cost-model cost a year | 3.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.31% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.20 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.20 |
| residual Sharpe after momentum and reversal | 0.32 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.30 |
| rank IC x 100 | 0.45 | 0.86 |
| IC t-stat | 0.95 | 1.41 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.31 |
| Sharpe, gross, best-net half-life | 0.34 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.11 |
| best-net half-life | 40 | 0 |
| style R² | 0.07 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.34 | **0.32** | 0.06 | 0.10 | 0.00 |
| unsmoothed (h0) | 0.34 | 0.33 | -0.02 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | -0.05 | 0.08 | -0.01 | -0.09 | 0.01 | -0.07 | 0.00 | 0.16 | -0.05 | 0.03 | 0.04 | 0.12 | 0.02 | 0.07 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.34 | 2.00% | 0.67% | 5.3% |
| 2 | 0.16 | 0.26 | 1.41% | 0.57% | 4.5% |
| 5 | 0.07 | 0.16 | 0.62% | 0.54% | 4.3% |
| 10 | -0.00 | 0.09 | -0.02% | 0.51% | 4.1% |
| 20 | 0.05 | 0.14 | 0.41% | 0.50% | 4.0% |
| 40 | 0.25 | 0.34 | 2.05% | 0.49% | 3.9% |
| 60 | 0.16 | 0.25 | 1.27% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.45 | 0.41 | 0.41 | 0.40 | 0.40 | 0.41 | 0.25 | 0.30 | 0.18 | 0.27 | 0.23 | 0.27 | 0.24 | 0.14 | 0.18 | 0.32 | 0.36 | 0.50 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.65 | 0.55 | 0.47 | 0.78 | 0.69 | 0.55 | 0.47 |
| 2023 | 0.24 | 0.09 | -0.01 | -0.31 | -0.44 | 0.09 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.34

- Top 1% of name-days: 105% of the gross P&L (13% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 4.14% against 2.79%).
- Against the market: long side 2.31% a year (Sharpe 0.21), short side 0.56% (Sharpe 0.05; positive = its names lagged the market); long share 81%. Raw: long 3.09%, short -0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 166% | 4.63% | 0.86 | 0.34 |
| mid | -38% | -1.06% | -0.17 | 0.35 |
| high | -28% | -0.78% | -0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 2.893% | 103.8% | 501 |
| PRVB@2018-07-24 |  | -1.490% | -53.5% | 81 |
| VRX@2004-01-02 | BHC | 1.238% | 44.4% | 145 |
| IMGN@2004-01-02 | IMGN | -1.216% | -43.7% | 210 |
| AERI@2013-10-25 |  | 1.207% | 43.3% | 231 |
| NVAX@2004-01-02 | NVAX | -1.130% | -40.5% | 501 |
| PTGX@2016-08-11 | PTGX | -1.002% | -36.0% | 480 |
| ARQT@2020-01-31 | ARQT | 0.964% | 34.6% | 251 |
| OPHT@2013-09-25 |  | -0.960% | -34.5% | 375 |
| CYTK@2004-04-29 | CYTK | 0.951% | 34.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.02029 | 268.1% | 5.4405% | 98.2% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.01303 | 259.7% | -3.3829% | -61.1% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.03484 | -49.9% | -1.7403% | -31.4% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.02445 | -63.8% | -1.5605% | -28.2% |  |
| 2022-12-20 | RCUS@2018-03-15 | RCUS | 0.03858 | -32.5% | -1.2543% | -22.6% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.01761 | 65.7% | 1.1577% | 20.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.01189 | 97.0% | -1.1541% | -20.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.01375 | 82.8% | -1.1382% | -20.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00831 | 135.8% | -1.1282% | -20.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.01357 | 82.5% | 1.1203% | 20.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 232% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.94% against 2.92%).
- Against the market: long side 4.63% a year (Sharpe 0.39), short side -1.68% (Sharpe -0.16; positive = its names lagged the market); long share 157%. Raw: long 5.44%, short -2.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 144% | 4.22% | 0.91 | 0.33 |
| mid | 28% | 0.83% | 0.12 | 0.37 |
| high | -73% | -2.12% | -0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 3.939% | 134.7% | 501 |
| CYTK@2004-04-29 | CYTK | 1.307% | 44.7% | 501 |
| AERI@2013-10-25 |  | 1.114% | 38.1% | 231 |
| PRVB@2018-07-24 | PRVB | -1.114% | -38.1% | 51 |
| NVAX@2004-01-02 | NVAX | -1.094% | -37.4% | 501 |
| ALEC@2019-02-07 | ALEC | 1.090% | 37.3% | 501 |
| IMGN@2004-01-02 | IMGN | -1.002% | -34.3% | 210 |
| RYTM@2017-10-05 | RYTM | -0.918% | -31.4% | 437 |
| AVII@2004-01-02 | SRPT | -0.884% | -30.2% | 501 |
| AUPH@2014-09-02 | AUPH | -0.854% | -29.2% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.02658 | 268.1% | 7.1265% | 122.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00975 | 259.7% | -2.5316% | -43.6% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.02113 | 65.7% | 1.3886% | 23.9% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.02698 | -49.9% | -1.3478% | -23.2% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.02295 | -49.3% | -1.1317% | -19.5% |  |
| 2022-08-23 | AERI@2013-10-25 | AERI | 0.03035 | 36.0% | 1.0915% | 18.8% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.01291 | 82.5% | 1.0660% | 18.3% |  |
| 2023-10-31 | AVII@2004-01-02 | SRPT | 0.02787 | -37.5% | -1.0445% | -18.0% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.01071 | 97.0% | -1.0397% | -17.9% |  |
| 2022-12-20 | RCUS@2018-03-15 | RCUS | 0.03161 | -32.5% | -1.0277% | -17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **2,360**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
