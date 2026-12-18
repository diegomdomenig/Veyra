# r2_ma4_credit_leads_equity__lagf

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: lag-beta forecast: per-stock slopes of e on the credit factor 2, 3 and 4-6 sessions earlier, shrunk to the SIC2 median, applied to the last sessions' credit moves.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.36 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.36 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.85 |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -3.87 |
| annual return, net of 5 bps | -1.87% |
| daily turnover | 15.9% |
| cost-model cost a year | 5.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.21 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.11 |
| residual Sharpe after momentum and reversal | 0.36 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.26 |
| rank IC x 100 | 0.04 | -0.01 |
| IC t-stat | 0.61 | -0.08 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.35 |
| Sharpe, gross, best-net half-life | 0.29 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.40 | -1.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.33 | **0.36** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.03 | -0.00 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.15 | 0.11 | 0.02 | -0.07 | 0.01 | 0.19 | 0.04 | 0.10 | 0.06 | -0.10 | -0.16 | -0.11 | -0.15 | 0.08 | 0.08 | -1.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.83 | -0.03 | -15.08% | 14.80% | 117.5% |
| 2 | -7.47 | 0.09 | -9.52% | 9.38% | 74.4% |
| 5 | -5.28 | 0.29 | -6.73% | 6.85% | 54.4% |
| 10 | -3.85 | 0.33 | -4.91% | 5.07% | 40.3% |
| 20 | -2.75 | 0.28 | -3.59% | 3.69% | 29.3% |
| 40 | -1.79 | 0.25 | -2.44% | 2.53% | 20.1% |
| 60 | -1.40 | 0.29 | -1.87% | 2.01% | 15.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | 0.01 | 0.07 | 0.13 | 0.01 | 0.03 | 0.01 | 0.06 | -0.06 | -0.13 | -0.05 | -0.01 | 0.12 | -0.04 | -0.12 | 0.05 | 0.06 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.15 | -7.87 | -0.76 | -16.74 | -1.08 | -3.41 |
| 2013 | 0.39 | 0.75 | -5.56 | 1.43 | -17.46 | 2.02 | -0.42 |
| 2014 | -0.04 | -0.45 | -5.96 | -0.74 | -14.63 | 0.28 | -1.85 |
| 2015 | -0.10 | -0.86 | -4.96 | -1.75 | -12.26 | 0.19 | -1.57 |
| 2016 | 0.03 | 1.81 | -2.74 | 0.44 | -13.19 | 1.16 | -0.77 |
| 2017 | 0.03 | 0.23 | -4.47 | 0.16 | -13.90 | 0.52 | -1.19 |
| 2018 | -0.13 | -1.64 | -6.54 | -1.46 | -16.16 | -1.88 | -3.98 |
| 2019 | 0.03 | 0.19 | -3.53 | 0.57 | -11.36 | 0.14 | -1.05 |
| 2020 | 0.05 | 2.24 | -0.52 | 0.35 | -6.53 | 1.34 | 0.38 |
| 2021 | 0.23 | 0.43 | -2.94 | 1.01 | -8.85 | -0.32 | -2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.33

- Top 1% of name-days: 95% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.45% against 0.42%).
- Against the market: long side 0.78% a year (Sharpe 0.73), short side -0.37% (Sharpe -0.33; positive = its names lagged the market); long share 190%. Raw: long 8.65%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.05% | 0.07 | 0.31 |
| mid | 67% | 0.28% | 0.37 | 0.33 |
| high | 20% | 0.08% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.047% | 11.3% | 1136 |
| XEC@2004-01-02 |  | 0.043% | 10.4% | 2475 |
| AMC@2013-12-18 | AMC | 0.038% | 9.1% | 1173 |
| PBF@2012-12-13 | PBF | 0.035% | 8.4% | 1658 |
| TSRO@2012-06-28 |  | -0.034% | -8.1% | 1089 |
| SGEN@2004-01-02 | SGEN | 0.032% | 7.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -7.1% | 1257 |
| INGN@2014-02-14 | INGN | -0.029% | -7.1% | 1299 |
| BLUE@2013-06-19 | BLUE | 0.029% | 6.9% | 1551 |
| FD@2004-01-02 | M | -0.028% | -6.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.02057 | 22.5% | 0.4636% | 11.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00972 | -41.2% | 0.4003% | 9.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00486 | 55.9% | -0.2716% | -6.5% |  |
| 2017-01-12 | AAOI@2013-09-26 | AAOI | 0.00642 | 31.4% | 0.2018% | 4.9% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.01689 | -11.1% | -0.1881% | -4.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00145 | 119.6% | -0.1730% | -4.2% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.00438 | -39.4% | 0.1726% | 4.2% |  |
| 2014-03-04 | GLUU@2007-03-22 | GLUU | 0.03018 | 5.4% | 0.1636% | 3.9% |  |
| 2015-07-02 | AHS@2004-01-02 | AHS | -0.03091 | -5.1% | 0.1584% | 3.8% |  |
| 2021-02-03 | AMC@2013-12-18 | AMC | -0.01035 | 14.7% | -0.1523% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 387% of the gross P&L (12% of the absolute contributions); top 10 names: -708%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.04% against -0.03%).
- Against the market: long side 0.70% a year (Sharpe 0.64), short side -0.74% (Sharpe -0.66; positive = its names lagged the market); long share -1711%. Raw: long 8.57%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -459% | 0.15% | 0.18 | 0.31 |
| mid | -261% | 0.08% | 0.11 | 0.33 |
| high | 819% | -0.27% | -0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XEC@2004-01-02 |  | 0.033% | -100.7% | 2475 |
| DK@2006-05-04 | DK | 0.032% | -99.5% | 2517 |
| BCEI@2011-12-15 |  | 0.031% | -94.0% | 1275 |
| CLR@2007-05-15 | CLR | 0.030% | -93.7% | 2517 |
| OEH@2004-01-02 |  | 0.030% | -92.8% | 1843 |
| MRO@2004-01-02 | MRO | -0.027% | 82.0% | 2454 |
| FNC@2004-01-02 | SSB | 0.026% | -79.0% | 1574 |
| TMHC@2013-04-10 | TMHC | 0.025% | -77.2% | 1593 |
| CVNA@2017-04-28 | CVNA | 0.025% | -76.9% | 585 |
| RTRX@2014-01-10 | TVTX | 0.025% | -76.0% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00096 | 170.8% | -0.1640% | 50.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1457% | 44.8% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00192 | 59.1% | -0.1133% | 34.9% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00163 | 69.1% | -0.1129% | 34.7% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.00285 | -38.2% | 0.1090% | -33.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1070% | 32.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00112 | -89.9% | -0.1007% | 31.0% | yes |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00151 | 65.2% | -0.0984% | 30.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00090 | 108.0% | 0.0970% | -29.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00210 | -44.4% | 0.0933% | -28.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **14,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
