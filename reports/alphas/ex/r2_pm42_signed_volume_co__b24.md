# r2_pm42_signed_volume_co__b24

Main on blocks 2-25 (two years), weights 26-j.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 3.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | -0.03 |
| residual Sharpe after momentum and reversal | -0.14 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.07 |
| rank IC x 100 | 0.58 | 0.66 |
| IC t-stat | 3.60 | 3.10 |
| P&L t-stat, gross, unsmoothed | 0.65 | -0.10 |
| Sharpe, gross, best-net half-life | 0.31 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **-0.14** | 0.73 | 0.04 | 0.82 |
| unsmoothed (h0) | 0.20 | -0.49 | 0.71 | 0.02 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.18 | 0.02 | -0.03 | -0.01 | 0.86 | -0.06 | 0.52 | 0.11 | -0.38 | -0.41 | -0.26 | -0.33 | 0.35 | 0.85 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | 0.20 | -6.60% | 7.05% | 55.9% |
| 2 | -0.49 | 0.18 | -1.87% | 2.30% | 18.3% |
| 5 | -0.16 | 0.20 | -0.64% | 1.16% | 9.2% |
| 10 | -0.02 | 0.22 | -0.08% | 0.69% | 5.5% |
| 20 | 0.06 | 0.24 | 0.24% | 0.45% | 3.6% |
| 40 | 0.12 | 0.28 | 0.45% | 0.34% | 2.7% |
| 60 | 0.16 | 0.31 | 0.58% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.53 | 0.57 | 0.57 | 0.54 | 0.57 | 0.58 | 0.59 | 0.63 | 0.60 | 0.63 | 0.60 | 0.55 | 0.55 | 0.58 | 0.56 | 0.63 | 0.63 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.37 | 0.16 | -0.47 | -3.42 | 0.37 | 0.16 |
| 2013 | 0.13 | 0.01 | -0.25 | -0.22 | -4.10 | 0.01 | -0.25 |
| 2014 | 0.37 | -0.34 | -0.59 | 0.20 | -3.34 | -0.34 | -0.59 |
| 2015 | 1.52 | 1.67 | 1.53 | 1.31 | -0.47 | 1.67 | 1.53 |
| 2016 | -0.32 | -1.24 | -1.39 | -1.23 | -3.64 | -1.24 | -1.39 |
| 2017 | 0.89 | 1.02 | 0.83 | 1.26 | -1.31 | 1.02 | 0.83 |
| 2018 | 0.80 | 0.70 | 0.53 | 0.90 | -1.42 | 0.70 | 0.53 |
| 2019 | 0.35 | -0.49 | -0.65 | -0.51 | -2.74 | -0.49 | -0.65 |
| 2020 | 0.78 | 0.33 | 0.22 | -0.20 | -1.46 | 0.33 | 0.22 |
| 2021 | 1.02 | 0.91 | 0.78 | 1.00 | -1.14 | 0.91 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -121% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.21% against 1.15%).
- Against the market: long side 1.11% a year (Sharpe 0.61), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.98%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.22% | -0.19 | 0.30 |
| mid | 72% | 0.83% | 0.55 | 0.33 |
| high | 47% | 0.53% | 0.29 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.064% | 5.6% | 758 |
| NVAX@2004-01-02 | NVAX | 0.062% | 5.4% | 985 |
| AMC@2013-12-18 | AMC | -0.054% | -4.7% | 1054 |
| ITMN@2004-01-02 |  | -0.051% | -4.5% | 691 |
| NVDA@2004-01-02 | NVDA | 0.050% | 4.3% | 2517 |
| WLT@2004-01-02 | WLT | 0.049% | 4.2% | 670 |
| LSCC@2004-01-02 | LSCC | 0.047% | 4.1% | 1854 |
| RNG@2013-09-27 | RNG | 0.046% | 4.0% | 1179 |
| AMD@2004-01-02 | AMD | 0.042% | 3.6% | 1532 |
| HZNP@2011-07-28 | HZNP | 0.040% | 3.5% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00199 | 170.8% | -0.3391% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00179 | 145.0% | 0.2600% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00130 | 193.5% | -0.2507% | -2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00203 | 95.2% | -0.1932% | -1.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00215 | -85.4% | -0.1832% | -1.6% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00100 | 172.2% | 0.1730% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1682% | 1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00177 | 87.7% | -0.1549% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00143 | 108.0% | 0.1543% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 130.4% | -0.1494% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: -211% of the gross P&L (13% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.62% against 0.69%).
- Against the market: long side 0.95% a year (Sharpe 0.58), short side -0.25% (Sharpe -0.12; positive = its names lagged the market); long share 135%. Raw: long 8.82%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.27% | -0.26 | 0.30 |
| mid | 87% | 0.61% | 0.43 | 0.33 |
| high | 52% | 0.36% | 0.21 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.059% | 8.5% | 985 |
| TSLA@2010-06-29 | TSLA | 0.043% | 6.1% | 2206 |
| SIG@2004-11-16 | SIG | 0.040% | 5.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.040% | 5.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.038% | 5.5% | 758 |
| RNG@2013-09-27 | RNG | 0.038% | 5.5% | 1179 |
| LSCC@2004-01-02 | LSCC | 0.036% | 5.2% | 1854 |
| HZNP@2011-07-28 | HZNP | 0.036% | 5.2% | 1933 |
| GME@2004-01-02 | GME | 0.036% | 5.1% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.035% | 5.1% | 1474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00132 | 172.2% | 0.2281% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00157 | 145.0% | 0.2277% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00128 | 170.8% | -0.2180% | -3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00145 | 124.5% | 0.1808% | 2.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00193 | 72.9% | 0.1405% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00151 | 87.7% | -0.1322% | -1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00110 | 114.4% | -0.1260% | -1.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00155 | 81.1% | -0.1254% | -1.8% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00178 | 69.6% | 0.1241% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 130.4% | -0.1230% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.64 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **37,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
