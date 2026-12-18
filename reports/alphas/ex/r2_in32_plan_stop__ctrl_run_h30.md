# r2_in32_plan_stop__ctrl_run_h30

IN32 control: plan runners (officers and directors with 10b5-1 flagged sales in at least 4 of the 5 months before m, as known at D = the 8th session of month m + 1) on the roster who did NOT stop (a sale with a trade date in m known by D); x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 30).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 20% / 51% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0041 / -1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.93% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.30 |
| residual Sharpe after momentum and reversal | 0.52 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.41 |
| rank IC x 100 | 0.11 | -0.01 |
| IC t-stat | 0.83 | -0.14 |
| P&L t-stat, gross, unsmoothed | 1.56 | 0.96 |
| Sharpe, gross, best-net half-life | 0.64 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.52** | 0.37 | -0.00 | 0.33 |
| unsmoothed (h0) | 0.51 | 0.36 | 0.40 | -0.00 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.24 | 0.04 | -0.03 | 0.09 | 0.52 | -0.01 | 0.51 | 0.00 | -0.42 | -0.41 | -0.38 | -0.38 | 0.40 | 0.56 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.51 | 0.81% | 0.47% | 3.7% |
| 2 | 0.30 | 0.51 | 0.88% | 0.39% | 3.1% |
| 5 | 0.32 | 0.52 | 0.95% | 0.35% | 2.8% |
| 10 | 0.34 | 0.54 | 1.02% | 0.32% | 2.6% |
| 20 | 0.38 | 0.58 | 1.13% | 0.31% | 2.4% |
| 40 | 0.43 | 0.62 | 1.27% | 0.30% | 2.4% |
| 60 | 0.46 | 0.64 | 1.33% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.07 | 0.08 | 0.07 | 0.08 | 0.08 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | -0.56 | -0.83 | 0.05 | -0.30 | -0.56 | -0.83 |
| 2013 | -0.03 | 1.77 | 1.46 | 0.78 | 0.37 | 1.77 | 1.46 |
| 2014 | 0.26 | 0.92 | 0.70 | 0.63 | 0.32 | 0.92 | 0.70 |
| 2015 | 0.12 | 1.14 | 0.90 | 1.15 | 0.85 | 1.14 | 0.90 |
| 2016 | 0.25 | -1.63 | -1.81 | -1.77 | -1.99 | -1.63 | -1.81 |
| 2017 | -0.42 | 1.07 | 0.83 | 0.96 | 0.62 | 1.07 | 0.83 |
| 2018 | -0.09 | 2.11 | 1.92 | 2.09 | 1.84 | 2.11 | 1.92 |
| 2019 | -0.54 | -0.25 | -0.43 | -0.60 | -0.83 | -0.25 | -0.43 |
| 2020 | -0.01 | 2.22 | 2.08 | 2.27 | 2.10 | 2.22 | 2.08 |
| 2021 | 1.08 | -0.24 | -0.39 | -0.43 | -0.62 | -0.24 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 73% of the gross P&L (20% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.02% against 1.87%).
- Against the market: long side 1.93% a year (Sharpe 0.49), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 9.78%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.39% | 0.38 | 0.26 |
| mid | 17% | 0.32% | 0.25 | 0.33 |
| high | 62% | 1.16% | 0.62 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.139% | 7.4% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.100% | 5.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.095% | 5.0% | 2517 |
| EW@2004-01-02 | EW | 0.093% | 5.0% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.090% | 4.8% | 2517 |
| TTD@2016-09-21 | TTD | 0.090% | 4.8% | 1070 |
| TSLA@2010-06-29 | TSLA | 0.090% | 4.8% | 2517 |
| CRM@2004-06-23 | CRM | 0.089% | 4.8% | 2517 |
| NOW@2012-06-29 | NOW | 0.089% | 4.7% | 2142 |
| HUBS@2014-10-09 | HUBS | 0.087% | 4.6% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00306 | 281.1% | 0.8594% | 4.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00414 | 114.4% | 0.4737% | 2.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00358 | 110.5% | 0.3957% | 2.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00421 | -86.4% | -0.3638% | -1.9% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2871% | -1.5% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00373 | -65.9% | -0.2459% | -1.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00312 | 72.4% | 0.2260% | 1.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00261 | -85.4% | -0.2223% | -1.2% | yes |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00449 | -48.6% | -0.2179% | -1.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00331 | 65.4% | 0.2168% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 97% of the gross P&L (21% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.67% against 1.54%).
- Against the market: long side 1.62% a year (Sharpe 0.39), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 105%. Raw: long 9.47%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.13% | 0.13 | 0.26 |
| mid | 17% | 0.25% | 0.19 | 0.33 |
| high | 75% | 1.15% | 0.61 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.130% | 8.5% | 2517 |
| BAS@2005-12-09 | BAS | -0.098% | -6.4% | 1383 |
| CIEN@2004-01-02 | CIEN | 0.092% | 6.0% | 2517 |
| EW@2004-01-02 | EW | 0.091% | 5.9% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.091% | 5.9% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.089% | 5.8% | 1574 |
| NFLX@2004-01-02 | NFLX | 0.086% | 5.6% | 2517 |
| TTD@2016-09-21 | TTD | 0.086% | 5.6% | 1070 |
| RNG@2013-09-27 | RNG | 0.085% | 5.5% | 1616 |
| FIVN@2014-04-04 | FIVN | 0.085% | 5.5% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00273 | 281.1% | 0.7670% | 5.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00479 | 114.4% | 0.5474% | 3.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00354 | 110.5% | 0.3910% | 2.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00373 | -86.4% | -0.3221% | -2.1% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00332 | -85.4% | -0.2830% | -1.8% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00327 | 81.6% | 0.2669% | 1.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00343 | 69.2% | 0.2374% | 1.5% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00298 | -78.8% | -0.2352% | -1.5% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00360 | 65.4% | 0.2352% | 1.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00283 | -81.4% | -0.2306% | -1.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.20 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **70,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
