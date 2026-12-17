# r2_pa3_voltime_resid_s__isqrt

Mirror at half strength: weight (dv / Vbar)^0.5, clipped to [1/3, 3].

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.02 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.25 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.04 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.04 | 0.91 |
| residual Sharpe after momentum and reversal | 1.02 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.09 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 1.14 | 0.94 |
| P&L t-stat, gross, unsmoothed | 2.69 | 2.41 |
| Sharpe, gross, best-net half-life | 1.19 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.34 |
| best-net half-life | 20 | 40 |
| style R² | 0.19 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.19 | **1.02** | -0.02 | 0.14 | 0.13 |
| unsmoothed (h0) | 1.04 | 0.72 | 0.02 | 0.24 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.28 | 0.02 | -0.05 | 0.03 | 0.17 | -0.03 | -0.32 | 0.02 | -0.20 | 0.06 | 0.14 | 0.08 | 0.04 | -0.03 | 0.19 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 1.04 | -2.44% | 3.87% | 30.8% |
| 2 | -0.29 | 1.11 | -0.44% | 1.85% | 14.7% |
| 5 | 0.04 | 1.15 | 0.05% | 1.36% | 10.8% |
| 10 | 0.21 | 1.17 | 0.31% | 1.13% | 9.0% |
| 20 | 0.36 | 1.19 | 0.53% | 0.98% | 7.7% |
| 40 | 0.35 | 1.05 | 0.56% | 0.85% | 6.8% |
| 60 | 0.32 | 0.94 | 0.53% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.05 | 0.06 | 0.07 | 0.05 | 0.04 | 0.02 | 0.03 | 0.02 | 0.02 | -0.01 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.32 | 1.28 | 3.07 | -1.08 | 2.32 | 1.28 |
| 2013 | 0.19 | 0.21 | -1.08 | 0.78 | -3.59 | 0.21 | -1.08 |
| 2014 | 0.14 | -1.08 | -1.96 | 0.73 | -2.58 | -1.08 | -1.96 |
| 2015 | -0.07 | -0.97 | -1.90 | 0.65 | -2.95 | -0.97 | -1.90 |
| 2016 | 0.06 | 1.11 | 0.17 | 0.03 | -2.95 | 1.11 | 0.17 |
| 2017 | 0.22 | 2.57 | 1.48 | 0.48 | -3.47 | 2.57 | 1.48 |
| 2018 | 0.20 | 0.17 | -0.80 | 2.30 | -0.96 | 0.17 | -0.80 |
| 2019 | -0.44 | 1.79 | 0.81 | -1.16 | -4.76 | 1.79 | 0.81 |
| 2020 | 0.19 | 2.57 | 2.07 | 1.90 | 0.62 | 2.57 | 2.07 |
| 2021 | 0.09 | 2.31 | 1.57 | 1.43 | -0.66 | 2.31 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.19

- Top 1% of name-days: 66% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.78% against 1.76%).
- Against the market: long side 0.87% a year (Sharpe 1.01), short side 0.90% (Sharpe 1.10; positive = its names lagged the market); long share 49%. Raw: long 8.70%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.71% | 0.85 | 0.34 |
| mid | 37% | 0.65% | 0.83 | 0.33 |
| high | 23% | 0.40% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.067% | -3.8% | 2014 |
| AG@2010-12-15 | AG | -0.033% | -1.9% | 2245 |
| AVII@2004-01-02 | SRPT | 0.033% | 1.9% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.032% | -1.8% | 1972 |
| ONCE@2015-01-30 |  | -0.028% | -1.6% | 966 |
| MAXR@2017-10-10 | MAXR | 0.028% | 1.6% | 756 |
| NVAX@2004-01-02 | NVAX | 0.028% | 1.6% | 985 |
| IDIX@2004-07-22 |  | -0.026% | -1.5% | 308 |
| TGI@2004-01-02 | TGI | 0.025% | 1.4% | 2517 |
| GOGO@2013-06-21 | GOGO | 0.024% | 1.4% | 1380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00175 | 281.1% | -0.4928% | -2.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00159 | 229.0% | -0.3641% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1990% | -1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00210 | 86.9% | 0.1828% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1702% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1529% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00129 | 110.5% | 0.1428% | 0.8% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00224 | -63.6% | 0.1425% | 0.8% |  |
| 2013-12-05 | PBYI@2012-10-19 | PBYI | -0.00194 | 68.1% | -0.1321% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1312% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 68% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 1.74% against 1.68%).
- Against the market: long side 0.93% a year (Sharpe 1.07), short side 0.76% (Sharpe 0.87; positive = its names lagged the market); long share 55%. Raw: long 8.78%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.81% | 1.01 | 0.34 |
| mid | 18% | 0.30% | 0.36 | 0.33 |
| high | 34% | 0.57% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.038% | 2.2% | 2035 |
| NVAX@2004-01-02 | NVAX | 0.035% | 2.1% | 956 |
| VECO@2004-01-02 | VECO | 0.034% | 2.0% | 2491 |
| SPWRA@2008-09-30 | SPWR | 0.032% | 1.9% | 2319 |
| OSTK@2004-01-02 | OSTK | -0.028% | -1.7% | 2153 |
| ICPT@2004-01-02 | ICPT | -0.028% | -1.7% | 2000 |
| SMTC@2004-01-02 | SMTC | 0.028% | 1.6% | 2454 |
| ASGN@2004-01-02 | ASGN | -0.027% | -1.6% | 2382 |
| TK@2004-01-02 | TK | -0.027% | -1.6% | 1694 |
| GLNG@2004-01-02 | GLNG | 0.026% | 1.6% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00083 | 281.1% | -0.2326% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1776% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1514% | 0.9% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00077 | 188.8% | 0.1445% | 0.9% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00058 | 229.0% | -0.1319% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1214% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1109% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1078% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1075% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00070 | 151.2% | 0.1064% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.03 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **2,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
