# r2_fc1_growth_accel_sur__rev_cfo

Mean of the centred ranks of the unscaled revenue acceleration and the standardised cash-flow acceleration (a fast and a slow line, P&L correlation 0.3).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 12% / -15% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 5.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.63 |
| residual Sharpe after momentum and reversal | 0.59 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.65 |
| rank IC x 100 | 0.33 | 0.38 |
| IC t-stat | 5.29 | 5.25 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.89 |
| Sharpe, gross, best-net half-life | 0.52 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.00 |
| best-net half-life | 60 | 40 |
| style R² | 0.37 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.59** | 0.09 | -0.02 | 0.12 |
| unsmoothed (h0) | 0.64 | 0.59 | 0.09 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.02 | -0.01 | -0.01 | -0.12 | 0.54 | 0.01 | 0.07 | 0.19 | -0.19 | -0.20 | -0.14 | -0.07 | 0.17 | 0.37 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.64 | -0.63% | 1.13% | 8.9% |
| 2 | -0.48 | 0.37 | -0.58% | 0.78% | 6.2% |
| 5 | -0.44 | 0.26 | -0.57% | 0.66% | 5.2% |
| 10 | -0.33 | 0.26 | -0.45% | 0.56% | 4.4% |
| 20 | -0.07 | 0.44 | -0.11% | 0.50% | 4.0% |
| 40 | 0.13 | 0.56 | 0.21% | 0.45% | 3.6% |
| 60 | 0.13 | 0.52 | 0.24% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.27 | 0.26 | 0.25 | 0.24 | 0.24 | 0.22 | 0.21 | 0.24 | 0.23 | 0.24 | 0.22 | 0.23 | 0.23 | 0.23 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.62 | 0.50 | 1.62 | 0.50 | 2.91 | 2.50 |
| 2013 | 0.36 | 0.76 | -0.73 | 0.76 | -0.73 | 0.56 | 0.01 |
| 2014 | 0.28 | 1.13 | -0.26 | 1.13 | -0.26 | 1.01 | 0.48 |
| 2015 | 0.66 | 2.79 | 1.54 | 2.79 | 1.54 | 1.25 | 0.84 |
| 2016 | 0.38 | 0.83 | -0.53 | 0.83 | -0.53 | 0.42 | -0.02 |
| 2017 | 0.13 | 0.36 | -1.20 | 0.36 | -1.20 | 1.45 | 0.99 |
| 2018 | 0.44 | 1.10 | -0.15 | 1.10 | -0.15 | -0.10 | -0.59 |
| 2019 | 0.07 | -0.56 | -1.83 | -0.56 | -1.83 | -0.78 | -1.19 |
| 2020 | 0.13 | -0.99 | -1.80 | -0.99 | -1.80 | -1.05 | -1.30 |
| 2021 | 0.50 | 0.79 | -0.27 | 0.79 | -0.27 | 1.47 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -79% of the gross P&L (12% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.74% against 0.75%).
- Against the market: long side 0.88% a year (Sharpe 1.07), short side -0.12% (Sharpe -0.15; positive = its names lagged the market); long share 116%. Raw: long 8.74%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.65% | 0.91 | 0.34 |
| mid | -16% | -0.12% | -0.17 | 0.33 |
| high | 29% | 0.22% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.048% | 6.4% | 1209 |
| ITCI@2014-01-31 | ITCI | -0.035% | -4.7% | 1449 |
| ONCE@2015-01-30 |  | -0.033% | -4.5% | 906 |
| ICPT@2012-10-11 | ICPT | -0.032% | -4.2% | 1619 |
| EXAS@2004-01-02 | EXAS | -0.031% | -4.1% | 2188 |
| MRO@2004-01-02 | MRO | 0.031% | 4.1% | 2334 |
| KNDI@2008-03-18 | KNDI | 0.030% | 3.9% | 871 |
| ARVN@2018-09-27 | ARVN | -0.029% | -3.9% | 457 |
| ESPR@2013-06-26 | ESPR | -0.029% | -3.8% | 1414 |
| PTCT@2013-06-20 | PTCT | -0.028% | -3.8% | 1635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2277% | 3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00154 | 120.1% | -0.1853% | -2.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00132 | 140.1% | 0.1843% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1781% | -2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00156 | 97.6% | 0.1520% | 2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1478% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1438% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00151 | 91.1% | -0.1372% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00079 | 168.1% | -0.1320% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1242% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.27 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **57,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
