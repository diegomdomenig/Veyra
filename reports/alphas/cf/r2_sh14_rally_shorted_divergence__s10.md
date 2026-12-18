# r2_sh14_rally_shorted_divergence__s10

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (10, 63), return window 10 sessions (catalogue variant).

Family SH, catalogue idea SH14; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.04** |
| Sharpe, gross, unsmoothed | -0.77 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.04 / -0.82 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / -0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 12% / 29% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -1.06 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 1.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.77 | -0.17 |
| residual Sharpe after momentum and reversal | 1.04 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.26 |
| rank IC x 100 | -0.13 | -0.05 |
| IC t-stat | -1.06 | -0.41 |
| P&L t-stat, gross, unsmoothed | -1.22 | -0.26 |
| Sharpe, gross, best-net half-life | 1.04 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.04 | **1.04** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.77 | -0.82 | 0.03 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.20 | 0.01 | -0.05 | 0.08 | 0.07 | 0.04 | 0.09 | -0.20 | 0.14 | 0.02 | 0.05 | -0.10 | -0.00 | -0.16 | 0.18 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | -0.77 | -6.82% | 5.69% | 45.1% |
| 2 | -2.96 | -0.43 | -3.76% | 2.97% | 23.6% |
| 5 | -1.86 | -0.13 | -2.44% | 2.03% | 16.1% |
| 10 | -1.07 | 0.26 | -1.40% | 1.49% | 11.8% |
| 20 | -0.38 | 0.70 | -0.48% | 1.13% | 9.0% |
| 40 | -0.01 | 0.88 | -0.02% | 0.91% | 7.2% |
| 60 | 0.24 | 1.04 | 0.32% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.06 | 0.04 | 0.03 | 0.02 | 0.08 | 0.14 | 0.06 | 0.12 | 0.12 | 0.15 | 0.23 | 0.11 | 0.05 | 0.01 | 0.03 | 0.13 | 0.19 | 0.16 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.24 | 1.33 | 0.55 | -0.88 | -5.80 | 1.33 | 0.55 |
| 2023 | -0.02 | 0.72 | -0.12 | -0.64 | -6.11 | 0.72 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.04

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.00% against 1.38%).
- Against the market: long side 0.14% a year (Sharpe 0.13), short side 1.27% (Sharpe 1.37; positive = its names lagged the market); long share 10%. Raw: long 1.01%, short 0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.71% | 0.77 | 0.33 |
| mid | -20% | -0.28% | -0.33 | 0.33 |
| high | 69% | 0.95% | 1.28 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.140% | 10.1% | 74 |
| EBIX@2004-01-02 | EBIX | 0.109% | 7.9% | 482 |
| NINE@2018-01-19 | NINE | -0.105% | -7.6% | 74 |
| WTI@2005-01-28 | WTI | -0.100% | -7.2% | 179 |
| FRC@2010-12-09 |  | 0.092% | 6.7% | 333 |
| SD@2016-10-04 | SD | 0.089% | 6.4% | 390 |
| BHVN@2022-10-04 | BHVN | 0.085% | 6.1% | 55 |
| IMGN@2004-01-02 | IMGN | 0.084% | 6.1% | 203 |
| MAXR@2017-10-10 |  | 0.083% | 6.0% | 355 |
| BMEA@2021-04-16 | BMEA | -0.082% | -6.0% | 139 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00128 | 259.7% | 0.3320% | 12.1% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | 0.00435 | 40.2% | 0.1749% | 6.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00129 | 135.8% | 0.1746% | 6.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00175 | 99.7% | -0.1744% | -6.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00136 | 124.8% | 0.1694% | 6.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00144 | 87.5% | 0.1259% | 4.6% |  |
| 2023-11-28 | CABA@2019-10-25 | CABA | 0.00403 | -26.8% | -0.1079% | -3.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00053 | 198.9% | 0.1047% | 3.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00103 | 97.0% | -0.0995% | -3.6% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00131 | 69.3% | 0.0909% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.77

- Top 1% of name-days: 24% of the gross P&L (11% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.76 (return a year -0.87% against -0.89%).
- Against the market: long side -1.43% a year (Sharpe -0.76), short side 0.57% (Sharpe 0.29; positive = its names lagged the market); long share 165%. Raw: long -0.52%, short -0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.22% | -0.28 | 0.33 |
| mid | 81% | -0.72% | -0.90 | 0.33 |
| high | -6% | 0.05% | 0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | -0.123% | 13.9% | 493 |
| TWST@2018-10-31 | TWST | -0.123% | 13.8% | 501 |
| CVNA@2017-04-28 | CVNA | -0.104% | 11.7% | 474 |
| FCBP@2004-01-02 |  | 0.099% | -11.2% | 486 |
| PRTA@2012-12-21 | PRTA | 0.088% | -10.0% | 501 |
| NEO@2012-12-10 | NEO | -0.086% | 9.7% | 501 |
| VCYT@2013-10-30 | VCYT | -0.083% | 9.4% | 501 |
| IHRT@2019-07-18 | IHRT | -0.078% | 8.8% | 306 |
| TROX@2012-06-18 | TROX | 0.074% | -8.4% | 501 |
| NCLH@2013-01-18 | NCLH | 0.074% | -8.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-10 | SHC@2020-11-20 | SHC | -0.00111 | 99.7% | -0.1108% | 6.3% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00105 | 87.5% | 0.0916% | -5.2% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00104 | 82.5% | -0.0858% | 4.9% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00096 | 82.8% | -0.0796% | 4.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00062 | 124.8% | 0.0775% | -4.4% |  |
| 2023-06-12 | KDNY@2020-10-06 | KDNY | 0.00128 | 58.3% | 0.0745% | -4.2% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | 0.00118 | -62.6% | -0.0741% | 4.2% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00119 | -60.9% | 0.0723% | -4.1% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00113 | -56.9% | -0.0645% | 3.7% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | 0.00120 | -53.6% | -0.0645% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.12 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **4,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
