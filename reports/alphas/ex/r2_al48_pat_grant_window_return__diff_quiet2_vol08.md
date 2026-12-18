# r2_al48_pat_grant_window_return__diff_quiet2_vol08

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet (at most 0.8 times the mean dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.08 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 13% / 5% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.05% / -1.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.24 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.13 | 0.16 |
| residual Sharpe after momentum and reversal | 0.18 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.14 |
| rank IC x 100 | -0.02 | 0.00 |
| IC t-stat | -0.33 | 0.05 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.49 |
| Sharpe, gross, best-net half-life | 0.18 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.18 | **0.18** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.15 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.00 | 0.03 | -0.04 | 0.06 | -0.04 | 0.01 | -0.07 | 0.04 | 0.07 | 0.02 | 0.02 | 0.04 | -0.03 | 0.02 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.13 | -0.79% | 0.76% | 6.1% |
| 2 | -0.40 | 0.08 | -0.70% | 0.60% | 4.8% |
| 5 | -0.35 | 0.08 | -0.61% | 0.50% | 4.0% |
| 10 | -0.27 | 0.13 | -0.47% | 0.44% | 3.5% |
| 20 | -0.20 | 0.17 | -0.35% | 0.39% | 3.1% |
| 40 | -0.16 | 0.18 | -0.28% | 0.35% | 2.8% |
| 60 | -0.19 | 0.13 | -0.34% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.03 | -0.04 | -0.05 | -0.04 | -0.04 | -0.05 | -0.07 | -0.07 | -0.07 | -0.07 | -0.09 | -0.10 | -0.07 | -0.06 | -0.04 | -0.04 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.26 | -0.10 | 0.41 | -0.16 | 0.26 | -0.10 |
| 2013 | 0.61 | 0.65 | 0.29 | 1.23 | 0.56 | 0.65 | 0.29 |
| 2014 | -0.10 | -0.81 | -1.20 | 0.04 | -0.63 | -0.81 | -1.20 |
| 2015 | -0.15 | 0.20 | -0.11 | 0.32 | -0.24 | 0.20 | -0.11 |
| 2016 | -0.24 | 0.25 | -0.12 | 0.15 | -0.44 | 0.25 | -0.12 |
| 2017 | 0.01 | -1.80 | -2.15 | -0.49 | -1.09 | -1.80 | -2.15 |
| 2018 | 0.06 | 0.42 | 0.10 | -0.79 | -1.35 | 0.42 | 0.10 |
| 2019 | 0.10 | 2.17 | 1.83 | 1.52 | 0.95 | 2.17 | 1.83 |
| 2020 | -0.33 | 0.79 | 0.49 | -0.31 | -0.82 | 0.79 | 0.49 |
| 2021 | -0.06 | -0.78 | -1.10 | -0.59 | -1.18 | -0.78 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.18

- Top 1% of name-days: 36% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.14% against 0.32%).
- Against the market: long side 2.05% a year (Sharpe 0.82), short side -1.71% (Sharpe -0.67; positive = its names lagged the market); long share 610%. Raw: long 9.90%, short -9.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.41% | 0.36 | 0.27 |
| mid | -38% | -0.12% | -0.10 | 0.32 |
| high | 9% | 0.03% | 0.03 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.090% | 28.2% | 2434 |
| ROKU@2017-09-28 | ROKU | 0.089% | 28.1% | 819 |
| DXCM@2005-04-14 | DXCM | -0.086% | -26.8% | 2517 |
| INCY@2004-01-02 | INCY | -0.086% | -26.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.084% | 26.2% | 989 |
| PCYC@2004-01-02 |  | -0.082% | -25.6% | 857 |
| PANL@2004-01-02 | OLED | 0.080% | 25.0% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.077% | 24.2% | 1948 |
| AAOI@2013-09-26 | AAOI | -0.077% | -24.1% | 1553 |
| AXL@2004-01-02 | AXL | -0.075% | -23.6% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00434 | 120.1% | 0.5208% | 16.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00249 | 199.7% | 0.4978% | 15.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00278 | 170.8% | 0.4744% | 14.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00388 | 95.1% | -0.3684% | -11.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00280 | 130.4% | 0.3649% | 11.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00204 | 171.6% | -0.3493% | -11.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00198 | 172.2% | 0.3410% | 10.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00374 | 87.7% | -0.3282% | -10.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00194 | 168.1% | -0.3254% | -10.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00281 | 99.8% | -0.2803% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 172% of the gross P&L (12% of the absolute contributions); top 10 names: 197%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.05% against 0.23%).
- Against the market: long side 1.77% a year (Sharpe 0.71), short side -1.53% (Sharpe -0.61; positive = its names lagged the market); long share 744%. Raw: long 9.63%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.29% | 0.26 | 0.27 |
| mid | -93% | -0.21% | -0.18 | 0.33 |
| high | 63% | 0.14% | 0.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.092% | 40.7% | 1963 |
| SPR@2006-11-21 | SPR | -0.089% | -39.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.088% | 39.0% | 2328 |
| DXCM@2005-04-14 | DXCM | -0.085% | -37.4% | 2517 |
| ITMN@2004-01-02 |  | 0.079% | 34.9% | 691 |
| PANL@2004-01-02 | OLED | 0.078% | 34.4% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.076% | 33.6% | 1948 |
| ARWR@2004-09-03 | ARWR | 0.074% | 32.7% | 1338 |
| EXAS@2004-01-02 | EXAS | 0.067% | 29.5% | 2511 |
| PTCT@2013-06-20 | PTCT | 0.066% | 29.1% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00235 | 295.4% | 0.6945% | 30.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00304 | 168.1% | -0.5116% | -22.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00184 | 230.9% | -0.4257% | -18.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00219 | 193.5% | 0.4229% | 18.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00236 | 170.8% | 0.4033% | 17.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00314 | 120.1% | 0.3773% | 16.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3756% | 16.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00280 | 130.4% | 0.3649% | 16.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00246 | 130.0% | 0.3200% | 14.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00254 | 119.6% | 0.3037% | 13.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.10 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **47,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
