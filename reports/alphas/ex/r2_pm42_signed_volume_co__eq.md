# r2_pm42_signed_volume_co__eq

Main with equal block weights.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | -0.01 |
| residual Sharpe after momentum and reversal | -0.14 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.10 |
| rank IC x 100 | 0.54 | 0.61 |
| IC t-stat | 3.61 | 3.00 |
| P&L t-stat, gross, unsmoothed | 0.73 | -0.02 |
| Sharpe, gross, best-net half-life | 0.32 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **-0.14** | 0.74 | 0.03 | 0.85 |
| unsmoothed (h0) | 0.23 | -0.46 | 0.70 | 0.01 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.17 | 0.02 | -0.03 | 0.00 | 0.88 | -0.05 | 0.47 | 0.12 | -0.37 | -0.40 | -0.25 | -0.30 | 0.34 | 0.85 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.90 | 0.23 | -6.29% | 6.79% | 53.9% |
| 2 | -0.50 | 0.19 | -1.83% | 2.27% | 18.0% |
| 5 | -0.18 | 0.19 | -0.70% | 1.16% | 9.2% |
| 10 | -0.05 | 0.19 | -0.21% | 0.70% | 5.5% |
| 20 | 0.03 | 0.22 | 0.10% | 0.46% | 3.7% |
| 40 | 0.10 | 0.27 | 0.38% | 0.36% | 2.9% |
| 60 | 0.16 | 0.32 | 0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.50 | 0.52 | 0.52 | 0.49 | 0.51 | 0.51 | 0.52 | 0.55 | 0.52 | 0.55 | 0.56 | 0.51 | 0.49 | 0.52 | 0.52 | 0.59 | 0.59 | 0.55 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.54 | 0.32 | 0.14 | -2.84 | 0.54 | 0.32 |
| 2013 | 0.20 | 0.47 | 0.20 | 0.27 | -3.58 | 0.47 | 0.20 |
| 2014 | 0.46 | -0.16 | -0.42 | 0.39 | -3.13 | -0.16 | -0.42 |
| 2015 | 1.53 | 1.56 | 1.42 | 1.24 | -0.49 | 1.56 | 1.42 |
| 2016 | -0.38 | -1.34 | -1.50 | -1.44 | -4.01 | -1.34 | -1.50 |
| 2017 | 0.89 | 0.96 | 0.76 | 1.33 | -1.22 | 0.96 | 0.76 |
| 2018 | 0.66 | 0.60 | 0.42 | 0.73 | -1.60 | 0.60 | 0.42 |
| 2019 | 0.05 | -0.73 | -0.89 | -0.90 | -3.06 | -0.73 | -0.89 |
| 2020 | 0.66 | 0.31 | 0.19 | -0.28 | -1.54 | 0.31 | 0.19 |
| 2021 | 0.95 | 1.05 | 0.91 | 1.21 | -0.93 | 1.05 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -82% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.20% against 1.17%).
- Against the market: long side 1.00% a year (Sharpe 0.53), short side 0.18% (Sharpe 0.09; positive = its names lagged the market); long share 85%. Raw: long 8.86%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.20% | -0.17 | 0.31 |
| mid | 71% | 0.83% | 0.52 | 0.34 |
| high | 46% | 0.54% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.056% | -4.8% | 1264 |
| NVAX@2004-01-02 | NVAX | 0.055% | 4.7% | 985 |
| ENPH@2012-03-30 | ENPH | 0.052% | 4.4% | 762 |
| HZNP@2011-07-28 | HZNP | 0.046% | 3.9% | 1993 |
| NVDA@2004-01-02 | NVDA | 0.044% | 3.7% | 2517 |
| ITMN@2004-01-02 |  | -0.042% | -3.6% | 691 |
| EHTH@2006-10-13 | EHTH | 0.041% | 3.5% | 1824 |
| RNG@2013-09-27 | RNG | 0.041% | 3.5% | 1389 |
| WLT@2004-01-02 | WLT | 0.040% | 3.4% | 670 |
| LSCC@2004-01-02 | LSCC | 0.040% | 3.4% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00181 | 170.8% | -0.3087% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00171 | 145.0% | 0.2477% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00124 | 193.5% | -0.2399% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00126 | 146.0% | -0.1838% | -1.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00205 | -85.4% | -0.1748% | -1.5% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1562% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00166 | 87.7% | -0.1453% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1377% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1283% | -1.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00185 | 69.2% | 0.1278% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -165% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.66% against 0.75%).
- Against the market: long side 0.85% a year (Sharpe 0.52), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 111%. Raw: long 8.71%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.33% | -0.31 | 0.32 |
| mid | 82% | 0.62% | 0.44 | 0.33 |
| high | 61% | 0.46% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.049% | 6.5% | 985 |
| NVDA@2004-01-02 | NVDA | 0.039% | 5.2% | 2517 |
| SIG@2004-11-16 | SIG | 0.038% | 5.1% | 2517 |
| ARIA@2004-01-02 |  | 0.035% | 4.7% | 1257 |
| HZNP@2011-07-28 | HZNP | 0.035% | 4.6% | 1993 |
| RNG@2013-09-27 | RNG | 0.034% | 4.4% | 1389 |
| PENN@2004-01-02 | PENN | 0.033% | 4.4% | 2517 |
| UIS@2004-01-02 | UIS | -0.031% | -4.2% | 2517 |
| TUP@2004-01-02 | TUP | 0.030% | 4.0% | 2368 |
| PTLA@2013-05-22 |  | -0.030% | -4.0% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00130 | 172.2% | 0.2237% | 3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00133 | 145.0% | 0.1927% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00145 | 130.0% | -0.1891% | -2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00095 | 170.8% | -0.1622% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1353% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1269% | -1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1217% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00146 | 83.0% | -0.1212% | -1.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00164 | 72.9% | 0.1196% | 1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00133 | 87.7% | -0.1164% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.58 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **36,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
