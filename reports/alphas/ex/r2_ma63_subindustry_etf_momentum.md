# r2_ma63_subindustry_etf_momentum

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: every available industry ETF, spread sums over rows t-126 .. t-1 (the catalogue's main).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.31 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -215% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.45 |
| residual Sharpe after momentum and reversal | -0.31 | -0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.24 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.22 | 0.29 |
| P&L t-stat, gross, unsmoothed | -1.07 | -1.39 |
| Sharpe, gross, best-net half-life | 0.06 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.31** | 0.39 | -0.02 | 0.59 |
| unsmoothed (h0) | -0.34 | -0.58 | 0.31 | -0.11 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.06 | -0.03 | 0.03 | -0.06 | 0.69 | 0.04 | 0.17 | 0.16 | -0.26 | -0.30 | -0.22 | -0.19 | 0.18 | 0.54 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.34 | -2.93% | 1.91% | 15.1% |
| 2 | -0.76 | -0.26 | -1.71% | 0.88% | 6.9% |
| 5 | -0.62 | -0.24 | -1.40% | 0.61% | 4.9% |
| 10 | -0.53 | -0.21 | -1.21% | 0.48% | 3.8% |
| 20 | -0.42 | -0.14 | -0.95% | 0.39% | 3.1% |
| 40 | -0.28 | -0.02 | -0.64% | 0.33% | 2.6% |
| 60 | -0.18 | 0.06 | -0.43% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.04 | 0.07 | 0.07 | 0.07 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.10 | 0.12 | 0.10 | 0.11 | 0.10 | 0.10 | 0.12 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.51 | -0.80 | -1.57 | -2.89 | -0.51 | -0.80 |
| 2013 | -0.42 | 0.12 | -0.35 | -1.92 | -3.78 | 0.12 | -0.35 |
| 2014 | 0.18 | 0.02 | -0.43 | 0.26 | -1.78 | 0.02 | -0.43 |
| 2015 | 0.83 | 1.65 | 1.45 | 1.58 | 0.78 | 1.65 | 1.45 |
| 2016 | -0.33 | -1.53 | -1.76 | -1.87 | -3.14 | -1.53 | -1.76 |
| 2017 | 0.02 | 0.10 | -0.23 | -0.51 | -1.81 | 0.10 | -0.23 |
| 2018 | 0.35 | 0.89 | 0.63 | 0.46 | -0.55 | 0.89 | 0.63 |
| 2019 | -0.27 | -0.77 | -1.01 | -1.18 | -2.13 | -0.77 | -1.01 |
| 2020 | 0.21 | 0.20 | 0.02 | -0.50 | -1.00 | 0.20 | 0.02 |
| 2021 | -0.01 | 0.17 | -0.06 | 0.28 | -0.43 | 0.17 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -215% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.13% against 0.14%).
- Against the market: long side 0.47% a year (Sharpe 0.36), short side -0.34% (Sharpe -0.21; positive = its names lagged the market); long share 367%. Raw: long 8.34%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.10% | 0.10 | 0.29 |
| mid | -139% | -0.19% | -0.19 | 0.32 |
| high | 168% | 0.23% | 0.17 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.043% | -31.4% | 2285 |
| AIR@2004-01-02 | AIR | -0.038% | -28.2% | 2517 |
| BYD@2004-01-02 | BYD | 0.031% | 22.9% | 2517 |
| EXXI@2007-08-01 | EXXI | 0.031% | 22.6% | 733 |
| CGNX@2004-01-02 | CGNX | 0.029% | 21.6% | 2517 |
| ARIA@2004-01-02 |  | 0.029% | 21.0% | 1173 |
| XHR@2015-02-04 | XHR | -0.028% | -20.8% | 1173 |
| UPL@2004-01-02 | UPL | 0.028% | 20.6% | 985 |
| BCEI@2011-12-15 |  | -0.027% | -20.0% | 1275 |
| COHR@2004-01-02 | COHR | 0.027% | 19.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1379% | -10.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1354% | 10.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00112 | 112.2% | 0.1251% | 9.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1180% | 8.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00154 | 72.9% | 0.1121% | 8.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00082 | 124.5% | 0.1025% | 7.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00075 | 134.8% | -0.1017% | -7.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00118 | 83.0% | -0.0981% | -7.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00115 | 84.2% | -0.0971% | -7.2% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00139 | -69.6% | -0.0965% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.79% against -0.77%).
- Against the market: long side -0.22% a year (Sharpe -0.16), short side -0.57% (Sharpe -0.37; positive = its names lagged the market); long share 28%. Raw: long 7.65%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.29% | -0.33 | 0.29 |
| mid | 26% | -0.20% | -0.21 | 0.32 |
| high | 36% | -0.28% | -0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.031% | 4.1% | 2517 |
| X@2004-01-02 | X | 0.031% | -4.0% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.029% | 3.8% | 2096 |
| AIR@2004-01-02 | AIR | -0.029% | 3.7% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.028% | -3.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.028% | -3.6% | 1173 |
| CLHB@2004-01-02 | CLH | -0.027% | 3.5% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.026% | -3.4% | 2517 |
| CLB@2004-01-02 | CLB | 0.026% | -3.4% | 2517 |
| FNF@2006-10-25 | FNF | -0.026% | 3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00175 | 83.0% | -0.1452% | 1.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00128 | 112.2% | 0.1431% | -1.9% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.00379 | -33.4% | 0.1269% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1254% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00120 | 95.2% | 0.1147% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00127 | -87.3% | -0.1109% | 1.4% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1090% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00069 | 151.2% | 0.1040% | -1.3% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.00203 | -48.8% | 0.0993% | -1.3% |  |
| 2020-03-16 | VVI@2004-01-02 | VVI | -0.00404 | -23.8% | 0.0963% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.05 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **84,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
