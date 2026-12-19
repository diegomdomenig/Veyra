# r2_ma63_subindustry_etf_momentum__w21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: spread sums over 21 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.64 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.35 / -0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 13% / 1% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.91 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.44% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.70 | -0.67 |
| residual Sharpe after momentum and reversal | -0.64 | -0.52 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.41 |
| rank IC x 100 | -0.19 | -0.25 |
| IC t-stat | -1.91 | -1.86 |
| P&L t-stat, gross, unsmoothed | -2.19 | -2.25 |
| Sharpe, gross, best-net half-life | -0.34 | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.34 | **-0.64** | 0.25 | -0.03 | 0.36 |
| unsmoothed (h0) | -0.70 | -0.51 | 0.05 | -0.18 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | -0.00 | 0.00 | 0.00 | -0.10 | 0.52 | 0.06 | 0.09 | 0.22 | -0.20 | -0.21 | -0.16 | -0.10 | 0.11 | 0.35 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.25 | -0.70 | -6.01% | 4.46% | 35.4% |
| 2 | -2.10 | -0.86 | -3.84% | 2.01% | 15.9% |
| 5 | -1.80 | -0.89 | -3.27% | 1.40% | 11.1% |
| 10 | -1.52 | -0.80 | -2.80% | 1.08% | 8.6% |
| 20 | -1.19 | -0.62 | -2.23% | 0.83% | 6.6% |
| 40 | -0.90 | -0.43 | -1.70% | 0.63% | 5.0% |
| 60 | -0.76 | -0.34 | -1.44% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.17 | -0.17 | -0.18 | -0.14 | -0.11 | -0.17 | -0.21 | -0.19 | -0.20 | -0.11 | -0.09 | -0.04 | -0.10 | -0.16 | -0.13 | -0.10 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.84 | -1.35 | 1.01 | -3.03 | -0.84 | -1.35 |
| 2013 | -0.58 | -1.26 | -1.99 | -2.72 | -7.23 | -1.26 | -1.99 |
| 2014 | -0.06 | -0.62 | -1.38 | -0.23 | -4.23 | -0.62 | -1.38 |
| 2015 | 0.17 | 0.86 | 0.47 | 0.38 | -2.03 | 0.86 | 0.47 |
| 2016 | -0.22 | -1.13 | -1.64 | -0.12 | -2.84 | -1.13 | -1.64 |
| 2017 | -0.29 | 0.41 | -0.12 | -0.98 | -4.28 | 0.41 | -0.12 |
| 2018 | -0.19 | 0.17 | -0.29 | -1.89 | -5.48 | 0.17 | -0.29 |
| 2019 | -0.37 | -1.15 | -1.63 | -0.73 | -3.23 | -1.15 | -1.63 |
| 2020 | -0.01 | -0.79 | -1.06 | -1.19 | -2.64 | -0.79 | -1.06 |
| 2021 | -0.35 | 0.22 | -0.13 | -1.18 | -3.19 | 0.22 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.34

- Top 1% of name-days: 98% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.65% against -0.63%).
- Against the market: long side 0.12% a year (Sharpe 0.10), short side -0.76% (Sharpe -0.57; positive = its names lagged the market); long share -19%. Raw: long 8.00%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.12% | -0.13 | 0.30 |
| mid | 60% | -0.38% | -0.40 | 0.32 |
| high | 22% | -0.14% | -0.12 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | 8.6% | 2285 |
| STRP@2013-08-01 |  | 0.038% | -6.0% | 248 |
| TSLA@2010-06-29 | TSLA | 0.032% | -5.0% | 2328 |
| RUBI@2014-04-02 | MGNI | 0.032% | -5.0% | 627 |
| ACHN@2006-10-26 |  | 0.031% | -4.9% | 881 |
| ABFS@2004-01-02 | ARCB | 0.031% | -4.8% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.031% | 4.8% | 2096 |
| COWN@2006-07-13 | COWN | -0.030% | 4.8% | 442 |
| HII@2011-03-31 | HII | -0.029% | 4.6% | 2139 |
| SN@2011-12-14 | SN | -0.028% | 4.3% | 798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00168 | 151.2% | 0.2536% | -4.0% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00268 | 57.1% | 0.1530% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1447% | 2.3% |  |
| 2020-04-06 | MCRI@2004-01-02 | MCRI | -0.00847 | 16.8% | -0.1420% | 2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00163 | 83.0% | -0.1352% | 2.1% |  |
| 2020-10-29 | TCDA@2018-06-28 | TCDA | -0.00246 | -47.2% | 0.1158% | -1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00146 | 72.5% | -0.1056% | 1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00107 | 92.7% | -0.0993% | 1.6% |  |
| 2020-02-19 | SSTI@2017-06-07 | SSTI | 0.00298 | 32.6% | 0.0971% | -1.5% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00202 | 47.9% | 0.0967% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.70

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.70 (return a year -1.27% against -1.30%).
- Against the market: long side -0.33% a year (Sharpe -0.24), short side -0.96% (Sharpe -0.76; positive = its names lagged the market); long share 26%. Raw: long 7.54%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.61% | -0.71 | 0.29 |
| mid | 14% | -0.18% | -0.21 | 0.32 |
| high | 39% | -0.50% | -0.46 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.041% | -3.1% | 1509 |
| TCBI@2004-01-02 | TCBI | 0.029% | -2.2% | 2517 |
| GME@2004-01-02 | GME | -0.026% | 2.0% | 2285 |
| FSLR@2006-11-17 | FSLR | -0.025% | 1.9% | 2517 |
| CVM@2004-01-02 | CVM | -0.025% | 1.9% | 270 |
| OIS@2004-01-02 | OIS | -0.024% | 1.9% | 2075 |
| ARC@2004-02-12 | HTH | -0.024% | 1.8% | 2517 |
| TRS@2007-05-18 | TRS | -0.023% | 1.8% | 2307 |
| DK@2006-05-04 | DK | 0.023% | -1.8% | 2517 |
| CE@2005-01-21 | CE | 0.023% | -1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1368% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00109 | 124.5% | -0.1358% | 1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00159 | 83.0% | -0.1323% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00117 | 112.2% | -0.1315% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00137 | 92.6% | -0.1269% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00127 | 96.0% | 0.1223% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00119 | 98.0% | -0.1170% | 0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00128 | 91.1% | 0.1167% | -0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00124 | -92.8% | 0.1147% | -0.9% | yes |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.00334 | -33.4% | 0.1116% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.11 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **84,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
