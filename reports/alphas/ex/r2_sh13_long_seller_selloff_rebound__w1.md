# r2_sh13_long_seller_selloff_rebound__w1

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 1 session (catalogue window).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 15% / 6% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.13 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 10.7% |
| cost-model cost a year | 4.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.89 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.50 |
| residual Sharpe after momentum and reversal | 0.85 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.98 |
| rank IC x 100 | -0.14 | 0.04 |
| IC t-stat | -1.10 | 0.31 |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.71 |
| Sharpe, gross, best-net half-life | 0.59 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.23 |
| best-net half-life | 60 | 40 |
| style R² | 0.38 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **0.85** | 0.04 | 0.44 | 0.62 |
| unsmoothed (h0) | 0.86 | 0.46 | 0.03 | 0.36 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.24 | 0.12 | -0.07 | -0.00 | 0.23 | -0.24 | -0.50 | -0.06 | -0.11 | 0.08 | 0.20 | 0.13 | 0.15 | 0.00 | 0.38 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.03 | 0.86 | -13.87% | 15.59% | 123.7% |
| 2 | -2.13 | 1.17 | -4.44% | 6.62% | 52.6% |
| 5 | -1.07 | 1.09 | -2.10% | 3.99% | 31.7% |
| 10 | -0.56 | 1.01 | -1.09% | 2.78% | 22.0% |
| 20 | -0.31 | 0.87 | -0.59% | 2.02% | 16.0% |
| 40 | -0.19 | 0.71 | -0.38% | 1.54% | 12.2% |
| 60 | -0.19 | 0.59 | -0.39% | 1.34% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.08 | -0.18 | -0.29 | -0.20 | 0.01 | -0.04 | -0.13 | -0.11 | -0.04 | 0.01 | -0.14 | -0.11 | -0.05 | 0.04 | 0.05 | 0.11 | -0.17 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 2.96 | -2.67 | 2.62 | -7.34 | 1.74 | 0.84 |
| 2013 | -0.13 | 2.65 | -3.57 | 1.55 | -9.91 | -0.40 | -1.81 |
| 2014 | -0.45 | 0.41 | -3.48 | -0.89 | -9.87 | -0.29 | -1.17 |
| 2015 | 0.67 | 0.98 | -3.17 | 1.81 | -6.42 | -1.78 | -2.44 |
| 2016 | -0.20 | 0.54 | -3.75 | 0.98 | -7.33 | 2.05 | 1.08 |
| 2017 | -0.20 | 2.50 | -3.38 | 1.92 | -8.20 | 1.54 | 0.34 |
| 2018 | -0.47 | 1.72 | -2.81 | 1.46 | -8.22 | -0.06 | -1.05 |
| 2019 | -1.18 | -0.64 | -5.07 | -1.12 | -10.48 | 2.35 | 1.12 |
| 2020 | 0.67 | 2.17 | 0.57 | 1.50 | -1.87 | 1.11 | 0.65 |
| 2021 | 0.24 | 0.27 | -2.25 | -0.33 | -6.00 | 0.73 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 131% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 2.53% against 2.44%).
- Against the market: long side 1.85% a year (Sharpe 1.04), short side 0.58% (Sharpe 0.80; positive = its names lagged the market); long share 76%. Raw: long 9.73%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.09 | 0.33 |
| mid | 51% | 1.23% | 1.24 | 0.33 |
| high | 46% | 1.13% | 1.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.049% | 2.0% | 2432 |
| SLCA@2012-02-01 | SLCA | 0.039% | 1.6% | 1738 |
| EQT@2004-01-02 | EQT | 0.038% | 1.5% | 2517 |
| STRP@2013-08-01 |  | -0.033% | -1.3% | 564 |
| MAT@2004-01-02 | MAT | 0.032% | 1.3% | 2517 |
| BTE@2006-03-27 | BTE | -0.030% | -1.2% | 982 |
| CVNA@2017-04-28 | CVNA | 0.030% | 1.2% | 902 |
| RUBI@2014-04-02 | MGNI | 0.030% | 1.2% | 942 |
| VVI@2004-01-02 | VVI | -0.029% | -1.2% | 2517 |
| MTZ@2004-01-02 | MTZ | 0.029% | 1.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00500 | -54.0% | -0.2699% | -1.1% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00433 | 59.8% | 0.2590% | 1.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00251 | 77.5% | 0.1944% | 0.8% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00293 | -65.9% | -0.1931% | -0.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00404 | 45.9% | 0.1854% | 0.8% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00212 | 86.9% | 0.1838% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00131 | 140.1% | 0.1832% | 0.8% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00349 | 52.3% | 0.1826% | 0.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00248 | 73.1% | 0.1816% | 0.7% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00303 | 58.0% | 0.1762% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 184% of the gross P&L (19% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.97% against 1.97%).
- Against the market: long side 1.29% a year (Sharpe 0.57), short side 0.68% (Sharpe 0.67; positive = its names lagged the market); long share 65%. Raw: long 9.17%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.14% | -0.13 | 0.33 |
| mid | 61% | 1.21% | 1.02 | 0.34 |
| high | 46% | 0.91% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCK@2006-06-29 | TECK | 0.053% | 2.7% | 2432 |
| EQT@2004-01-02 | EQT | 0.042% | 2.1% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.039% | 2.0% | 2516 |
| OSTK@2004-01-02 | OSTK | -0.037% | -1.9% | 2173 |
| KPTI@2013-11-06 | KPTI | -0.037% | -1.9% | 1696 |
| ACHC@2011-11-01 | ACHC | 0.035% | 1.8% | 2265 |
| VPRT@2005-09-30 | CMPR | 0.034% | 1.7% | 2516 |
| MAT@2004-01-02 | MAT | 0.034% | 1.7% | 2517 |
| VRAY@2016-03-31 | VRAY | -0.034% | -1.7% | 271 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00365 | 86.9% | 0.3169% | 1.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00508 | 57.0% | 0.2894% | 1.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00328 | 77.5% | 0.2545% | 1.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00467 | -54.0% | -0.2522% | -1.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00344 | 72.7% | 0.2497% | 1.3% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00361 | -65.9% | -0.2380% | -1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00271 | -81.2% | -0.2198% | -1.1% | yes |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00296 | 73.1% | 0.2164% | 1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00256 | 84.4% | 0.2161% | 1.1% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00330 | 62.4% | 0.2057% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.04 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **41,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
