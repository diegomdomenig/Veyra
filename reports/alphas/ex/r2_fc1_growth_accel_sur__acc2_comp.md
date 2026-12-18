# r2_fc1_growth_accel_sur__acc2_comp

Mean of the centred ranks of the two-quarter accelerations of revenue, gross profit, operating income and cash flow (each held 60 sessions; FC1 d with g - g[2]).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.39 |
| IC t-stat (Newey-West, 10 lags) | 7.12 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 7.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.71 |
| residual Sharpe after momentum and reversal | 0.89 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.75 |
| rank IC x 100 | 0.54 | 0.58 |
| IC t-stat | 7.12 | 6.59 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.26 |
| Sharpe, gross, best-net half-life | 0.65 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.89** | 0.21 | -0.03 | 0.35 |
| unsmoothed (h0) | 0.88 | 0.89 | 0.21 | -0.03 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.02 | -0.01 | -0.01 | -0.10 | 0.59 | 0.00 | 0.06 | 0.22 | -0.21 | -0.21 | -0.14 | -0.05 | 0.19 | 0.45 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.88 | 0.17% | 1.01% | 8.0% |
| 2 | 0.06 | 0.62 | 0.10% | 0.68% | 5.4% |
| 5 | 0.11 | 0.58 | 0.18% | 0.56% | 4.4% |
| 10 | 0.16 | 0.57 | 0.28% | 0.45% | 3.6% |
| 20 | 0.25 | 0.62 | 0.43% | 0.40% | 3.2% |
| 40 | 0.31 | 0.65 | 0.56% | 0.37% | 3.0% |
| 60 | 0.28 | 0.60 | 0.53% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.50 | 0.46 | 0.47 | 0.46 | 0.45 | 0.45 | 0.44 | 0.43 | 0.42 | 0.42 | 0.40 | 0.41 | 0.40 | 0.42 | 0.42 | 0.41 | 0.39 | 0.39 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 3.01 | 2.06 | 3.01 | 2.06 | 2.67 | 2.25 |
| 2013 | 0.45 | 0.28 | -1.07 | 0.28 | -1.07 | 0.39 | -0.14 |
| 2014 | 0.60 | 2.01 | 0.84 | 2.01 | 0.84 | 2.21 | 1.69 |
| 2015 | 0.93 | 2.34 | 1.42 | 2.34 | 1.42 | 1.52 | 1.18 |
| 2016 | 0.47 | -0.02 | -1.14 | -0.02 | -1.14 | 0.26 | -0.15 |
| 2017 | 0.70 | 3.60 | 2.45 | 3.60 | 2.45 | 2.09 | 1.67 |
| 2018 | 0.43 | 0.76 | -0.32 | 0.76 | -0.32 | -0.50 | -0.96 |
| 2019 | 0.14 | -0.40 | -1.29 | -0.40 | -1.29 | -0.44 | -0.79 |
| 2020 | 0.27 | -0.68 | -1.08 | -0.68 | -1.08 | -0.62 | -0.83 |
| 2021 | 0.72 | 1.80 | 1.05 | 1.80 | 1.05 | 1.24 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.44% against 1.42%).
- Against the market: long side 1.19% a year (Sharpe 1.02), short side 0.22% (Sharpe 0.22; positive = its names lagged the market); long share 84%. Raw: long 9.06%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.51% | 0.61 | 0.34 |
| mid | 28% | 0.40% | 0.51 | 0.33 |
| high | 36% | 0.51% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.054% | -3.8% | 1794 |
| MU@2004-01-02 | MU | 0.043% | 3.0% | 2463 |
| GME@2004-01-02 | GME | -0.042% | -3.0% | 2150 |
| NVAX@2004-01-02 | NVAX | 0.034% | 2.4% | 893 |
| NLNK@2011-11-11 | NLNK | 0.032% | 2.3% | 966 |
| AXSM@2015-11-19 | AXSM | -0.031% | -2.2% | 634 |
| HTI@2004-11-01 | HALO | 0.031% | 2.2% | 2288 |
| ONCE@2015-01-30 |  | -0.030% | -2.1% | 908 |
| ATI@2004-01-02 | ATI | -0.029% | -2.0% | 2508 |
| OSTK@2004-01-02 | OSTK | 0.028% | 2.0% | 1983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00138 | 170.8% | 0.2349% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00110 | 199.7% | 0.2190% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00114 | 172.2% | 0.1964% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1708% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00133 | 120.1% | -0.1592% | -1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1589% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1565% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1548% | -1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00140 | 103.9% | -0.1458% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00150 | 91.1% | -0.1369% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.48 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **13,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
