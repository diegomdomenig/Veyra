# r2_ma63_subindustry_etf_momentum__oos_card11

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, the card's eleven industry ETFs only.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.09 |
| residual Sharpe after momentum and reversal | 0.14 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.17 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 0.91 | 0.93 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.28 |
| Sharpe, gross, best-net half-life | 0.15 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.14** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.11 | 0.15 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.02 | -0.01 | 0.03 | -0.04 | 0.11 | 0.08 | -0.16 | 0.17 | -0.02 | 0.04 | -0.07 | 0.07 | -0.01 | 0.11 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 0.11 | -2.00% | 1.94% | 15.4% |
| 2 | -0.55 | 0.09 | -0.97% | 0.87% | 6.9% |
| 5 | -0.43 | 0.06 | -0.75% | 0.61% | 4.8% |
| 10 | -0.35 | 0.06 | -0.62% | 0.47% | 3.8% |
| 20 | -0.29 | 0.08 | -0.50% | 0.39% | 3.1% |
| 40 | -0.22 | 0.12 | -0.38% | 0.33% | 2.6% |
| 60 | -0.18 | 0.15 | -0.31% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.11 | 0.12 | 0.08 | 0.09 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.05 | 0.05 | 0.06 | 0.04 | 0.03 | 0.02 | 0.01 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.14 | -0.26 | -0.48 | -2.26 | 0.14 | -0.26 |
| 2013 | 0.02 | 0.64 | 0.17 | 0.06 | -1.58 | 0.64 | 0.17 |
| 2014 | 0.03 | -1.44 | -1.91 | -0.57 | -2.79 | -1.44 | -1.91 |
| 2015 | 0.25 | 0.32 | -0.08 | 0.99 | -0.43 | 0.32 | -0.08 |
| 2016 | -0.04 | 0.49 | 0.27 | -0.09 | -0.98 | 0.49 | 0.27 |
| 2017 | 0.24 | 1.24 | 0.78 | 0.12 | -1.57 | 1.24 | 0.78 |
| 2018 | -0.15 | 0.27 | -0.21 | -0.74 | -2.57 | 0.27 | -0.21 |
| 2019 | -0.09 | -0.46 | -0.94 | -0.84 | -2.45 | -0.46 | -0.94 |
| 2020 | 0.00 | -0.46 | -0.75 | 0.06 | -0.75 | -0.46 | -0.75 |
| 2021 | 0.50 | 0.71 | 0.46 | 1.34 | 0.40 | 0.71 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.33% against 0.25%).
- Against the market: long side 0.59% a year (Sharpe 0.45), short side -0.35% (Sharpe -0.28; positive = its names lagged the market); long share 246%. Raw: long 8.46%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.14% | 0.15 | 0.29 |
| mid | 4% | 0.01% | 0.01 | 0.32 |
| high | 39% | 0.10% | 0.10 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.039% | 15.3% | 2097 |
| QDEL@2004-01-02 | QDEL | -0.035% | -14.0% | 2517 |
| CWEI@2004-01-02 |  | 0.031% | 12.4% | 1340 |
| OMI@2004-01-02 | OMI | -0.031% | -12.3% | 2367 |
| LGIH@2013-11-07 | LGIH | 0.030% | 12.1% | 1131 |
| BCEI@2011-12-15 |  | -0.030% | -11.8% | 1149 |
| BYD@2004-01-02 | BYD | 0.030% | 11.7% | 2517 |
| CLB@2004-01-02 | CLB | 0.029% | 11.6% | 2517 |
| PII@2004-01-02 | PII | -0.028% | -11.0% | 2517 |
| SPR@2006-11-21 | SPR | -0.027% | -10.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1597% | -6.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00112 | 119.6% | -0.1338% | -5.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00075 | 170.8% | -0.1288% | -5.1% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00210 | -57.4% | 0.1206% | 4.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00275 | 43.1% | 0.1183% | 4.7% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00231 | -49.4% | 0.1143% | 4.5% |  |
| 2020-04-06 | MCRI@2004-01-02 | MCRI | 0.00658 | 16.8% | 0.1103% | 4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00119 | 87.7% | -0.1042% | -4.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00119 | 84.4% | 0.1003% | 4.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00131 | -75.9% | -0.0991% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -49% of the gross P&L (12% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.18% against 0.20%).
- Against the market: long side 0.46% a year (Sharpe 0.33), short side -0.27% (Sharpe -0.20; positive = its names lagged the market); long share 243%. Raw: long 8.33%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.04% | -0.04 | 0.29 |
| mid | 85% | 0.17% | 0.19 | 0.32 |
| high | 34% | 0.07% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.067% | -34.2% | 2517 |
| OMI@2004-01-02 | OMI | -0.039% | -19.7% | 2367 |
| SLB@2004-01-02 | SLB | -0.031% | -15.8% | 2517 |
| MNK@2013-07-01 | MNK | 0.031% | 15.6% | 858 |
| JBX@2004-01-02 | JACK | -0.030% | -15.4% | 2517 |
| AL@2011-04-19 | AL | -0.029% | -15.1% | 2013 |
| CLB@2004-01-02 | CLB | 0.029% | 14.6% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.028% | -14.2% | 2096 |
| BYD@2004-01-02 | BYD | 0.027% | 13.8% | 2517 |
| CNS@2004-08-13 | CNS | 0.027% | 13.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00425 | -37.6% | -0.1599% | -8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1517% | 7.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00131 | 92.8% | -0.1214% | -6.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00169 | -71.0% | 0.1198% | 6.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00247 | 47.9% | 0.1183% | 6.1% |  |
| 2020-03-09 | SLB@2004-01-02 | SLB | 0.00416 | -27.4% | -0.1141% | -5.8% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00180 | 56.9% | -0.1025% | -5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00104 | 97.6% | -0.1013% | -5.2% |  |
| 2012-10-17 | CYMI@2004-01-02 | CYMI | -0.00197 | 49.4% | -0.0973% | -5.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00144 | 65.8% | 0.0944% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.12 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **85,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
