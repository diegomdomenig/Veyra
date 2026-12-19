# r2_ma63_subindustry_etf_momentum__bw

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: loadings minus their SIC2 median (Bw).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.32 / -0.65 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 12% / 59% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.45 |
| residual Sharpe after momentum and reversal | -0.32 | -0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.22 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.22 | 0.20 |
| P&L t-stat, gross, unsmoothed | -1.14 | -1.42 |
| Sharpe, gross, best-net half-life | 0.07 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.32** | 0.40 | -0.02 | 0.62 |
| unsmoothed (h0) | -0.36 | -0.65 | 0.31 | -0.10 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | 0.06 | -0.03 | 0.02 | -0.07 | 0.71 | 0.04 | 0.16 | 0.17 | -0.26 | -0.30 | -0.22 | -0.19 | 0.18 | 0.57 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.36 | -2.66% | 1.62% | 12.8% |
| 2 | -0.76 | -0.29 | -1.66% | 0.77% | 6.1% |
| 5 | -0.63 | -0.26 | -1.38% | 0.56% | 4.4% |
| 10 | -0.55 | -0.23 | -1.20% | 0.45% | 3.6% |
| 20 | -0.42 | -0.14 | -0.93% | 0.38% | 3.0% |
| 40 | -0.27 | -0.02 | -0.61% | 0.33% | 2.6% |
| 60 | -0.17 | 0.07 | -0.40% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.06 | 0.09 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.06 | 0.08 | 0.09 | 0.11 | 0.09 | 0.10 | 0.09 | 0.09 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -0.41 | -0.69 | -1.45 | -2.57 | -0.41 | -0.69 |
| 2013 | -0.36 | 0.12 | -0.33 | -1.57 | -3.12 | 0.12 | -0.33 |
| 2014 | 0.19 | -0.18 | -0.62 | 0.25 | -1.51 | -0.18 | -0.62 |
| 2015 | 0.89 | 1.73 | 1.54 | 1.49 | 0.73 | 1.73 | 1.54 |
| 2016 | -0.38 | -1.52 | -1.76 | -1.89 | -3.08 | -1.52 | -1.76 |
| 2017 | -0.07 | -0.03 | -0.36 | -0.78 | -1.93 | -0.03 | -0.36 |
| 2018 | 0.42 | 0.91 | 0.66 | 0.67 | -0.25 | 0.91 | 0.66 |
| 2019 | -0.30 | -0.88 | -1.12 | -1.29 | -2.09 | -0.88 | -1.12 |
| 2020 | 0.19 | 0.23 | 0.05 | -0.59 | -1.05 | 0.23 | 0.05 |
| 2021 | 0.00 | 0.21 | -0.03 | 0.33 | -0.34 | 0.21 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -84% of the gross P&L (12% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.15% against 0.16%).
- Against the market: long side 0.51% a year (Sharpe 0.42), short side -0.36% (Sharpe -0.23; positive = its names lagged the market); long share 335%. Raw: long 8.38%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.09% | 0.09 | 0.30 |
| mid | -128% | -0.20% | -0.20 | 0.33 |
| high | 172% | 0.27% | 0.22 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -32.5% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.034% | 21.2% | 2328 |
| BYD@2004-01-02 | BYD | 0.030% | 19.1% | 2517 |
| BCEI@2011-12-15 |  | -0.029% | -18.1% | 1275 |
| AMC@2013-12-18 | AMC | 0.028% | 17.8% | 1173 |
| RRC@2004-01-02 | RRC | 0.028% | 17.5% | 2330 |
| AR@2013-10-10 | AR | 0.028% | 17.5% | 1150 |
| CGNX@2004-01-02 | CGNX | 0.028% | 17.5% | 2517 |
| AIR@2004-01-02 | AIR | -0.027% | -17.3% | 2517 |
| COHR@2004-01-02 | COHR | 0.026% | 16.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1541% | -9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1293% | -8.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00086 | 146.0% | 0.1250% | 7.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00126 | 95.2% | 0.1197% | 7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00071 | 151.2% | 0.1070% | 6.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00113 | 92.7% | -0.1052% | -6.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1034% | 6.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00117 | -87.3% | -0.1024% | -6.5% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00140 | 72.9% | 0.1018% | 6.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00107 | 92.6% | -0.0995% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.81% against -0.79%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side -0.77% (Sharpe -0.53; positive = its names lagged the market); long share 4%. Raw: long 7.84%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.33% | -0.39 | 0.30 |
| mid | 30% | -0.24% | -0.26 | 0.33 |
| high | 28% | -0.22% | -0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.033% | -4.2% | 1173 |
| OSTK@2004-01-02 | OSTK | 0.030% | -3.8% | 2181 |
| X@2004-01-02 | X | 0.029% | -3.7% | 2517 |
| CGNX@2004-01-02 | CGNX | 0.028% | -3.5% | 2517 |
| RRC@2004-01-02 | RRC | 0.026% | -3.3% | 2330 |
| ABFS@2004-01-02 | ARCB | 0.025% | -3.2% | 2517 |
| WRLD@2004-01-02 | WRLD | 0.025% | -3.1% | 2517 |
| PENN@2004-01-02 | PENN | 0.024% | -3.1% | 2517 |
| BYD@2004-01-02 | BYD | 0.024% | -3.1% | 2517 |
| HAL@2004-01-02 | HAL | -0.024% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00112 | 112.2% | 0.1257% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1157% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00115 | 92.6% | -0.1069% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00076 | 134.8% | -0.1020% | 1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00104 | 91.1% | 0.0949% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00108 | -87.3% | -0.0940% | 1.2% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00090 | 103.9% | 0.0934% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00094 | 95.2% | 0.0892% | -1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00107 | 83.0% | -0.0884% | 1.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00140 | -62.3% | 0.0872% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.00 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **84,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
