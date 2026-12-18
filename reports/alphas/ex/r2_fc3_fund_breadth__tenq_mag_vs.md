# r2_fc3_fund_breadth__tenq_mag_vs

__tenq_mag sized by inverse volatility.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 7.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 7.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.75 |
| residual Sharpe after momentum and reversal | 0.84 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.75 |
| rank IC x 100 | 0.64 | 0.63 |
| IC t-stat | 7.40 | 6.86 |
| P&L t-stat, gross, unsmoothed | 2.81 | 2.40 |
| Sharpe, gross, best-net half-life | 0.80 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.84** | 0.21 | -0.00 | 0.39 |
| unsmoothed (h0) | 0.89 | 0.84 | 0.21 | -0.00 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.18 | 0.09 | -0.00 | 0.01 | -0.02 | 0.56 | -0.07 | 0.16 | 0.16 | -0.28 | -0.29 | -0.11 | -0.19 | 0.40 | 0.46 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.89 | 0.47% | 0.62% | 4.9% |
| 2 | 0.16 | 0.66 | 0.25% | 0.53% | 4.2% |
| 5 | 0.13 | 0.60 | 0.20% | 0.50% | 3.9% |
| 10 | 0.16 | 0.61 | 0.26% | 0.47% | 3.7% |
| 20 | 0.27 | 0.69 | 0.43% | 0.43% | 3.4% |
| 40 | 0.37 | 0.77 | 0.60% | 0.39% | 3.1% |
| 60 | 0.42 | 0.80 | 0.68% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.57 | 0.54 | 0.53 | 0.53 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.49 | 0.51 | 0.50 | 0.50 | 0.49 | 0.50 | 0.50 | 0.48 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 2.56 | 1.75 | 2.56 | 1.75 | 2.09 | 1.56 |
| 2013 | 0.44 | 1.60 | 0.59 | 1.60 | 0.59 | 0.82 | 0.22 |
| 2014 | 0.73 | 1.57 | 0.66 | 1.57 | 0.66 | 1.55 | 0.93 |
| 2015 | 0.91 | 1.33 | 0.62 | 1.33 | 0.62 | 1.52 | 1.06 |
| 2016 | 0.45 | -0.71 | -1.36 | -0.71 | -1.36 | -0.95 | -1.37 |
| 2017 | 1.29 | 2.76 | 2.09 | 2.76 | 2.09 | 2.16 | 1.78 |
| 2018 | 0.96 | 2.56 | 1.89 | 2.56 | 1.89 | 2.20 | 1.79 |
| 2019 | -0.16 | -0.49 | -1.24 | -0.49 | -1.24 | -1.67 | -2.15 |
| 2020 | 0.06 | -0.98 | -1.30 | -0.98 | -1.30 | -0.66 | -0.90 |
| 2021 | 0.89 | 2.67 | 2.09 | 2.67 | 2.09 | 2.77 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -49% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.34% against 1.34%).
- Against the market: long side 1.00% a year (Sharpe 0.66), short side 0.33% (Sharpe 0.29; positive = its names lagged the market); long share 75%. Raw: long 8.87%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.17% | 0.24 | 0.31 |
| mid | 51% | 0.68% | 1.01 | 0.33 |
| high | 37% | 0.49% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | -0.032% | -2.4% | 2517 |
| PJC@2004-01-02 | PIPR | 0.030% | 2.2% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.029% | -2.1% | 2517 |
| IBKR@2007-05-04 | IBKR | -0.027% | -2.0% | 2517 |
| BW@2004-01-02 | MTRN | -0.026% | -1.9% | 2407 |
| CRVL@2004-01-02 | CRVL | 0.025% | 1.9% | 2406 |
| TRIP@2011-12-21 | TRIP | -0.024% | -1.8% | 2234 |
| PPC@2009-12-29 | PPC | 0.023% | 1.7% | 2333 |
| RTN@2004-01-02 |  | -0.023% | -1.7% | 2096 |
| LPSN@2004-01-02 | LPSN | -0.023% | -1.7% | 2404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00086 | 130.0% | 0.1117% | 0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00159 | 62.9% | 0.0998% | 0.7% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00217 | 42.1% | -0.0915% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00071 | 120.1% | 0.0848% | 0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00048 | 172.2% | 0.0833% | 0.6% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00162 | 51.2% | 0.0831% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00083 | 95.1% | -0.0791% | -0.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00118 | -62.8% | 0.0743% | 0.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00134 | 55.4% | 0.0742% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00081 | 89.7% | -0.0723% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.71 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **22,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
