# r2_ma63_subindustry_etf_momentum__oos_w21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over 21 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.50 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.26 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 13% / -24% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.42 | -0.48 |
| residual Sharpe after momentum and reversal | -0.50 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.24 |
| rank IC x 100 | -0.12 | -0.17 |
| IC t-stat | -1.32 | -1.36 |
| P&L t-stat, gross, unsmoothed | -1.34 | -1.65 |
| Sharpe, gross, best-net half-life | -0.25 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.25 | **-0.50** | 0.20 | -0.01 | 0.28 |
| unsmoothed (h0) | -0.42 | -0.27 | 0.05 | -0.12 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.00 | -0.00 | -0.00 | -0.07 | 0.46 | 0.02 | 0.06 | 0.20 | -0.17 | -0.17 | -0.13 | -0.06 | 0.10 | 0.27 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.08 | -0.42 | -5.35% | 4.37% | 34.7% |
| 2 | -1.88 | -0.59 | -3.22% | 1.96% | 15.5% |
| 5 | -1.65 | -0.71 | -2.82% | 1.36% | 10.8% |
| 10 | -1.43 | -0.68 | -2.49% | 1.05% | 8.4% |
| 20 | -1.15 | -0.54 | -2.00% | 0.81% | 6.4% |
| 40 | -0.85 | -0.35 | -1.49% | 0.62% | 4.9% |
| 60 | -0.70 | -0.25 | -1.23% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.12 | -0.13 | -0.15 | -0.12 | -0.12 | -0.17 | -0.22 | -0.19 | -0.20 | -0.14 | -0.10 | -0.07 | -0.12 | -0.15 | -0.12 | -0.08 | -0.03 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.64 | -1.17 | 1.57 | -2.59 | -0.64 | -1.17 |
| 2013 | -0.52 | -1.51 | -2.25 | -2.36 | -6.64 | -1.51 | -2.25 |
| 2014 | 0.02 | -0.33 | -1.09 | 0.14 | -3.85 | -0.33 | -1.09 |
| 2015 | 0.21 | 1.06 | 0.62 | 0.73 | -1.82 | 1.06 | 0.62 |
| 2016 | -0.24 | -1.43 | -1.95 | -0.20 | -3.00 | -1.43 | -1.95 |
| 2017 | -0.24 | 0.61 | 0.07 | -1.03 | -4.36 | 0.61 | 0.07 |
| 2018 | -0.15 | 0.15 | -0.36 | -1.73 | -5.38 | 0.15 | -0.36 |
| 2019 | -0.24 | -0.88 | -1.41 | -0.39 | -3.12 | -0.88 | -1.41 |
| 2020 | 0.14 | -0.36 | -0.65 | -0.55 | -2.13 | -0.36 | -0.65 |
| 2021 | -0.24 | -0.07 | -0.42 | -0.89 | -2.89 | -0.07 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.25

- Top 1% of name-days: 114% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.45% against -0.44%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side -0.58% (Sharpe -0.46; positive = its names lagged the market); long share -31%. Raw: long 8.01%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.10% | -0.12 | 0.29 |
| mid | 60% | -0.26% | -0.29 | 0.32 |
| high | 17% | -0.08% | -0.07 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | 10.4% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.033% | -7.7% | 2307 |
| ACHN@2006-10-26 |  | 0.032% | -7.3% | 860 |
| PTEN@2004-01-02 | PTEN | -0.029% | 6.7% | 2096 |
| RUBI@2014-04-02 | MGNI | 0.029% | -6.6% | 606 |
| WFR@2004-01-02 | SUNE | 0.028% | -6.5% | 671 |
| ABFS@2004-01-02 | ARCB | 0.028% | -6.4% | 2517 |
| SAIL@2017-11-17 | SAIL | 0.027% | -6.2% | 459 |
| JAZZ@2007-06-01 | JAZZ | -0.027% | 6.2% | 2517 |
| SNX@2004-01-02 | SNX | 0.027% | -6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00102 | 124.5% | 0.1271% | -2.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00153 | 83.0% | -0.1270% | 2.9% |  |
| 2015-10-22 | ENTA@2013-03-21 | ENTA | -0.00288 | -40.6% | 0.1171% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00086 | 134.8% | -0.1165% | 2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00130 | -87.3% | -0.1137% | 2.6% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00095 | 112.2% | 0.1065% | -2.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00146 | 72.5% | -0.1062% | 2.4% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.00329 | -30.5% | 0.1003% | -2.3% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00209 | 47.9% | 0.1003% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.0992% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.70% against -0.73%).
- Against the market: long side 0.15% a year (Sharpe 0.11), short side -0.88% (Sharpe -0.69; positive = its names lagged the market); long share -21%. Raw: long 8.02%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | -0.48% | -0.57 | 0.29 |
| mid | 1% | -0.00% | -0.01 | 0.32 |
| high | 33% | -0.24% | -0.23 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.042% | -5.8% | 1488 |
| OIS@2004-01-02 | OIS | -0.029% | 4.0% | 2075 |
| HAL@2004-01-02 | HAL | -0.026% | 3.5% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.025% | 3.4% | 2517 |
| DK@2006-05-04 | DK | 0.024% | -3.3% | 2517 |
| LM@2004-01-02 |  | 0.023% | -3.2% | 2181 |
| Z@2011-07-20 | Z | 0.023% | -3.2% | 2055 |
| KEY@2004-01-02 | KEY | -0.023% | 3.1% | 2517 |
| CVM@2004-01-02 | CVM | -0.022% | 3.1% | 249 |
| ATW@2004-01-02 |  | -0.022% | 3.0% | 1469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1938% | 2.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00174 | 92.6% | -0.1608% | 2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00141 | 91.1% | 0.1287% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00149 | 83.0% | -0.1238% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00123 | 98.0% | -0.1210% | 1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00085 | 124.5% | -0.1055% | 1.4% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.00213 | -48.8% | 0.1042% | -1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00106 | 96.0% | 0.1013% | -1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0957% | 1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00102 | 86.9% | 0.0890% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **85,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
