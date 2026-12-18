# r2_pm33_hi52_recency

Recency of the 252-session closing high as of t-6: 1 - days since / 251, ranked (catalogue main).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.23 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.39 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.18 |
| residual Sharpe after momentum and reversal | 0.23 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.27 |
| rank IC x 100 | 0.68 | 0.91 |
| IC t-stat | 4.06 | 4.11 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.56 |
| Sharpe, gross, best-net half-life | 0.39 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.40 | **0.23** | 0.70 | -0.03 | 0.91 |
| unsmoothed (h0) | 0.34 | 0.07 | 0.65 | -0.04 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.12 | 0.13 | 0.01 | -0.03 | -0.03 | 0.89 | -0.03 | 0.41 | 0.18 | -0.36 | -0.37 | -0.26 | -0.27 | 0.28 | 0.86 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.34 | -0.19% | 1.02% | 8.1% |
| 2 | 0.09 | 0.36 | 0.28% | 0.63% | 5.0% |
| 5 | 0.16 | 0.39 | 0.51% | 0.50% | 4.0% |
| 10 | 0.20 | 0.40 | 0.66% | 0.43% | 3.4% |
| 20 | 0.20 | 0.39 | 0.69% | 0.37% | 3.0% |
| 40 | 0.20 | 0.37 | 0.70% | 0.34% | 2.7% |
| 60 | 0.23 | 0.39 | 0.80% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.69 | 0.68 | 0.69 | 0.69 | 0.70 | 0.72 | 0.73 | 0.73 | 0.72 | 0.73 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.58 | 0.30 | 0.37 | -0.11 | 0.59 | 0.36 |
| 2013 | 0.66 | 0.37 | 0.03 | 0.79 | -0.14 | 0.46 | 0.22 |
| 2014 | 0.43 | 0.11 | -0.22 | 0.38 | -0.27 | 0.02 | -0.24 |
| 2015 | 1.78 | 1.70 | 1.52 | 1.62 | 1.30 | 1.62 | 1.47 |
| 2016 | -0.15 | -1.16 | -1.40 | -1.08 | -1.56 | -1.43 | -1.61 |
| 2017 | 0.57 | 0.73 | 0.48 | 0.41 | -0.12 | 1.20 | 1.01 |
| 2018 | 0.86 | 0.81 | 0.59 | 0.81 | 0.41 | 0.54 | 0.37 |
| 2019 | 0.35 | -0.21 | -0.39 | -0.29 | -0.65 | -0.31 | -0.46 |
| 2020 | 0.69 | 0.18 | 0.05 | 0.06 | -0.14 | 0.46 | 0.34 |
| 2021 | 1.11 | 1.00 | 0.80 | 0.75 | 0.31 | 0.73 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.40

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.28% against 1.33%).
- Against the market: long side 1.01% a year (Sharpe 0.53), short side 0.35% (Sharpe 0.22; positive = its names lagged the market); long share 74%. Raw: long 8.86%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.18% | 0.16 | 0.34 |
| mid | 60% | 0.80% | 0.56 | 0.34 |
| high | 26% | 0.35% | 0.24 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.038% | 2.8% | 695 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.4% | 817 |
| BLUE@2013-06-19 | BLUE | 0.028% | 2.1% | 1868 |
| OSTK@2004-01-02 | OSTK | 0.028% | 2.1% | 2181 |
| ACAD@2004-05-27 | ACAD | 0.027% | 2.1% | 2245 |
| TROX@2012-06-18 | TROX | 0.027% | 2.0% | 1658 |
| TGTX@2013-05-30 | TGTX | 0.027% | 2.0% | 1579 |
| ARIA@2004-01-02 |  | 0.025% | 1.9% | 1257 |
| TREE@2008-08-21 | TREE | 0.025% | 1.9% | 1742 |
| IMMU@2004-01-02 |  | 0.025% | 1.9% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00130 | 199.7% | 0.2601% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1591% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1523% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1452% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1236% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00164 | 70.5% | 0.1157% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00109 | 98.0% | 0.1068% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1038% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00078 | 124.5% | 0.0971% | 0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00112 | 83.4% | 0.0934% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.05% against 1.08%).
- Against the market: long side 0.79% a year (Sharpe 0.41), short side 0.30% (Sharpe 0.20; positive = its names lagged the market); long share 72%. Raw: long 8.65%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.17% | 0.15 | 0.34 |
| mid | 62% | 0.66% | 0.48 | 0.34 |
| high | 23% | 0.24% | 0.17 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.036% | 3.3% | 695 |
| AEGR@2010-10-22 | AEGR | 0.029% | 2.7% | 817 |
| TWST@2018-10-31 | TWST | 0.027% | 2.5% | 464 |
| BLUE@2013-06-19 | BLUE | 0.026% | 2.4% | 1868 |
| ITCI@2014-01-31 | ITCI | -0.026% | -2.4% | 1595 |
| TROX@2012-06-18 | TROX | 0.025% | 2.3% | 1658 |
| CSIQ@2006-11-09 | CSIQ | 0.024% | 2.2% | 2142 |
| SODA@2010-11-03 |  | 0.024% | 2.2% | 1750 |
| ACAD@2004-05-27 | ACAD | 0.023% | 2.1% | 2244 |
| IMMU@2004-01-02 |  | 0.023% | 2.1% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2338% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00097 | 172.2% | 0.1674% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1573% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1364% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00093 | 130.0% | -0.1213% | -1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00166 | 70.5% | 0.1172% | 1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00141 | -82.8% | -0.1169% | -1.1% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00147 | 74.1% | 0.1092% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1077% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00108 | 98.0% | 0.1056% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.61 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **26,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
