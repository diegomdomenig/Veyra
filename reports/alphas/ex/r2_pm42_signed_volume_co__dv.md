# r2_pm42_signed_volume_co__dv

Main with dollar volume in place of turnover.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 13% / 32% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.10 |
| residual Sharpe after momentum and reversal | -0.01 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.19 |
| rank IC x 100 | 0.59 | 0.66 |
| IC t-stat | 3.76 | 3.22 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.32 |
| Sharpe, gross, best-net half-life | 0.37 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **-0.01** | 0.83 | 0.02 | 0.91 |
| unsmoothed (h0) | 0.27 | -0.16 | 0.70 | -0.03 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.15 | 0.16 | 0.01 | -0.03 | -0.01 | 0.90 | -0.04 | 0.40 | 0.17 | -0.36 | -0.38 | -0.26 | -0.29 | 0.31 | 0.87 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.71 | 0.27 | -5.80% | 6.48% | 51.4% |
| 2 | -0.41 | 0.25 | -1.55% | 2.24% | 17.8% |
| 5 | -0.11 | 0.25 | -0.43% | 1.17% | 9.3% |
| 10 | 0.03 | 0.27 | 0.10% | 0.72% | 5.7% |
| 20 | 0.11 | 0.29 | 0.43% | 0.49% | 3.9% |
| 40 | 0.17 | 0.33 | 0.68% | 0.38% | 3.0% |
| 60 | 0.22 | 0.37 | 0.87% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.54 | 0.59 | 0.58 | 0.54 | 0.56 | 0.56 | 0.56 | 0.61 | 0.58 | 0.60 | 0.61 | 0.58 | 0.57 | 0.59 | 0.56 | 0.65 | 0.66 | 0.62 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.31 | 0.10 | -0.54 | -3.32 | 0.31 | 0.10 |
| 2013 | 0.26 | 0.42 | 0.16 | -0.03 | -3.54 | 0.42 | 0.16 |
| 2014 | 0.45 | -0.15 | -0.40 | 0.54 | -2.68 | -0.15 | -0.40 |
| 2015 | 1.52 | 1.46 | 1.32 | 1.16 | -0.49 | 1.46 | 1.32 |
| 2016 | -0.13 | -1.31 | -1.48 | -1.25 | -3.79 | -1.31 | -1.48 |
| 2017 | 0.85 | 0.95 | 0.77 | 1.26 | -1.07 | 0.95 | 0.77 |
| 2018 | 0.91 | 0.87 | 0.70 | 1.01 | -1.19 | 0.87 | 0.70 |
| 2019 | 0.19 | -0.76 | -0.91 | -0.71 | -2.81 | -0.76 | -0.91 |
| 2020 | 0.72 | 0.36 | 0.26 | -0.08 | -1.21 | 0.36 | 0.26 |
| 2021 | 1.03 | 1.46 | 1.32 | 1.42 | -0.59 | 1.46 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -73% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.41% against 1.46%).
- Against the market: long side 1.32% a year (Sharpe 0.64), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 90%. Raw: long 9.19%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.22% | -0.18 | 0.31 |
| mid | 63% | 0.92% | 0.55 | 0.34 |
| high | 52% | 0.76% | 0.41 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.071% | 4.9% | 985 |
| GME@2004-01-02 | GME | 0.063% | 4.3% | 2285 |
| NVDA@2004-01-02 | NVDA | 0.049% | 3.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.048% | 3.3% | 762 |
| HZNP@2011-07-28 | HZNP | 0.042% | 2.8% | 1993 |
| RNG@2013-09-27 | RNG | 0.039% | 2.7% | 1389 |
| EHTH@2006-10-13 | EHTH | 0.039% | 2.6% | 1824 |
| LSCC@2004-01-02 | LSCC | 0.037% | 2.5% | 1933 |
| WLT@2004-01-02 | WLT | 0.037% | 2.5% | 670 |
| AMD@2004-01-02 | AMD | 0.036% | 2.5% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2251% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00128 | 170.8% | -0.2184% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2027% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00127 | 134.8% | 0.1716% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1626% | 1.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00183 | -85.4% | -0.1561% | -1.1% | yes |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00222 | 62.5% | 0.1388% | 0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1375% | 0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00155 | 87.7% | -0.1363% | -0.9% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | 0.00270 | -50.3% | -0.1357% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -128% of the gross P&L (13% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.81% against 0.93%).
- Against the market: long side 1.08% a year (Sharpe 0.61), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 113%. Raw: long 8.93%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.23% | -0.21 | 0.31 |
| mid | 67% | 0.63% | 0.44 | 0.33 |
| high | 57% | 0.53% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 8.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.8% | 985 |
| NVDA@2004-01-02 | NVDA | 0.039% | 4.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.038% | 4.1% | 2331 |
| LL@2007-11-09 | LL | 0.037% | 4.0% | 2075 |
| ENPH@2012-03-30 | ENPH | 0.034% | 3.6% | 762 |
| PENN@2004-01-02 | PENN | 0.034% | 3.6% | 2517 |
| SAM@2004-01-02 | SAM | 0.032% | 3.4% | 2517 |
| TUP@2004-01-02 | TUP | 0.032% | 3.4% | 2368 |
| PRTA@2012-12-21 | PRTA | 0.031% | 3.4% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00123 | 172.2% | 0.2116% | 2.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00210 | 77.5% | 0.1632% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00125 | 130.0% | -0.1629% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00170 | 95.2% | 0.1619% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1558% | -1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00124 | 124.5% | 0.1546% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00122 | 103.9% | 0.1263% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1257% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00146 | 83.0% | -0.1212% | -1.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00135 | -86.4% | 0.1169% | 1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.60 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **36,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
