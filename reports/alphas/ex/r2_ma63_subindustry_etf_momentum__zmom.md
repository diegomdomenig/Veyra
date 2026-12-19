# r2_ma63_subindustry_etf_momentum__zmom

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: each spread's sum over its 252-session sd x sqrt 126 (risk-adjusted trend).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -270% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.40 |
| residual Sharpe after momentum and reversal | -0.30 | -0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.26 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.49 | 0.51 |
| P&L t-stat, gross, unsmoothed | -0.89 | -1.28 |
| Sharpe, gross, best-net half-life | 0.06 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.30** | 0.36 | -0.02 | 0.57 |
| unsmoothed (h0) | -0.28 | -0.50 | 0.30 | -0.10 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.05 | -0.02 | 0.01 | -0.07 | 0.68 | 0.04 | 0.15 | 0.16 | -0.23 | -0.27 | -0.19 | -0.17 | 0.17 | 0.52 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.28 | -2.74% | 1.89% | 15.0% |
| 2 | -0.71 | -0.20 | -1.55% | 0.87% | 6.9% |
| 5 | -0.58 | -0.18 | -1.25% | 0.61% | 4.8% |
| 10 | -0.51 | -0.17 | -1.09% | 0.48% | 3.8% |
| 20 | -0.41 | -0.11 | -0.88% | 0.39% | 3.1% |
| 40 | -0.28 | -0.02 | -0.62% | 0.33% | 2.6% |
| 60 | -0.20 | 0.06 | -0.43% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.07 | 0.10 | 0.08 | 0.07 | 0.08 | 0.09 | 0.09 | 0.08 | 0.08 | 0.09 | 0.10 | 0.11 | 0.10 | 0.12 | 0.11 | 0.12 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.65 | -0.94 | -1.62 | -2.99 | -0.65 | -0.94 |
| 2013 | -0.45 | -0.01 | -0.50 | -1.89 | -3.79 | -0.01 | -0.50 |
| 2014 | 0.07 | -0.48 | -0.90 | -0.33 | -2.28 | -0.48 | -0.90 |
| 2015 | 0.90 | 1.90 | 1.70 | 1.77 | 0.90 | 1.90 | 1.70 |
| 2016 | -0.09 | -1.74 | -2.01 | -1.35 | -2.66 | -1.74 | -2.01 |
| 2017 | 0.08 | 0.64 | 0.31 | -0.13 | -1.43 | 0.64 | 0.31 |
| 2018 | 0.32 | 0.61 | 0.36 | 0.27 | -0.75 | 0.61 | 0.36 |
| 2019 | -0.24 | -0.68 | -0.94 | -1.26 | -2.25 | -0.68 | -0.94 |
| 2020 | 0.31 | 0.06 | -0.13 | -0.24 | -0.71 | 0.06 | -0.13 |
| 2021 | -0.05 | 0.18 | -0.06 | 0.17 | -0.64 | 0.18 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -270% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.13% against 0.13%).
- Against the market: long side 0.48% a year (Sharpe 0.38), short side -0.36% (Sharpe -0.24; positive = its names lagged the market); long share 391%. Raw: long 8.35%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.06% | 0.06 | 0.29 |
| mid | -142% | -0.18% | -0.18 | 0.32 |
| high | 196% | 0.25% | 0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | -0.040% | -31.1% | 2517 |
| GME@2004-01-02 | GME | -0.037% | -29.2% | 2285 |
| ARIA@2004-01-02 |  | 0.034% | 26.6% | 1173 |
| STRP@2013-08-01 |  | 0.032% | 25.1% | 248 |
| COHR@2004-01-02 | COHR | 0.032% | 24.9% | 2517 |
| BCEI@2011-12-15 |  | -0.031% | -24.0% | 1275 |
| CGNX@2004-01-02 | CGNX | 0.028% | 21.7% | 2517 |
| LE@2014-04-07 | LE | 0.025% | 19.8% | 1383 |
| MU@2004-01-02 | MU | -0.025% | -19.7% | 2517 |
| XHR@2015-02-04 | XHR | -0.025% | -19.5% | 1173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1977% | -15.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00131 | 151.2% | 0.1976% | 15.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00148 | 83.0% | -0.1232% | -9.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00143 | 84.2% | -0.1204% | -9.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00165 | 72.9% | 0.1201% | 9.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00086 | 124.5% | 0.1069% | 8.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00120 | -87.3% | -0.1046% | -8.2% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00130 | 78.7% | -0.1026% | -8.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00074 | 134.8% | -0.0996% | -7.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00085 | 112.2% | 0.0950% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 106% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.61% against -0.60%).
- Against the market: long side -0.08% a year (Sharpe -0.05), short side -0.54% (Sharpe -0.36; positive = its names lagged the market); long share 13%. Raw: long 7.79%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.21% | -0.21 | 0.29 |
| mid | 29% | -0.17% | -0.17 | 0.32 |
| high | 37% | -0.22% | -0.17 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.032% | -5.2% | 1383 |
| CGNX@2004-01-02 | CGNX | 0.030% | -5.0% | 2517 |
| AIR@2004-01-02 | AIR | -0.029% | 4.7% | 2517 |
| MAR@2004-01-02 | MAR | 0.028% | -4.6% | 2517 |
| RRC@2004-01-02 | RRC | 0.026% | -4.4% | 2330 |
| HAL@2004-01-02 | HAL | -0.026% | 4.3% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.026% | -4.3% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.026% | 4.3% | 985 |
| X@2004-01-02 | X | 0.026% | -4.2% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.026% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1647% | 2.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00180 | 83.0% | -0.1494% | 2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00098 | 130.0% | -0.1281% | 2.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00130 | 91.1% | 0.1186% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00104 | 112.2% | 0.1169% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00070 | 151.2% | 0.1065% | -1.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00155 | -62.3% | 0.0967% | -1.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00109 | -87.3% | -0.0952% | 1.6% | yes |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.00190 | -48.8% | 0.0929% | -1.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00128 | 69.6% | -0.0892% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.06 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **84,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
