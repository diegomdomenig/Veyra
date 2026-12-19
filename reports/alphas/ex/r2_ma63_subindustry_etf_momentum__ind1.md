# r2_ma63_subindustry_etf_momentum__ind1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: one ETF per industry code, the most liquid at the refit (fewer, less collinear spreads).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.16 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -114% / 12% / 70% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.19 |
| residual Sharpe after momentum and reversal | -0.16 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.16 |
| rank IC x 100 | 0.08 | 0.16 |
| IC t-stat | 0.65 | 0.90 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.58 |
| Sharpe, gross, best-net half-life | 0.07 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.16** | 0.32 | -0.04 | 0.46 |
| unsmoothed (h0) | -0.16 | -0.24 | 0.25 | -0.11 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.02 | -0.05 | 0.03 | -0.08 | 0.60 | 0.08 | 0.11 | 0.14 | -0.19 | -0.27 | -0.18 | -0.17 | 0.11 | 0.43 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.16 | -2.42% | 1.84% | 14.6% |
| 2 | -0.63 | -0.11 | -1.33% | 0.84% | 6.7% |
| 5 | -0.50 | -0.10 | -1.06% | 0.59% | 4.7% |
| 10 | -0.43 | -0.09 | -0.91% | 0.46% | 3.7% |
| 20 | -0.35 | -0.06 | -0.75% | 0.38% | 3.0% |
| 40 | -0.26 | 0.01 | -0.56% | 0.33% | 2.6% |
| 60 | -0.18 | 0.07 | -0.40% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | 0.10 | 0.10 | 0.12 | 0.13 | 0.14 | 0.13 | 0.13 | 0.11 | 0.12 | 0.13 | 0.14 | 0.12 | 0.12 | 0.11 | 0.11 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -0.85 | -1.15 | -2.24 | -3.52 | -0.85 | -1.15 |
| 2013 | -0.37 | -0.14 | -0.60 | -1.18 | -2.90 | -0.14 | -0.60 |
| 2014 | 0.19 | -0.66 | -1.10 | 0.19 | -1.87 | -0.66 | -1.10 |
| 2015 | 0.89 | 1.98 | 1.79 | 1.64 | 0.81 | 1.98 | 1.79 |
| 2016 | -0.26 | -1.48 | -1.71 | -1.29 | -2.25 | -1.48 | -1.71 |
| 2017 | 0.23 | 0.60 | 0.26 | 0.69 | -0.59 | 0.60 | 0.26 |
| 2018 | 0.44 | 0.81 | 0.53 | 0.70 | -0.44 | 0.81 | 0.53 |
| 2019 | -0.30 | -0.82 | -1.07 | -1.05 | -1.98 | -0.82 | -1.07 |
| 2020 | 0.27 | 0.51 | 0.29 | -0.48 | -1.08 | 0.51 | 0.29 |
| 2021 | 0.17 | -0.02 | -0.25 | 0.53 | -0.16 | -0.02 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -114% of the gross P&L (12% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.16%).
- Against the market: long side 0.57% a year (Sharpe 0.44), short side -0.42% (Sharpe -0.28; positive = its names lagged the market); long share 372%. Raw: long 8.44%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 205% | 0.33% | 0.33 | 0.30 |
| mid | -144% | -0.23% | -0.23 | 0.33 |
| high | 39% | 0.06% | 0.05 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | -0.034% | -21.5% | 2517 |
| RRR@2016-04-27 | RRR | 0.030% | 19.1% | 858 |
| AVYA@2018-01-17 | AVYA | 0.030% | 19.1% | 438 |
| COWN@2006-07-13 | COWN | -0.030% | -18.9% | 442 |
| ARIA@2004-01-02 |  | 0.030% | 18.9% | 1173 |
| TSRO@2012-06-28 |  | 0.029% | 18.4% | 1089 |
| CLR@2007-05-15 | CLR | 0.029% | 18.0% | 2517 |
| BYD@2004-01-02 | BYD | 0.027% | 17.3% | 2517 |
| SPR@2006-11-21 | SPR | -0.027% | -17.1% | 2517 |
| OLN@2004-01-02 | OLN | 0.026% | 16.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1848% | -11.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00207 | 72.9% | 0.1509% | 9.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00110 | 121.7% | 0.1337% | 8.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00136 | 98.0% | 0.1334% | 8.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00083 | 151.2% | 0.1254% | 7.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00112 | 108.0% | 0.1213% | 7.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00137 | 83.0% | -0.1137% | -7.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00121 | -89.9% | 0.1091% | 6.9% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00090 | 112.2% | 0.1011% | 6.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00119 | 80.4% | -0.0955% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 140% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.41% against -0.33%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.35% (Sharpe -0.24; positive = its names lagged the market); long share -3%. Raw: long 7.88%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.06% | 0.06 | 0.29 |
| mid | 57% | -0.19% | -0.20 | 0.32 |
| high | 60% | -0.20% | -0.16 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HAL@2004-01-02 | HAL | -0.046% | 13.9% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.039% | -11.6% | 2223 |
| X@2004-01-02 | X | 0.033% | -9.9% | 2517 |
| CLB@2004-01-02 | CLB | 0.033% | -9.9% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.033% | 9.8% | 2096 |
| KMI@2011-02-11 | KMI | 0.031% | -9.2% | 2181 |
| ARIA@2004-01-02 |  | 0.030% | -8.9% | 1173 |
| AMHC@2004-01-02 | TVTY | -0.029% | 8.8% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.028% | 8.5% | 2517 |
| CMN@2004-01-02 |  | -0.028% | 8.4% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1815% | 5.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00188 | 72.9% | 0.1369% | -4.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00280 | 47.9% | 0.1340% | -4.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00117 | 112.2% | 0.1314% | -3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1239% | -3.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00135 | -89.9% | 0.1216% | -3.7% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00119 | 98.0% | 0.1164% | -3.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00166 | 69.1% | 0.1149% | -3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1125% | -3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1095% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.14 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **84,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
