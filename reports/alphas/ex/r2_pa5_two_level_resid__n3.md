# r2_pa5_two_level_resid__n3

PA5 with 3-session sums.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.19** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.24 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 13% / 2% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 12.7% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.60% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.96 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.94 | 0.79 |
| residual Sharpe after momentum and reversal | 1.05 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.00 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -0.68 | -0.70 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.01 |
| Sharpe, gross, best-net half-life | 0.71 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.03 |
| best-net half-life | 40 | 40 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.19 | **1.05** | -0.09 | 0.45 | 0.58 |
| unsmoothed (h0) | 0.94 | 0.54 | -0.01 | 0.40 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.32 | -0.04 | -0.09 | 0.05 | 0.21 | -0.59 | -0.39 | -0.18 | -0.31 | 0.24 | 0.32 | 0.21 | 0.22 | -0.11 | 0.62 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.11 | 0.94 | -7.97% | 9.55% | 75.8% |
| 2 | -1.61 | 1.08 | -3.54% | 5.67% | 45.0% |
| 5 | -0.67 | 1.19 | -1.53% | 3.98% | 31.6% |
| 10 | -0.22 | 1.17 | -0.51% | 2.95% | 23.4% |
| 20 | -0.04 | 0.97 | -0.11% | 2.16% | 17.1% |
| 40 | -0.03 | 0.71 | -0.08% | 1.61% | 12.7% |
| 60 | -0.05 | 0.58 | -0.13% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.12 | -0.09 | -0.03 | 0.03 | -0.03 | -0.11 | -0.01 | 0.09 | 0.15 | 0.08 | 0.03 | 0.05 | 0.03 | 0.00 | -0.08 | -0.09 | -0.15 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.71 | -0.41 | 4.10 | -4.50 | 2.66 | 1.73 |
| 2013 | -0.15 | 0.82 | -2.80 | 0.64 | -9.57 | -0.21 | -1.26 |
| 2014 | -0.02 | 1.74 | -1.25 | 0.59 | -7.57 | 1.18 | -0.06 |
| 2015 | -0.04 | 0.42 | -2.30 | 1.05 | -6.81 | -0.72 | -1.49 |
| 2016 | -0.59 | 1.25 | -1.56 | -1.42 | -9.45 | 2.61 | 1.68 |
| 2017 | 0.23 | 0.75 | -2.73 | 1.85 | -7.56 | 0.15 | -0.91 |
| 2018 | 0.14 | 0.59 | -2.36 | 1.88 | -5.96 | -1.02 | -1.86 |
| 2019 | -0.50 | 0.31 | -2.49 | -0.90 | -8.93 | 0.94 | 0.11 |
| 2020 | -0.10 | 1.90 | 1.11 | 1.40 | -0.70 | 1.28 | 0.90 |
| 2021 | -0.16 | 2.00 | 0.24 | 1.42 | -3.40 | 0.28 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.19

- Top 1% of name-days: 85% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.73% against 2.71%).
- Against the market: long side 1.52% a year (Sharpe 1.17), short side 1.19% (Sharpe 1.05; positive = its names lagged the market); long share 56%. Raw: long 9.40%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.51% | 0.53 | 0.33 |
| mid | 39% | 1.07% | 1.05 | 0.33 |
| high | 42% | 1.13% | 1.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 1.2% | 1932 |
| BTE@2006-03-27 | BTE | -0.032% | -1.2% | 943 |
| UAUA@2006-02-02 | UAL | 0.029% | 1.1% | 2517 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2475 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.9% | 1409 |
| PCR@2004-01-02 | TPC | 0.024% | 0.9% | 2517 |
| WWE@2004-01-02 | WWE | -0.023% | -0.9% | 2342 |
| MSTR@2004-01-02 | MSTR | -0.023% | -0.9% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.023% | 0.9% | 2504 |
| NSI@2004-05-11 | NTRI | -0.023% | -0.9% | 1756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00135 | 170.8% | 0.2298% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00171 | 112.4% | -0.1924% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00151 | 121.7% | 0.1831% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00157 | 95.1% | -0.1488% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1462% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1282% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1226% | -0.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00150 | 78.7% | -0.1179% | -0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1147% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1129% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.79% against 1.83%).
- Against the market: long side 1.04% a year (Sharpe 0.96), short side 0.79% (Sharpe 0.77; positive = its names lagged the market); long share 57%. Raw: long 8.92%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.72% | 0.84 | 0.33 |
| mid | 25% | 0.45% | 0.46 | 0.33 |
| high | 36% | 0.65% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.029% | 1.6% | 752 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.5% | 2367 |
| PLCE@2004-01-02 | PLCE | -0.026% | -1.4% | 2517 |
| GCA@2005-09-23 | EVRI | 0.025% | 1.4% | 841 |
| LRN@2007-12-13 | LRN | -0.025% | -1.4% | 2432 |
| CD@2004-01-02 | CAR | -0.025% | -1.4% | 2517 |
| LOCO@2014-07-25 | LOCO | 0.024% | 1.3% | 1428 |
| ALDR@2014-05-08 | ALDR | -0.024% | -1.3% | 964 |
| OII@2004-01-02 | OII | -0.023% | -1.3% | 2075 |
| INSM@2004-01-02 | INSM | 0.023% | 1.3% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2236% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1754% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1254% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00132 | 95.1% | -0.1251% | -0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1241% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1086% | 0.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00120 | -87.3% | -0.1045% | -0.6% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00101 | 99.8% | 0.1005% | 0.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00104 | -89.9% | -0.0936% | -0.5% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00122 | 76.2% | 0.0929% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.07 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **5,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
