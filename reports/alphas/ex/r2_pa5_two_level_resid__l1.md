# r2_pa5_two_level_resid__l1

PA5 with lambda 1.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.09 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 12% / -6% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.11 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.84 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.70 | 0.62 |
| residual Sharpe after momentum and reversal | 0.85 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.89 |
| rank IC x 100 | -0.17 | -0.18 |
| IC t-stat | -2.11 | -2.07 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.43 |
| Sharpe, gross, best-net half-life | 0.42 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.18 |
| best-net half-life | 60 | 40 |
| style R² | 0.55 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.03 | **0.85** | -0.09 | 0.28 | 0.39 |
| unsmoothed (h0) | 0.70 | 0.24 | -0.02 | 0.31 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.26 | -0.05 | -0.07 | 0.02 | 0.17 | -0.63 | -0.23 | -0.21 | -0.28 | 0.25 | 0.30 | 0.19 | 0.22 | -0.13 | 0.55 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.96 | 0.70 | -6.48% | 7.38% | 58.6% |
| 2 | -1.67 | 0.90 | -2.88% | 4.18% | 33.2% |
| 5 | -0.82 | 1.03 | -1.44% | 3.01% | 23.9% |
| 10 | -0.42 | 0.98 | -0.76% | 2.27% | 18.0% |
| 20 | -0.26 | 0.76 | -0.49% | 1.67% | 13.3% |
| 40 | -0.23 | 0.52 | -0.46% | 1.26% | 10.0% |
| 60 | -0.21 | 0.42 | -0.45% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.14 | -0.10 | -0.07 | -0.05 | -0.06 | -0.02 | 0.01 | 0.03 | 0.08 | 0.10 | 0.09 | 0.06 | 0.03 | -0.01 | -0.02 | -0.12 | -0.20 | -0.19 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.07 | -0.61 | 1.83 | -5.55 | 2.46 | 1.69 |
| 2013 | -0.18 | 0.38 | -2.58 | 0.44 | -7.94 | -0.51 | -1.30 |
| 2014 | -0.03 | 1.53 | -1.19 | 0.31 | -6.35 | 0.77 | -0.20 |
| 2015 | -0.11 | 0.02 | -2.52 | 1.11 | -5.73 | -0.89 | -1.52 |
| 2016 | -0.54 | 1.54 | -0.74 | -1.07 | -7.37 | 2.71 | 2.02 |
| 2017 | -0.07 | 0.19 | -2.81 | 0.68 | -6.67 | -0.31 | -1.12 |
| 2018 | -0.11 | -0.15 | -2.71 | 0.89 | -5.61 | -1.30 | -1.96 |
| 2019 | -0.48 | 0.40 | -2.00 | -1.11 | -7.65 | 0.64 | -0.01 |
| 2020 | -0.13 | 1.96 | 1.09 | 1.52 | -0.62 | 1.10 | 0.71 |
| 2021 | -0.23 | 1.62 | -0.08 | 1.50 | -2.66 | -0.70 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.03

- Top 1% of name-days: 96% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.84% against 1.82%).
- Against the market: long side 1.08% a year (Sharpe 1.04), short side 0.74% (Sharpe 0.81; positive = its names lagged the market); long share 60%. Raw: long 8.96%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.27% | 0.32 | 0.33 |
| mid | 45% | 0.82% | 0.94 | 0.33 |
| high | 40% | 0.73% | 0.92 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.032% | 1.8% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.030% | -1.6% | 1446 |
| NKTR@2004-01-02 | NKTR | -0.027% | -1.5% | 2462 |
| MSTR@2004-01-02 | MSTR | -0.027% | -1.5% | 2517 |
| NSI@2004-05-11 | NTRI | -0.027% | -1.5% | 1754 |
| MGNX@2013-10-10 | MGNX | 0.026% | 1.4% | 1409 |
| BTE@2006-03-27 | BTE | -0.025% | -1.4% | 943 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.4% | 440 |
| WWE@2004-01-02 | WWE | -0.025% | -1.4% | 2342 |
| CRC@2014-12-01 | CRC | -0.025% | -1.4% | 824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1875% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00146 | 124.5% | 0.1816% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1804% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1663% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1530% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00179 | 74.6% | 0.1332% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00130 | 95.1% | -0.1233% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00039 | 295.4% | -0.1153% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00076 | 151.2% | -0.1144% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1117% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 99% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.15% against 1.15%).
- Against the market: long side 0.66% a year (Sharpe 0.69), short side 0.49% (Sharpe 0.55; positive = its names lagged the market); long share 57%. Raw: long 8.54%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.29% | 0.36 | 0.33 |
| mid | 27% | 0.31% | 0.37 | 0.33 |
| high | 48% | 0.55% | 0.73 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | -0.030% | -2.6% | 2075 |
| WATT@2014-03-28 | WATT | 0.029% | 2.6% | 566 |
| NBL@2004-01-02 |  | 0.028% | 2.5% | 2206 |
| HOLI@2008-08-01 | HOLI | 0.028% | 2.4% | 2365 |
| GCA@2005-09-23 | EVRI | 0.027% | 2.4% | 841 |
| BZH@2004-01-02 | BZH | 0.026% | 2.3% | 2184 |
| HIBB@2004-01-02 | HIBB | 0.026% | 2.3% | 2492 |
| STX@2004-01-02 | STX | 0.026% | 2.3% | 2467 |
| AMHC@2004-01-02 | TVTY | -0.025% | -2.2% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.025% | 2.2% | 646 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1910% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00114 | 168.1% | 0.1908% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1699% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00132 | 95.1% | -0.1259% | -1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00127 | -87.3% | -0.1106% | -1.0% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1056% | -0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1008% | 0.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00153 | 65.2% | 0.0998% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00078 | 121.7% | 0.0948% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00064 | 146.0% | -0.0939% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.15 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **5,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
