# r2_ma63_subindustry_etf_momentum__oos_w63

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, spread sums over 63 sessions.

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.28 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 12% / 208% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.16 |
| residual Sharpe after momentum and reversal | -0.28 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.09 |
| rank IC x 100 | -0.04 | 0.05 |
| IC t-stat | -0.54 | 0.44 |
| P&L t-stat, gross, unsmoothed | -1.23 | -0.53 |
| Sharpe, gross, best-net half-life | -0.04 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **-0.28** | 0.19 | -0.00 | 0.29 |
| unsmoothed (h0) | -0.37 | -0.42 | 0.12 | -0.06 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.09 | 0.03 | -0.01 | -0.01 | -0.05 | 0.47 | 0.00 | 0.08 | 0.17 | -0.18 | -0.16 | -0.14 | -0.09 | 0.11 | 0.27 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.22 | -0.37 | -3.55% | 2.70% | 21.4% |
| 2 | -1.28 | -0.38 | -2.04% | 1.18% | 9.4% |
| 5 | -1.06 | -0.40 | -1.68% | 0.80% | 6.3% |
| 10 | -0.90 | -0.36 | -1.43% | 0.61% | 4.9% |
| 20 | -0.71 | -0.25 | -1.14% | 0.49% | 3.9% |
| 40 | -0.54 | -0.13 | -0.86% | 0.40% | 3.2% |
| 60 | -0.43 | -0.04 | -0.68% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.05 | -0.04 | -0.04 | -0.03 | -0.02 | -0.03 | -0.04 | -0.04 | -0.06 | -0.06 | -0.05 | -0.04 | -0.03 | -0.06 | -0.05 | -0.06 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.43 | -0.85 | -0.47 | -2.78 | -0.43 | -0.85 |
| 2013 | -0.23 | -0.01 | -0.58 | -1.72 | -4.56 | -0.01 | -0.58 |
| 2014 | 0.07 | -1.17 | -1.77 | -0.33 | -3.23 | -1.17 | -1.77 |
| 2015 | 0.49 | 1.47 | 1.09 | 1.05 | -0.82 | 1.47 | 1.09 |
| 2016 | -0.13 | -1.38 | -1.80 | -0.40 | -2.58 | -1.38 | -1.80 |
| 2017 | -0.09 | -0.16 | -0.61 | -0.82 | -2.79 | -0.16 | -0.61 |
| 2018 | -0.28 | 0.55 | 0.13 | -1.58 | -3.76 | 0.55 | 0.13 |
| 2019 | -0.17 | -1.08 | -1.55 | -0.54 | -2.71 | -1.08 | -1.55 |
| 2020 | 0.33 | 0.56 | 0.28 | 0.22 | -0.91 | 0.56 | 0.28 |
| 2021 | -0.21 | 0.09 | -0.23 | -0.48 | -1.81 | 0.09 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: 180% of the gross P&L (12% of the absolute contributions); top 10 names: 208%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.06%).
- Against the market: long side 0.44% a year (Sharpe 0.38), short side -0.52% (Sharpe -0.40; positive = its names lagged the market); long share -560%. Raw: long 8.32%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.01% | -0.01 | 0.29 |
| mid | 147% | -0.09% | -0.11 | 0.32 |
| high | -57% | 0.04% | 0.04 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | 75.1% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.036% | -59.0% | 2265 |
| UNT@2004-01-02 | UNT | -0.032% | 51.9% | 1929 |
| XHR@2015-02-04 | XHR | -0.031% | 49.9% | 1110 |
| JAZZ@2007-06-01 | JAZZ | -0.029% | 47.1% | 2475 |
| HBAN@2004-01-02 | HBAN | 0.028% | -46.0% | 2517 |
| ALLY@2014-04-10 | ALLY | -0.028% | 45.6% | 1320 |
| RUBI@2014-04-02 | MGNI | 0.028% | -45.6% | 564 |
| AIR@2004-01-02 | AIR | -0.027% | 44.5% | 2517 |
| MANH@2004-01-02 | MANH | -0.027% | 44.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00134 | 112.2% | 0.1497% | -24.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1430% | -23.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00074 | 172.2% | 0.1278% | -20.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00130 | 97.6% | -0.1266% | 20.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00091 | 134.8% | -0.1223% | 19.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00248 | 47.9% | 0.1189% | -19.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00133 | 84.2% | -0.1120% | 18.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00160 | -60.9% | 0.0976% | -15.9% |  |
| 2015-10-22 | ENTA@2013-03-21 | ENTA | -0.00234 | -40.6% | 0.0950% | -15.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00113 | 83.0% | -0.0937% | 15.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.59% against -0.60%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side -0.58% (Sharpe -0.44; positive = its names lagged the market); long share 3%. Raw: long 7.85%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.17% | -0.20 | 0.29 |
| mid | 33% | -0.20% | -0.24 | 0.32 |
| high | 39% | -0.23% | -0.23 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.030% | 5.1% | 2517 |
| MGG@2004-01-02 | MGM | -0.030% | 5.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.029% | 4.9% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.028% | -4.8% | 2265 |
| PTEN@2004-01-02 | PTEN | -0.028% | 4.6% | 2096 |
| SPN@2004-01-02 | SPN | -0.027% | 4.6% | 1761 |
| BHI@2004-01-02 | BKR | -0.027% | 4.6% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.026% | -4.4% | 1446 |
| CNO@2004-01-02 | CNO | -0.026% | 4.3% | 2517 |
| EVR@2006-08-11 | EVR | -0.026% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00131 | 97.6% | 0.1274% | -2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00142 | 83.0% | -0.1181% | 2.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00121 | 92.6% | -0.1125% | 1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1090% | -1.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00139 | 78.7% | -0.1090% | 1.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00122 | 88.3% | 0.1078% | -1.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00145 | -66.0% | -0.0959% | 1.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00090 | 106.0% | 0.0954% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00051 | 170.8% | 0.0875% | -1.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00095 | 92.4% | -0.0874% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.14 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **85,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
