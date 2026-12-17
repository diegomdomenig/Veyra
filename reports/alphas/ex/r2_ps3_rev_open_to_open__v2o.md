# r2_ps3_rev_open_to_open__v2o

Minus the residual move from the VWAP of t-1 to the open of t (cvx of t-1 plus today's gap) over sigma: late-day pressure and the gap.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.13** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.19 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.46 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 13.9% |
| cost-model cost a year | 5.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.35 |
| residual Sharpe after momentum and reversal | 0.97 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.79 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 2.92 | 2.17 |
| P&L t-stat, gross, unsmoothed | 2.73 | 1.25 |
| Sharpe, gross, best-net half-life | 0.16 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.13 | **0.97** | -0.08 | 0.58 | 0.61 |
| unsmoothed (h0) | 0.96 | 0.73 | -0.01 | 0.26 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.25 | -0.06 | -0.07 | 0.04 | 0.10 | -0.73 | -0.28 | -0.38 | -0.26 | 0.29 | 0.38 | 0.30 | 0.17 | -0.28 | 0.73 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.17 | 0.96 | -14.82% | 16.88% | 134.0% |
| 2 | -2.46 | 1.13 | -6.91% | 9.85% | 78.2% |
| 5 | -1.36 | 0.98 | -3.91% | 6.47% | 51.4% |
| 10 | -0.82 | 0.79 | -2.42% | 4.52% | 35.9% |
| 20 | -0.54 | 0.53 | -1.69% | 3.10% | 24.6% |
| 40 | -0.42 | 0.28 | -1.44% | 2.14% | 17.0% |
| 60 | -0.40 | 0.16 | -1.43% | 1.76% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.10 | 0.11 | -0.05 | -0.13 | 0.02 | -0.19 | 0.00 | -0.14 | -0.05 | -0.02 | -0.02 | 0.14 | 0.04 | -0.16 | -0.10 | -0.13 | 0.04 | -0.04 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.31 | -5.18 | 0.60 | -11.40 | 1.55 | 0.73 |
| 2013 | 0.25 | 0.84 | -6.68 | 0.92 | -13.38 | 0.21 | -0.82 |
| 2014 | 0.30 | 0.15 | -4.88 | -0.32 | -10.45 | 0.06 | -0.86 |
| 2015 | 0.77 | 1.35 | -3.10 | 1.50 | -7.14 | -1.01 | -1.47 |
| 2016 | 0.34 | 1.53 | -3.41 | 1.58 | -6.76 | 1.77 | 0.99 |
| 2017 | 0.81 | 0.57 | -5.13 | 1.81 | -9.35 | -0.07 | -0.81 |
| 2018 | 0.37 | 1.31 | -4.33 | 1.40 | -9.28 | 0.41 | -0.34 |
| 2019 | -0.54 | -0.53 | -5.81 | -1.28 | -10.97 | 0.97 | 0.27 |
| 2020 | 0.82 | 2.92 | 1.27 | 2.13 | -1.34 | -0.19 | -0.51 |
| 2021 | -0.14 | 0.49 | -2.53 | 0.70 | -4.75 | -0.38 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.13

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 3.25% against 3.19%).
- Against the market: long side 1.47% a year (Sharpe 0.96), short side 1.72% (Sharpe 1.21; positive = its names lagged the market); long share 46%. Raw: long 9.31%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.80% | 0.72 | 0.34 |
| mid | 39% | 1.25% | 0.99 | 0.33 |
| high | 36% | 1.14% | 0.88 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.039% | 1.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.037% | -1.2% | 2328 |
| RETA@2016-05-26 | RETA | -0.036% | -1.1% | 838 |
| AIMT@2015-08-06 |  | 0.030% | 0.9% | 936 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| LCI@2004-01-02 | LCI | 0.030% | 0.9% | 1639 |
| IPOA@2017-09-29 | SPCE | -0.030% | -0.9% | 545 |
| CRZO@2004-01-02 |  | 0.027% | 0.8% | 2012 |
| OMER@2009-10-08 | OMER | -0.026% | -0.8% | 1742 |
| MUR@2004-01-02 | MUR | 0.026% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00214 | 171.6% | 0.3677% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00161 | 199.7% | -0.3212% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00274 | 95.2% | -0.2610% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00152 | 103.9% | -0.1576% | -0.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00366 | -41.2% | 0.1510% | 0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00169 | 84.4% | 0.1426% | 0.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00168 | -84.5% | 0.1421% | 0.4% | yes |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00190 | -73.9% | 0.1402% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1358% | 0.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00232 | 57.0% | -0.1323% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.29% against 2.32%).
- Against the market: long side 0.83% a year (Sharpe 0.63), short side 1.48% (Sharpe 1.20; positive = its names lagged the market); long share 36%. Raw: long 8.69%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.47% | 0.46 | 0.34 |
| mid | 47% | 1.09% | 0.93 | 0.33 |
| high | 33% | 0.76% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.039% | 1.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.035% | 1.5% | 669 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.2% | 2012 |
| AERI@2013-10-25 | AERI | -0.026% | -1.1% | 1700 |
| LCI@2004-01-02 | LCI | 0.026% | 1.1% | 1639 |
| IRBT@2005-11-09 | IRBT | 0.025% | 1.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.025% | 1.1% | 2331 |
| SKX@2004-01-02 | SKX | -0.024% | -1.1% | 2517 |
| CVM@2004-01-02 | CVM | 0.024% | 1.0% | 464 |
| DLPH@2011-11-17 |  | -0.024% | -1.0% | 1955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00107 | 281.1% | -0.2999% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00223 | 95.2% | -0.2122% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00102 | 168.1% | 0.1714% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00097 | 171.6% | 0.1667% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00086 | 188.8% | 0.1632% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00149 | 103.9% | -0.1553% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1453% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 130.4% | -0.1450% | -0.6% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00229 | 59.8% | -0.1369% | -0.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00208 | 57.0% | 0.1184% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.33 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
