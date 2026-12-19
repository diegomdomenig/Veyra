# r2_fq90_profit_threshold_cross__fcf_h84

Free-cash-flow crossing, decay h = 84 sessions (held 252).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -207% / 33% / 73% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.10 |
| residual Sharpe after momentum and reversal | 0.08 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.06 |
| rank IC x 100 | 0.29 | 0.26 |
| IC t-stat | 2.00 | 2.17 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.33 |
| Sharpe, gross, best-net half-life | 0.28 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.25 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.08** | 0.23 | 0.05 | 0.17 |
| unsmoothed (h0) | 0.28 | 0.08 | 0.23 | 0.05 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.24 | -0.03 | -0.05 | 0.11 | 0.38 | -0.08 | 0.17 | -0.00 | -0.17 | -0.21 | -0.14 | -0.22 | 0.32 | 0.25 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.28 | 0.04% | 0.44% | 3.5% |
| 2 | -0.06 | 0.18 | -0.16% | 0.38% | 3.0% |
| 5 | -0.12 | 0.12 | -0.30% | 0.36% | 2.8% |
| 10 | -0.16 | 0.07 | -0.41% | 0.34% | 2.7% |
| 20 | -0.19 | 0.04 | -0.48% | 0.33% | 2.6% |
| 40 | -0.17 | 0.06 | -0.41% | 0.31% | 2.5% |
| 60 | -0.14 | 0.09 | -0.33% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.26 | 0.26 | 0.25 | 0.25 | 0.24 | 0.23 | 0.21 | 0.20 | 0.20 | 0.19 | 0.15 | 0.17 | 0.17 | 0.16 | 0.15 | 0.13 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.17 | 0.89 | 1.17 | 0.89 | 1.17 | 0.89 |
| 2013 | -0.05 | 1.95 | 1.62 | 1.95 | 1.62 | 1.95 | 1.62 |
| 2014 | -0.16 | 1.64 | 1.30 | 1.64 | 1.30 | 1.64 | 1.30 |
| 2015 | 0.45 | -0.40 | -0.66 | -0.40 | -0.66 | -0.40 | -0.66 |
| 2016 | 0.68 | -1.48 | -1.76 | -1.48 | -1.76 | -1.48 | -1.76 |
| 2017 | 0.12 | 0.66 | 0.36 | 0.66 | 0.36 | 0.66 | 0.36 |
| 2018 | 0.02 | 0.74 | 0.46 | 0.74 | 0.46 | 0.74 | 0.46 |
| 2019 | 0.17 | 0.30 | 0.04 | 0.30 | 0.04 | 0.30 | 0.04 |
| 2020 | 0.08 | -0.43 | -0.64 | -0.43 | -0.64 | -0.43 | -0.64 |
| 2021 | 1.56 | 0.05 | -0.21 | 0.05 | -0.21 | 0.05 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -207% of the gross P&L (33% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.61% against 0.72%).
- Against the market: long side 0.30% a year (Sharpe 0.17), short side 0.43% (Sharpe 0.17; positive = its names lagged the market); long share 41%. Raw: long 7.53%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.21% | 0.13 | 0.36 |
| mid | 46% | 0.33% | 0.21 | 0.33 |
| high | 25% | 0.18% | 0.12 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.165% | 23.0% | 111 |
| FSLR@2006-11-17 | FSLR | 0.165% | 23.0% | 2481 |
| CRC@2014-12-01 | CRC | -0.141% | -19.5% | 943 |
| VRTX@2004-01-02 | VRTX | 0.124% | 17.2% | 2481 |
| GPAC@2015-10-29 | PRPL | 0.113% | 15.7% | 442 |
| BLNK@2018-02-14 | BLNK | 0.100% | 13.9% | 336 |
| ENTA@2013-03-21 | ENTA | -0.097% | -13.5% | 1953 |
| ISIS@2004-01-02 | IONS | 0.095% | 13.2% | 2481 |
| VSTO@2015-02-10 | VSTO | -0.094% | -13.1% | 1491 |
| RUBI@2014-04-02 | MGNI | 0.091% | 12.6% | 944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01981 | 55.4% | 1.0964% | 15.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00543 | 81.1% | -0.4399% | -6.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00606 | -72.3% | 0.4379% | 6.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00602 | -68.0% | -0.4091% | -5.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00544 | 65.0% | 0.3532% | 4.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00500 | 66.3% | 0.3319% | 4.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00378 | -87.3% | 0.3300% | 4.6% | yes |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00547 | 58.6% | -0.3203% | -4.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00465 | -67.2% | 0.3124% | 4.3% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00510 | 59.8% | -0.3051% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.41 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **91,387**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
