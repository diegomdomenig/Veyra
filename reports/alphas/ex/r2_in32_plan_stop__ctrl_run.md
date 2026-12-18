# r2_in32_plan_stop__ctrl_run

IN32 control: plan runners (officers and directors with 10b5-1 flagged sales in at least 4 of the 5 months before m, as known at D = the 8th session of month m + 1) on the roster who did NOT stop (a sale with a trade date in m known by D); x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 19% / 49% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.30 |
| residual Sharpe after momentum and reversal | 0.54 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.43 |
| rank IC x 100 | 0.08 | -0.06 |
| IC t-stat | 0.67 | -0.64 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.94 |
| Sharpe, gross, best-net half-life | 0.66 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.54** | 0.35 | 0.00 | 0.32 |
| unsmoothed (h0) | 0.51 | 0.36 | 0.38 | -0.00 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.24 | 0.04 | -0.02 | 0.09 | 0.51 | -0.02 | 0.51 | -0.00 | -0.42 | -0.41 | -0.39 | -0.39 | 0.41 | 0.57 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.51 | 0.79% | 0.42% | 3.3% |
| 2 | 0.31 | 0.52 | 0.88% | 0.35% | 2.7% |
| 5 | 0.33 | 0.54 | 0.94% | 0.32% | 2.5% |
| 10 | 0.36 | 0.56 | 1.02% | 0.31% | 2.4% |
| 20 | 0.40 | 0.59 | 1.12% | 0.30% | 2.4% |
| 40 | 0.44 | 0.64 | 1.25% | 0.29% | 2.3% |
| 60 | 0.47 | 0.66 | 1.31% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.08 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.56 | -0.84 | -0.44 | -0.78 | -0.56 | -0.84 |
| 2013 | -0.12 | 1.65 | 1.34 | 0.88 | 0.48 | 1.65 | 1.34 |
| 2014 | 0.30 | 1.18 | 0.94 | 1.04 | 0.74 | 1.18 | 0.94 |
| 2015 | 0.16 | 1.14 | 0.89 | 1.46 | 1.16 | 1.14 | 0.89 |
| 2016 | 0.09 | -1.63 | -1.82 | -1.69 | -1.92 | -1.63 | -1.82 |
| 2017 | -0.36 | 1.16 | 0.92 | 0.63 | 0.31 | 1.16 | 0.92 |
| 2018 | -0.08 | 2.17 | 1.98 | 1.97 | 1.74 | 2.17 | 1.98 |
| 2019 | -0.56 | -0.27 | -0.46 | -0.73 | -0.95 | -0.27 | -0.46 |
| 2020 | 0.05 | 2.28 | 2.14 | 2.42 | 2.25 | 2.28 | 2.14 |
| 2021 | 0.98 | -0.37 | -0.52 | -0.49 | -0.68 | -0.37 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: 66% of the gross P&L (19% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.02% against 1.85%).
- Against the market: long side 1.88% a year (Sharpe 0.50), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.73%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.41% | 0.41 | 0.27 |
| mid | 18% | 0.32% | 0.27 | 0.33 |
| high | 60% | 1.11% | 0.62 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.128% | 6.9% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.107% | 5.8% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.091% | 4.9% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.089% | 4.8% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.088% | 4.8% | 2517 |
| TTD@2016-09-21 | TTD | 0.084% | 4.5% | 1070 |
| EW@2004-01-02 | EW | 0.082% | 4.4% | 2517 |
| W@2014-10-02 | W | 0.081% | 4.4% | 1574 |
| SNX@2004-01-02 | SNX | 0.080% | 4.3% | 2517 |
| CRM@2004-06-23 | CRM | 0.078% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00271 | 281.1% | 0.7616% | 4.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00357 | 114.4% | 0.4077% | 2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00305 | 110.5% | 0.3369% | 1.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00369 | -86.4% | -0.3184% | -1.7% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2894% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00110 | 199.7% | -0.2205% | -1.2% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00327 | -65.9% | -0.2156% | -1.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00233 | 92.4% | 0.2150% | 1.2% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00276 | 72.4% | 0.2001% | 1.1% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00374 | 52.1% | 0.1950% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 95% of the gross P&L (20% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.61% against 1.46%).
- Against the market: long side 1.63% a year (Sharpe 0.42), short side -0.16% (Sharpe -0.09; positive = its names lagged the market); long share 111%. Raw: long 9.48%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.12% | 0.12 | 0.26 |
| mid | 17% | 0.24% | 0.19 | 0.33 |
| high | 75% | 1.09% | 0.62 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.123% | 8.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.095% | 6.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.093% | 6.4% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.080% | 5.5% | 2517 |
| EW@2004-01-02 | EW | 0.078% | 5.4% | 2517 |
| TTD@2016-09-21 | TTD | 0.077% | 5.3% | 1070 |
| MPWR@2004-11-19 | MPWR | 0.075% | 5.1% | 2517 |
| BURL@2013-10-02 | BURL | 0.075% | 5.1% | 1826 |
| FB@2012-05-18 | FB | 0.072% | 4.9% | 2162 |
| HUBS@2014-10-09 | HUBS | 0.072% | 4.9% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00250 | 281.1% | 0.7036% | 4.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00414 | 114.4% | 0.4731% | 3.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00287 | 110.5% | 0.3167% | 2.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00342 | -86.4% | -0.2955% | -2.0% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00311 | -85.4% | -0.2657% | -1.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2440% | -1.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00334 | 69.2% | 0.2312% | 1.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00272 | -78.8% | -0.2144% | -1.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00258 | 81.6% | 0.2105% | 1.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00288 | 72.9% | 0.2099% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.16 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **70,345**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
