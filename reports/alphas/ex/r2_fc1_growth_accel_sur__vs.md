# r2_fc1_growth_accel_sur__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 10% / 4% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.49 |
| residual Sharpe after momentum and reversal | 0.71 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.50 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 4.48 | 4.21 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.43 |
| Sharpe, gross, best-net half-life | 0.61 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.71** | 0.11 | -0.02 | 0.20 |
| unsmoothed (h0) | 0.74 | 0.71 | 0.11 | -0.02 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.13 | 0.04 | 0.00 | -0.00 | -0.08 | 0.59 | -0.01 | 0.08 | 0.18 | -0.19 | -0.19 | -0.12 | -0.08 | 0.18 | 0.42 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.74 | -0.41% | 1.02% | 8.1% |
| 2 | -0.44 | 0.38 | -0.53% | 0.73% | 5.8% |
| 5 | -0.38 | 0.28 | -0.51% | 0.63% | 5.0% |
| 10 | -0.23 | 0.34 | -0.32% | 0.54% | 4.3% |
| 20 | -0.04 | 0.47 | -0.06% | 0.49% | 3.9% |
| 40 | 0.13 | 0.58 | 0.20% | 0.45% | 3.6% |
| 60 | 0.18 | 0.61 | 0.30% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.31 | 0.30 | 0.30 | 0.29 | 0.31 | 0.30 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.28 | 0.27 | 0.28 | 0.28 | 0.26 | 0.28 | 0.30 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.50 | -0.75 | 0.50 | -0.75 | 2.26 | 1.70 |
| 2013 | 0.47 | 1.78 | 0.12 | 1.78 | 0.12 | 1.03 | 0.31 |
| 2014 | 0.27 | 1.40 | -0.40 | 1.40 | -0.40 | 2.09 | 1.40 |
| 2015 | 0.47 | 1.95 | 0.71 | 1.95 | 0.71 | 1.75 | 1.29 |
| 2016 | 0.36 | -0.03 | -1.43 | -0.03 | -1.43 | -0.83 | -1.35 |
| 2017 | 0.22 | 1.29 | -0.21 | 1.29 | -0.21 | 1.23 | 0.63 |
| 2018 | 0.52 | 1.49 | 0.21 | 1.49 | 0.21 | -0.46 | -1.01 |
| 2019 | 0.23 | 0.56 | -0.64 | 0.56 | -0.64 | -0.25 | -0.68 |
| 2020 | 0.12 | -0.44 | -1.08 | -0.44 | -1.08 | -0.52 | -0.76 |
| 2021 | 0.64 | 1.26 | 0.33 | 1.26 | 0.33 | 2.21 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: -13% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.85% against 0.86%).
- Against the market: long side 0.97% a year (Sharpe 0.62), short side -0.10% (Sharpe -0.07; positive = its names lagged the market); long share 111%. Raw: long 8.83%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.37% | 0.66 | 0.28 |
| mid | 45% | 0.38% | 0.67 | 0.33 |
| high | 12% | 0.11% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DALw@2007-04-26 | DAL | -0.027% | -3.1% | 2402 |
| AIR@2004-01-02 | AIR | -0.026% | -3.0% | 2280 |
| CBI@2004-01-02 |  | 0.022% | 2.6% | 1415 |
| AIG@2004-01-02 | AIG | 0.022% | 2.6% | 2340 |
| PLXS@2004-01-02 | PLXS | -0.022% | -2.6% | 2366 |
| SIG@2004-11-16 | SIG | 0.022% | 2.6% | 2267 |
| OSUR@2004-01-02 | OSUR | 0.022% | 2.5% | 1217 |
| AGO@2004-04-23 | AGO | 0.021% | 2.4% | 2300 |
| FDX@2004-01-02 | FDX | 0.021% | 2.4% | 2390 |
| W@2014-10-02 | W | -0.020% | -2.4% | 1353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00148 | 98.0% | 0.1452% | 1.7% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00243 | 51.2% | 0.1246% | 1.4% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.00229 | 44.0% | -0.1007% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00060 | 151.2% | 0.0900% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00078 | 114.4% | 0.0893% | 1.0% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00160 | 55.5% | 0.0885% | 1.0% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.00230 | 38.3% | -0.0883% | -1.0% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | -0.00201 | -42.9% | 0.0863% | 1.0% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | -0.00208 | 38.8% | -0.0808% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00083 | 95.1% | -0.0785% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.36 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **57,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
