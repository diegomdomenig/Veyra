# r2_xs11_unfiled_news_move__allmoves_any

Control: every non-earnings |z[k]| >= 1.5 move, -z[k] held 10 from k+5 (no article or filing condition).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.00 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.14 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.00% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.61 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.82 | 0.55 |
| residual Sharpe after momentum and reversal | 1.00 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.65 |
| rank IC x 100 | 0.23 | 0.29 |
| IC t-stat | 2.83 | 2.73 |
| P&L t-stat, gross, unsmoothed | 2.41 | 1.61 |
| Sharpe, gross, best-net half-life | 0.99 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.09 | **1.00** | -0.11 | 0.19 | 0.19 |
| unsmoothed (h0) | 0.82 | 0.55 | 0.01 | 0.21 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | 0.01 | -0.10 | 0.06 | 0.24 | -0.36 | -0.26 | -0.09 | -0.26 | 0.18 | 0.26 | 0.23 | 0.20 | -0.03 | 0.37 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.82 | -3.00% | 4.44% | 35.2% |
| 2 | -0.68 | 0.84 | -1.42% | 2.92% | 23.2% |
| 5 | -0.20 | 1.00 | -0.41% | 2.17% | 17.2% |
| 10 | 0.14 | 1.09 | 0.27% | 1.61% | 12.8% |
| 20 | 0.27 | 0.99 | 0.55% | 1.18% | 9.3% |
| 40 | 0.19 | 0.74 | 0.40% | 0.89% | 7.0% |
| 60 | 0.09 | 0.57 | 0.19% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.25 | 0.25 | 0.18 | 0.24 | 0.29 | 0.22 | 0.19 | 0.16 | 0.20 | 0.25 | 0.21 | 0.20 | 0.16 | 0.12 | 0.01 | 0.10 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.70 | 0.40 | 0.22 | -3.13 | 1.71 | 0.82 |
| 2013 | 0.12 | 0.21 | -1.35 | -0.53 | -4.17 | 0.14 | -0.97 |
| 2014 | 0.24 | -0.07 | -1.07 | 0.48 | -2.05 | -0.45 | -1.15 |
| 2015 | -0.12 | 0.11 | -0.92 | -0.61 | -3.17 | 0.02 | -0.71 |
| 2016 | 0.79 | 2.58 | 1.48 | 1.87 | -0.61 | 2.57 | 1.73 |
| 2017 | 0.55 | 1.22 | -0.02 | 1.79 | -1.09 | 1.11 | 0.23 |
| 2018 | 0.04 | -0.00 | -1.37 | 0.60 | -2.75 | -0.02 | -0.98 |
| 2019 | 0.34 | 1.81 | 0.85 | 1.16 | -1.33 | 1.75 | 1.04 |
| 2020 | 0.16 | 1.04 | 0.52 | 0.93 | -0.36 | 1.16 | 0.74 |
| 2021 | 0.28 | 2.63 | 1.65 | 1.83 | -0.21 | 2.05 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.09

- Top 1% of name-days: 38% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.19% against 2.13%).
- Against the market: long side 1.10% a year (Sharpe 0.93), short side 1.04% (Sharpe 1.00; positive = its names lagged the market); long share 51%. Raw: long 8.96%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.52% | 0.59 | 0.33 |
| mid | 34% | 0.73% | 0.78 | 0.34 |
| high | 41% | 0.88% | 0.93 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.052% | 2.4% | 610 |
| PCG@2004-01-02 | PCG | 0.043% | 2.0% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.036% | 1.7% | 1921 |
| PTCT@2013-06-20 | PTCT | 0.034% | 1.6% | 1826 |
| MARA@2014-07-28 | MARA | 0.031% | 1.4% | 251 |
| DERM@2014-10-03 |  | -0.029% | -1.3% | 755 |
| MNK@2013-07-01 | MNK | -0.028% | -1.3% | 1290 |
| ZONA@2004-01-02 | RPRX | 0.028% | 1.3% | 674 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.3% | 2014 |
| MOXC@2016-11-15 | MOXC | -0.027% | -1.3% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00294 | 110.5% | 0.3249% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2204% | -1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00071 | 281.1% | -0.1993% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00067 | 295.4% | 0.1977% | 0.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00181 | 84.4% | -0.1528% | -0.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00200 | 74.1% | -0.1485% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00084 | 170.8% | -0.1435% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00140 | 98.0% | 0.1375% | 0.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00181 | 75.0% | -0.1355% | -0.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00145 | 92.5% | -0.1341% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.75% against 1.69%).
- Against the market: long side 0.91% a year (Sharpe 0.66), short side 0.80% (Sharpe 0.65; positive = its names lagged the market); long share 53%. Raw: long 8.77%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.21% | 0.20 | 0.33 |
| mid | 44% | 0.74% | 0.70 | 0.33 |
| high | 44% | 0.74% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.046% | 2.7% | 965 |
| ARVN@2018-09-27 | ARVN | -0.046% | -2.7% | 291 |
| ALLK@2018-07-19 | ALLK | 0.045% | 2.7% | 329 |
| SNTA@2007-02-06 | MDGL | 0.043% | 2.6% | 725 |
| CARA@2014-01-31 | CARA | 0.042% | 2.5% | 632 |
| ITCI@2014-01-31 | ITCI | -0.039% | -2.3% | 775 |
| MGNX@2013-10-10 | MGNX | -0.039% | -2.3% | 891 |
| CWEI@2004-01-02 |  | -0.038% | -2.2% | 754 |
| AVII@2004-01-02 | SRPT | -0.037% | -2.2% | 952 |
| IMAX@2004-01-02 | IMAX | -0.036% | -2.1% | 1512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00233 | 230.9% | -0.5377% | -3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00176 | 130.0% | 0.2289% | 1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00208 | 106.0% | -0.2205% | -1.3% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00334 | 65.4% | -0.2184% | -1.3% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00272 | -73.5% | -0.1999% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00169 | 110.5% | 0.1866% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00214 | 87.0% | 0.1864% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00108 | 172.2% | 0.1863% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00066 | 281.1% | -0.1858% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1825% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.23 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **17,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
