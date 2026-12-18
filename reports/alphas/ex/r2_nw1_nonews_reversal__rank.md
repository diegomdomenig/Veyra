# r2_nw1_nonews_reversal__rank

Main with the rank transform (the z transform puts most weight on the largest moves).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.46 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 13% / -0% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.23 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.74 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 20.1% |
| cost-model cost a year | 7.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.68% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.72 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.63 | 0.30 |
| residual Sharpe after momentum and reversal | 0.46 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.76 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.12 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.80 | 0.99 |
| Sharpe, gross, best-net half-life | 0.47 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.19 |
| best-net half-life | 40 | 40 |
| style R² | 0.66 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.46** | -0.00 | 0.76 | 0.79 |
| unsmoothed (h0) | 0.63 | 0.17 | 0.03 | 0.45 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.33 | 0.01 | -0.10 | 0.06 | 0.22 | -0.56 | -0.47 | -0.22 | -0.30 | 0.26 | 0.35 | 0.25 | 0.24 | -0.13 | 0.66 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.94 | 0.63 | -16.31% | 17.80% | 141.3% |
| 2 | -2.23 | 0.91 | -7.16% | 9.82% | 78.0% |
| 5 | -1.15 | 0.89 | -3.83% | 6.55% | 52.0% |
| 10 | -0.64 | 0.85 | -2.13% | 4.73% | 37.6% |
| 20 | -0.39 | 0.69 | -1.34% | 3.43% | 27.2% |
| 40 | -0.31 | 0.47 | -1.11% | 2.53% | 20.1% |
| 60 | -0.31 | 0.34 | -1.16% | 2.16% | 17.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | 0.18 | -0.16 | -0.16 | 0.03 | -0.01 | 0.03 | -0.22 | -0.10 | 0.06 | 0.09 | 0.15 | -0.13 | -0.09 | 0.04 | 0.03 | 0.03 | -0.09 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.01 | -2.90 | 2.90 | -8.02 | 2.16 | 1.04 |
| 2013 | 0.04 | 2.70 | -4.56 | 1.72 | -11.87 | 0.71 | -0.64 |
| 2014 | -0.50 | -0.48 | -4.87 | -1.79 | -11.66 | -0.33 | -1.25 |
| 2015 | 0.26 | 1.02 | -3.07 | 0.88 | -7.11 | -1.16 | -1.83 |
| 2016 | -0.19 | -0.45 | -4.58 | 0.49 | -7.44 | 1.09 | 0.03 |
| 2017 | -0.00 | 1.32 | -3.87 | 0.87 | -9.32 | 0.96 | -0.12 |
| 2018 | 0.36 | 1.50 | -3.34 | 2.36 | -6.91 | -0.35 | -1.28 |
| 2019 | -0.59 | -1.11 | -5.60 | -1.80 | -11.00 | 1.05 | 0.10 |
| 2020 | 0.28 | 1.99 | 0.57 | 1.21 | -1.96 | 0.67 | 0.27 |
| 2021 | -0.28 | 0.62 | -1.85 | 0.26 | -4.82 | 0.91 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 70% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.95% against 2.91%).
- Against the market: long side 1.61% a year (Sharpe 0.95), short side 1.30% (Sharpe 0.77; positive = its names lagged the market); long share 55%. Raw: long 9.48%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.47% | 0.35 | 0.36 |
| mid | 48% | 1.40% | 1.00 | 0.35 |
| high | 36% | 1.04% | 0.91 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BZH@2004-01-02 | BZH | 0.036% | 1.2% | 2307 |
| ARVN@2018-09-27 | ARVN | -0.034% | -1.2% | 522 |
| XONE@2013-02-07 |  | -0.033% | -1.1% | 1195 |
| ACHC@2011-11-01 | ACHC | 0.032% | 1.1% | 2264 |
| HOLI@2008-08-01 | HOLI | 0.029% | 1.0% | 2390 |
| CVI@2007-10-23 | CVI | -0.029% | -1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.0% | 2014 |
| PATK@2004-01-02 | PATK | -0.028% | -1.0% | 1491 |
| ARNA@2004-01-02 | ARNA | 0.028% | 1.0% | 1613 |
| BMRN@2004-01-02 | BMRN | 0.027% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00091 | 281.1% | -0.2572% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00203 | 95.1% | -0.1928% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1633% | 0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00147 | 110.5% | 0.1628% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00050 | 295.4% | 0.1485% | 0.5% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00271 | 53.2% | -0.1442% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00163 | 84.4% | 0.1376% | 0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00202 | 65.5% | -0.1323% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1221% | 0.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00135 | 86.9% | 0.1174% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 64% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.79% against 1.74%).
- Against the market: long side 1.06% a year (Sharpe 0.72), short side 0.68% (Sharpe 0.43; positive = its names lagged the market); long share 61%. Raw: long 8.95%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.61% | 0.48 | 0.38 |
| mid | 37% | 0.65% | 0.48 | 0.35 |
| high | 28% | 0.49% | 0.49 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -2.1% | 1435 |
| ZAGG@2009-11-10 | ZAGG | 0.035% | 2.0% | 890 |
| CSTM@2013-05-23 | CSTM | 0.031% | 1.8% | 1482 |
| ACHC@2011-11-01 | ACHC | 0.031% | 1.8% | 1936 |
| EGHT@2004-01-02 | EGHT | 0.030% | 1.7% | 1948 |
| FLXN@2014-02-12 |  | 0.029% | 1.6% | 974 |
| RGEN@2004-01-02 | RGEN | 0.027% | 1.6% | 1619 |
| FOLD@2007-05-31 | FOLD | 0.027% | 1.6% | 1368 |
| LCI@2004-01-02 | LCI | 0.026% | 1.5% | 1290 |
| RAD@2004-01-02 | RAD | -0.026% | -1.5% | 919 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00129 | 281.1% | -0.3639% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00130 | 193.5% | 0.2507% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00136 | 168.1% | 0.2278% | 1.3% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00527 | -35.2% | 0.1853% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00154 | 110.5% | 0.1699% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00123 | 130.0% | -0.1596% | -0.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00199 | 76.2% | 0.1514% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1440% | 0.8% |  |
| 2020-03-16 | SM@2004-01-02 | SM | -0.00413 | -30.0% | 0.1242% | 0.7% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.00375 | -32.8% | -0.1232% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **16,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
