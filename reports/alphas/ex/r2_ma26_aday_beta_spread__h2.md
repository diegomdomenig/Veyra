# r2_ma26_aday_beta_spread__h2

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the main held over the A-day and the session after it.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.81 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.63 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.55 |
| residual Sharpe after momentum and reversal | 0.81 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.62 |
| rank IC x 100 | 0.46 | 0.44 |
| IC t-stat | 2.86 | 2.02 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.70 |
| Sharpe, gross, best-net half-life | 0.61 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.21 |
| best-net half-life | 60 | 10 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.73 | **0.81** | -0.05 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.73 | -0.03 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.08 | -0.06 | 0.10 | -0.24 | 0.07 | 0.09 | 0.07 | 0.04 | -0.06 | -0.08 | -0.11 | -0.08 | -0.10 | 0.12 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.35 | 0.68 | -2.23% | 2.78% | 22.0% |
| 2 | -0.99 | 0.73 | -1.32% | 2.11% | 16.7% |
| 5 | -0.26 | 0.42 | -0.39% | 0.82% | 6.5% |
| 10 | 0.24 | 0.58 | 0.37% | 0.27% | 2.2% |
| 20 | 0.26 | 0.60 | 0.39% | 0.25% | 2.0% |
| 40 | 0.26 | 0.60 | 0.38% | 0.25% | 2.0% |
| 60 | 0.27 | 0.61 | 0.39% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.38 | 0.13 | 0.23 | 0.41 | 0.23 | 0.09 | 0.16 | 0.10 | 0.03 | 0.23 | 0.59 | 0.58 | 0.32 | 0.27 | 0.39 | 0.40 | 0.05 | 0.10 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.61 | -1.66 | 0.83 | -3.51 | 1.25 | 0.88 |
| 2013 | 0.71 | 1.17 | -2.53 | 0.94 | -4.30 | -0.43 | -0.92 |
| 2014 | 0.41 | 1.58 | -1.08 | 0.50 | -3.80 | 1.31 | 0.85 |
| 2015 | -0.15 | 0.62 | -2.07 | -0.22 | -4.25 | 1.17 | 0.78 |
| 2016 | -0.16 | 0.42 | -1.48 | 0.24 | -2.39 | -1.11 | -1.49 |
| 2017 | 0.64 | 0.77 | -1.29 | 0.71 | -3.15 | -0.80 | -1.22 |
| 2018 | 1.65 | 2.23 | 0.41 | 2.97 | -1.44 | 3.22 | 2.89 |
| 2019 | 0.07 | -0.17 | -1.87 | -0.02 | -3.54 | -0.23 | -0.58 |
| 2020 | 0.80 | 1.23 | 0.36 | 1.26 | -0.34 | 1.17 | 0.90 |
| 2021 | 0.27 | -0.16 | -1.18 | 0.27 | -2.42 | 0.02 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.73

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.93% against 0.95%).
- Against the market: long side 0.76% a year (Sharpe 0.85), short side 0.19% (Sharpe 0.27; positive = its names lagged the market); long share 80%. Raw: long 4.33%, short -3.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.49% | 0.66 | 0.21 |
| mid | 33% | 0.32% | 0.39 | 0.21 |
| high | 14% | 0.14% | 0.23 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.037% | -3.9% | 627 |
| TSLA@2010-06-29 | TSLA | -0.026% | -2.8% | 1501 |
| CHGO@2004-01-02 | BJRI | 0.025% | 2.6% | 1562 |
| CIR@2004-01-02 | CIR | -0.023% | -2.4% | 1528 |
| GTT@2013-06-17 | GTT | -0.021% | -2.2% | 480 |
| ISIS@2004-01-02 | IONS | -0.021% | -2.2% | 1562 |
| EPAM@2012-02-08 | EPAM | 0.020% | 2.2% | 1243 |
| SEDG@2015-03-26 | SEDG | 0.020% | 2.1% | 721 |
| STRP@2013-08-01 | STRP | -0.020% | -2.1% | 354 |
| CMN@2004-01-02 |  | 0.020% | 2.1% | 1483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1474% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00090 | 112.2% | 0.1013% | 1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00104 | 87.3% | -0.0909% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00053 | 170.8% | 0.0901% | 1.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00135 | 65.8% | 0.0890% | 0.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00106 | 82.2% | 0.0870% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00080 | 99.8% | 0.0796% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00033 | 230.9% | 0.0759% | 0.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00143 | -52.9% | 0.0758% | 0.8% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | 0.00139 | -53.7% | -0.0748% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.63% against 0.61%).
- Against the market: long side 0.39% a year (Sharpe 0.65), short side 0.21% (Sharpe 0.42; positive = its names lagged the market); long share 65%. Raw: long 2.08%, short -1.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.32% | 0.65 | 0.08 |
| mid | 44% | 0.27% | 0.53 | 0.08 |
| high | 2% | 0.02% | 0.04 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LRN@2007-12-13 | LRN | 0.016% | 2.5% | 607 |
| MFRM@2011-11-18 |  | -0.015% | -2.5% | 175 |
| SFL@2004-06-17 | SFL | -0.015% | -2.5% | 607 |
| NVAX@2004-01-02 | NVAX | -0.014% | -2.3% | 236 |
| CPHD@2004-01-02 |  | 0.014% | 2.3% | 296 |
| MYOK@2015-10-29 | MYOK | -0.013% | -2.2% | 188 |
| THC@2004-01-02 | THC | 0.013% | 2.1% | 597 |
| STRP@2013-08-01 | STRP | -0.013% | -2.1% | 133 |
| EV@2004-01-02 |  | 0.012% | 2.0% | 559 |
| HTI@2004-11-01 | HALO | 0.012% | 2.0% | 607 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1474% | -2.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00080 | 99.8% | 0.0797% | 1.3% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00143 | -52.9% | 0.0758% | 1.2% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | 0.00139 | -53.7% | -0.0747% | -1.2% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | -0.00210 | -34.4% | 0.0723% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00060 | 119.6% | -0.0716% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00044 | 151.2% | -0.0666% | -1.1% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00186 | -32.8% | 0.0609% | 1.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00078 | -75.9% | 0.0594% | 1.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00114 | 51.7% | 0.0591% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.43 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **64,241**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
