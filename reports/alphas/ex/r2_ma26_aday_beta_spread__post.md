# r2_ma26_aday_beta_spread__post

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: the main's eve score held over the session after the A-day only.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.74 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.65 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 2.50 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 3.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.61 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.56 | 0.51 |
| residual Sharpe after momentum and reversal | 0.74 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.60 |
| rank IC x 100 | 0.66 | 0.73 |
| IC t-stat | 3.33 | 2.80 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.59 |
| Sharpe, gross, best-net half-life | 0.61 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.21 |
| best-net half-life | 60 | 10 |
| style R² | 0.14 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.66 | **0.74** | -0.04 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.56 | 0.60 | -0.03 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.06 | -0.07 | 0.10 | -0.23 | 0.12 | 0.09 | 0.13 | 0.05 | -0.12 | -0.15 | -0.16 | -0.12 | -0.05 | 0.14 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.47 | 0.56 | -2.62% | 2.97% | 23.6% |
| 2 | -1.23 | 0.66 | -1.52% | 2.19% | 17.3% |
| 5 | -0.55 | 0.27 | -0.83% | 1.01% | 8.1% |
| 10 | 0.25 | 0.60 | 0.38% | 0.27% | 2.1% |
| 20 | 0.25 | 0.59 | 0.38% | 0.25% | 2.0% |
| 40 | 0.26 | 0.60 | 0.38% | 0.25% | 2.0% |
| 60 | 0.27 | 0.61 | 0.39% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.09 | 0.18 | 0.24 | 0.52 | -0.02 | 0.28 | 0.08 | 0.09 | -0.01 | 0.38 | 0.87 | 0.42 | 0.25 | 0.24 | 0.50 | 0.27 | -0.24 | 0.44 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.40 | -2.06 | 0.86 | -5.14 | 1.37 | 1.00 |
| 2013 | 1.24 | 1.22 | -3.00 | 1.25 | -5.88 | -0.19 | -0.66 |
| 2014 | 0.74 | 1.85 | -1.15 | 0.92 | -5.65 | 1.45 | 1.01 |
| 2015 | 0.54 | 1.06 | -2.02 | 0.58 | -4.98 | 1.24 | 0.87 |
| 2016 | 0.08 | 0.57 | -1.56 | 0.50 | -3.09 | -1.27 | -1.67 |
| 2017 | 1.12 | 1.25 | -0.99 | 1.22 | -4.56 | -1.08 | -1.51 |
| 2018 | 1.73 | 1.72 | -0.29 | 1.55 | -4.61 | 3.33 | 3.01 |
| 2019 | -0.30 | -0.40 | -2.17 | -0.73 | -5.15 | -0.38 | -0.71 |
| 2020 | 0.34 | 0.55 | -0.38 | 0.62 | -1.36 | 1.29 | 0.99 |
| 2021 | 0.59 | 0.09 | -1.19 | 0.49 | -3.10 | -0.23 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.66

- Top 1% of name-days: -16% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.78% against 0.80%).
- Against the market: long side 0.72% a year (Sharpe 0.87), short side 0.09% (Sharpe 0.14; positive = its names lagged the market); long share 89%. Raw: long 2.44%, short -1.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.38% | 0.54 | 0.18 |
| mid | 29% | 0.23% | 0.30 | 0.18 |
| high | 24% | 0.19% | 0.33 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.038% | -4.7% | 541 |
| CHGO@2004-01-02 | BJRI | 0.030% | 3.7% | 1356 |
| GTT@2013-06-17 | GTT | -0.026% | -3.2% | 425 |
| TSLA@2010-06-29 | TSLA | -0.025% | -3.1% | 1303 |
| HEES@2006-01-31 | HEES | -0.023% | -2.8% | 1293 |
| CMN@2004-01-02 |  | 0.022% | 2.8% | 1287 |
| CIR@2004-01-02 | CIR | -0.022% | -2.7% | 1325 |
| GLOB@2014-07-18 | GLOB | 0.021% | 2.6% | 732 |
| AMHC@2004-01-02 | TVTY | 0.019% | 2.4% | 1356 |
| ISIS@2004-01-02 | IONS | -0.019% | -2.4% | 1356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1474% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00090 | 112.2% | 0.1014% | 1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00104 | 87.3% | -0.0907% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00053 | 170.8% | 0.0901% | 1.1% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00135 | 65.8% | 0.0887% | 1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00106 | 82.2% | 0.0870% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00080 | 99.8% | 0.0797% | 1.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00143 | -52.9% | 0.0758% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00033 | 230.9% | 0.0756% | 0.9% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.00198 | -38.2% | 0.0756% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.41% against 0.39%).
- Against the market: long side 0.31% a year (Sharpe 0.68), short side 0.08% (Sharpe 0.21; positive = its names lagged the market); long share 80%. Raw: long 0.11%, short 0.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.16% | 0.42 | 0.04 |
| mid | 49% | 0.19% | 0.47 | 0.04 |
| high | 11% | 0.04% | 0.14 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MFRM@2011-11-18 |  | -0.016% | -4.1% | 91 |
| MDCO@2004-01-02 |  | -0.012% | -3.2% | 251 |
| ARO@2004-01-02 | ARO | 0.011% | 2.9% | 74 |
| WIX@2013-11-06 | WIX | 0.011% | 2.9% | 165 |
| CPHD@2004-01-02 |  | 0.011% | 2.9% | 153 |
| MRC@2012-04-12 | MRC | -0.011% | -2.8% | 186 |
| TRGP@2010-12-07 | TRGP | 0.011% | 2.8% | 284 |
| AER@2006-11-21 | AER | 0.011% | 2.7% | 310 |
| NVAX@2004-01-02 | NVAX | -0.011% | -2.7% | 121 |
| HTI@2004-11-01 | HALO | 0.010% | 2.5% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00129 | 114.4% | -0.1474% | -3.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00080 | 99.8% | 0.0797% | 2.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00143 | -52.9% | 0.0758% | 1.9% |  |
| 2016-03-07 | AVAN@2008-04-07 | CLDX | 0.00139 | -53.7% | -0.0747% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00060 | 119.6% | -0.0716% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00044 | 151.2% | -0.0666% | -1.7% |  |
| 2012-08-02 | ARO@2004-01-02 | ARO | -0.00186 | -32.8% | 0.0609% | 1.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00078 | -75.9% | 0.0594% | 1.5% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.00135 | 43.1% | 0.0582% | 1.5% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00109 | -52.5% | -0.0571% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.61 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **64,311**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
