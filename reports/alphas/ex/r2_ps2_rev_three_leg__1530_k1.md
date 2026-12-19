# r2_ps2_rev_three_leg__1530_k1

The three-leg score on the newest day only (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.95 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 19.4% |
| cost-model cost a year | 6.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.67% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.51 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.47 | 0.18 |
| residual Sharpe after momentum and reversal | 0.48 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.50 |
| rank IC x 100 | 0.28 | 0.25 |
| IC t-stat | 2.03 | 1.41 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.57 |
| Sharpe, gross, best-net half-life | 0.47 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.23 |
| best-net half-life | 40 | 60 |
| style R² | 0.58 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **0.48** | 0.05 | 0.71 | 0.60 |
| unsmoothed (h0) | 0.47 | 0.18 | 0.05 | 0.25 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.14 | -0.14 | 0.08 | 0.30 | -0.28 | -0.61 | -0.06 | -0.27 | 0.14 | 0.24 | 0.12 | 0.14 | 0.00 | 0.58 | -1.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.76 | 0.47 | -15.73% | 16.77% | 133.1% |
| 2 | -2.14 | 0.86 | -7.18% | 9.81% | 77.9% |
| 5 | -1.08 | 0.93 | -3.67% | 6.59% | 52.3% |
| 10 | -0.63 | 0.89 | -2.07% | 4.74% | 37.6% |
| 20 | -0.45 | 0.70 | -1.43% | 3.39% | 26.9% |
| 40 | -0.43 | 0.47 | -1.29% | 2.45% | 19.4% |
| 60 | -0.46 | 0.32 | -1.36% | 2.05% | 16.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.12 | -0.04 | 0.04 | -0.12 | -0.06 | 0.11 | 0.00 | -0.01 | -0.28 | -0.04 | 0.16 | 0.03 | 0.05 | 0.05 | -0.01 | 0.09 | -0.01 | -0.01 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 1.62 | -2.29 | -0.04 | -11.33 | 1.82 | 0.67 |
| 2013 | 0.07 | 2.49 | -2.74 | 0.56 | -11.71 | 0.99 | -0.75 |
| 2014 | 0.08 | -0.31 | -3.08 | 0.13 | -8.60 | -0.89 | -1.92 |
| 2015 | 0.41 | 1.51 | -1.38 | 0.96 | -6.49 | -0.31 | -1.45 |
| 2016 | 0.89 | 1.15 | -1.77 | 2.10 | -5.79 | 0.52 | -0.69 |
| 2017 | 0.34 | 1.06 | -2.90 | 0.52 | -9.39 | -0.11 | -1.56 |
| 2018 | 0.19 | 1.02 | -2.64 | 1.43 | -8.79 | -1.63 | -2.75 |
| 2019 | 0.43 | 0.57 | -2.61 | -0.17 | -8.45 | 0.96 | -0.23 |
| 2020 | 0.11 | 1.28 | 0.40 | 0.06 | -2.90 | 1.21 | 0.76 |
| 2021 | 0.48 | 1.19 | -0.45 | 0.54 | -4.19 | 1.29 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.07% against 3.17%).
- Against the market: long side 1.65% a year (Sharpe 0.85), short side 1.53% (Sharpe 0.97; positive = its names lagged the market); long share 52%. Raw: long 9.52%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.40% | 1.01 | 0.33 |
| mid | 38% | 1.20% | 0.92 | 0.34 |
| high | 18% | 0.57% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | -0.037% | -1.2% | 2517 |
| BZH@2004-01-02 | BZH | 0.035% | 1.1% | 2307 |
| STRP@2013-08-01 |  | -0.034% | -1.1% | 565 |
| UNFI@2004-01-02 | UNFI | -0.033% | -1.0% | 2517 |
| AMC@2013-12-18 | AMC | -0.033% | -1.0% | 1491 |
| CVM@2004-01-02 | CVM | 0.029% | 0.9% | 469 |
| GES@2004-01-02 | GES | 0.029% | 0.9% | 2517 |
| SUPN@2012-05-01 | SUPN | 0.028% | 0.9% | 1638 |
| X@2004-01-02 | X | -0.027% | -0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.027% | 0.9% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00237 | 110.5% | 0.2618% | 0.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00608 | -41.2% | -0.2504% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00123 | 199.7% | 0.2447% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2121% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00193 | 103.9% | 0.2009% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00114 | 170.8% | 0.1950% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00116 | 146.0% | 0.1689% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00131 | 119.6% | 0.1572% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1449% | -0.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00181 | 77.5% | 0.1405% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.33% against 1.29%).
- Against the market: long side 0.41% a year (Sharpe 0.28), short side 0.88% (Sharpe 0.65; positive = its names lagged the market); long share 32%. Raw: long 8.30%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 1.66% | 1.38 | 0.33 |
| mid | 1% | 0.02% | 0.01 | 0.34 |
| high | -29% | -0.38% | -0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.051% | -3.9% | 984 |
| MBI@2004-01-02 | MBI | -0.039% | -3.0% | 2517 |
| GES@2004-01-02 | GES | 0.037% | 2.9% | 2517 |
| GME@2004-01-02 | GME | -0.035% | -2.7% | 2285 |
| IMMU@2004-01-02 |  | -0.034% | -2.6% | 920 |
| ASPS@2009-08-10 | ASPS | -0.032% | -2.5% | 2185 |
| KMRT@2004-01-02 | SHLD | -0.030% | -2.3% | 1490 |
| Z@2011-07-20 | Z | -0.028% | -2.1% | 2391 |
| SCHN@2004-01-02 | SCHN | 0.026% | 2.0% | 2517 |
| BAS@2005-12-09 | BAS | -0.026% | -2.0% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00159 | 134.8% | -0.2149% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1898% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1874% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00093 | 199.7% | 0.1850% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1555% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00082 | 151.2% | -0.1234% | -1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00121 | 99.8% | -0.1203% | -0.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00213 | -55.0% | -0.1171% | -0.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00218 | 53.7% | 0.1170% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1159% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.13 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **76,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
