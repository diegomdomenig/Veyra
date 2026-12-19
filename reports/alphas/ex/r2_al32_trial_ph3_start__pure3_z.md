# r2_al32_trial_ph3_start__pure3_z

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; pure Phase 3 trials only, x = 1 / (1 + n), held 63 sessions, z-scored.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 178% / 18% / 137% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 3.23% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.16% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.52 |
| residual Sharpe after momentum and reversal | 0.62 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.76 |
| rank IC x 100 | 0.78 | 1.22 |
| IC t-stat | 2.95 | 3.85 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.66 |
| Sharpe, gross, best-net half-life | 0.61 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.62** | 0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.54 | 0.01 | -0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.00 | 0.03 | 0.02 | 0.03 | 0.01 | 0.06 | 0.06 | -0.02 | -0.05 | -0.05 | 0.01 | -0.07 | 0.02 | 0.02 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.51 | 2.71% | 0.94% | 7.5% |
| 2 | 0.35 | 0.48 | 2.61% | 0.70% | 5.6% |
| 5 | 0.33 | 0.45 | 2.45% | 0.62% | 4.9% |
| 10 | 0.36 | 0.47 | 2.64% | 0.57% | 4.5% |
| 20 | 0.43 | 0.54 | 2.99% | 0.52% | 4.1% |
| 40 | 0.47 | 0.58 | 3.13% | 0.47% | 3.7% |
| 60 | 0.50 | 0.61 | 3.23% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.75 | 0.78 | 0.82 | 0.81 | 0.71 | 0.71 | 0.64 | 0.65 | 0.68 | 0.59 | 0.56 | 0.61 | 0.59 | 0.60 | 0.63 | 0.61 | 0.58 | 0.62 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.11 | 0.50 | 0.40 | 0.91 | 0.73 | 0.50 | 0.40 |
| 2013 | 0.87 | 0.34 | 0.24 | 1.00 | 0.83 | 0.34 | 0.24 |
| 2014 | 0.10 | -0.25 | -0.36 | 0.37 | 0.21 | -0.25 | -0.36 |
| 2015 | 0.39 | 2.28 | 2.17 | 0.92 | 0.73 | 2.28 | 2.17 |
| 2016 | 1.35 | -0.26 | -0.40 | -1.26 | -1.43 | -0.26 | -0.40 |
| 2017 | 0.29 | -0.78 | -0.91 | -0.74 | -0.89 | -0.78 | -0.91 |
| 2018 | 0.68 | 1.96 | 1.85 | 0.35 | 0.20 | 1.96 | 1.85 |
| 2019 | 1.18 | 1.35 | 1.25 | 1.40 | 1.28 | 1.35 | 1.25 |
| 2020 | 0.43 | -0.30 | -0.40 | 0.46 | 0.32 | -0.30 | -0.40 |
| 2021 | 1.39 | 1.24 | 1.13 | 1.41 | 1.28 | 1.24 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: 178% of the gross P&L (18% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 4.20% against 3.93%).
- Against the market: long side 4.16% a year (Sharpe 0.40), short side -0.21% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 12.01%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.91% | 0.21 | 0.29 |
| mid | 27% | 1.08% | 0.24 | 0.34 |
| high | 49% | 1.94% | 0.58 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.978% | 24.9% | 695 |
| PCYC@2004-01-02 |  | 0.713% | 18.1% | 857 |
| BTAI@2018-03-08 | BTAI | 0.643% | 16.3% | 442 |
| INSY@2013-05-02 | INSY | 0.529% | 13.4% | 1176 |
| ESPR@2013-06-26 | ESPR | 0.478% | 12.1% | 1762 |
| RARE@2014-01-31 | RARE | 0.459% | 11.7% | 1742 |
| ARIA@2004-01-02 |  | 0.423% | 10.7% | 1257 |
| WPI@2004-01-02 |  | 0.394% | 10.0% | 2116 |
| SRNE@2013-10-25 | SRNE | 0.393% | 10.0% | 885 |
| TGTX@2013-05-30 | TGTX | 0.368% | 9.4% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03560 | 97.6% | 3.4755% | 8.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04862 | 70.5% | 3.4300% | 8.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.03766 | 86.9% | 3.2716% | 8.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00798 | 295.4% | -2.3571% | -6.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03240 | 64.9% | 2.1017% | 5.3% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03114 | -63.6% | -1.9804% | -5.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02667 | 74.1% | 1.9778% | 5.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00672 | 281.1% | -1.8901% | -4.8% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | 0.05327 | -34.0% | -1.8119% | -4.6% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.03753 | 44.3% | 1.6618% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 207% of the gross P&L (24% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 4.85% against 3.90%).
- Against the market: long side 4.29% a year (Sharpe 0.38), short side -0.39% (Sharpe -0.04; positive = its names lagged the market); long share 110%. Raw: long 12.14%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.27% | 0.25 | 0.29 |
| mid | 33% | 1.29% | 0.24 | 0.34 |
| high | 35% | 1.35% | 0.36 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.980% | 25.1% | 857 |
| ESPR@2013-06-26 | ESPR | 0.829% | 21.2% | 1762 |
| AXSM@2015-11-19 | AXSM | 0.633% | 16.2% | 695 |
| RARX@2016-10-26 |  | 0.589% | 15.1% | 274 |
| AKBA@2014-03-20 | AKBA | 0.556% | 14.2% | 168 |
| RARE@2014-01-31 | RARE | 0.542% | 13.9% | 1742 |
| SNTA@2007-02-06 | MDGL | -0.512% | -13.1% | 1319 |
| BTAI@2018-03-08 | BTAI | 0.504% | 12.9% | 442 |
| GTHX@2017-05-17 | GTHX | 0.490% | 12.6% | 861 |
| INSY@2013-05-02 | INSY | 0.473% | 12.1% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.05833 | 101.1% | 5.8976% | 15.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.04398 | -75.5% | -3.3205% | -8.5% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.07951 | 40.9% | 3.2506% | 8.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.03973 | -71.0% | -2.8211% | -7.2% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03917 | -63.6% | -2.4908% | -6.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.03812 | 64.9% | 2.4728% | 6.3% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | 0.05408 | 38.0% | 2.0546% | 5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00671 | 295.4% | -1.9833% | -5.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.04007 | 49.0% | 1.9618% | 5.0% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | 0.04540 | -42.1% | -1.9134% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.92 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **79,305**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
