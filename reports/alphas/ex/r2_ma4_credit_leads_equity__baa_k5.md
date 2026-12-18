# r2_ma4_credit_leads_equity__baa_k5

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(-dBAA10Y; 5).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.47 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.68 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.65 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.47 |
| residual Sharpe after momentum and reversal | 0.47 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.60 |
| rank IC x 100 | 0.11 | 0.20 |
| IC t-stat | 1.14 | 1.53 |
| P&L t-stat, gross, unsmoothed | 0.71 | 1.40 |
| Sharpe, gross, best-net half-life | 0.12 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.42 | **0.47** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.28 | 0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.04 | 0.01 | -0.02 | 0.04 | 0.07 | 0.00 | 0.11 | -0.05 | -0.12 | -0.15 | -0.14 | -0.08 | 0.10 | 0.05 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.93 | 0.23 | -4.87% | 4.99% | 39.6% |
| 2 | -2.01 | 0.42 | -3.32% | 3.74% | 29.7% |
| 5 | -1.90 | -0.11 | -3.19% | 2.76% | 21.9% |
| 10 | -1.54 | -0.11 | -2.56% | 2.12% | 16.9% |
| 20 | -1.11 | 0.17 | -1.82% | 1.85% | 14.7% |
| 40 | -0.73 | 0.19 | -1.18% | 1.24% | 9.8% |
| 60 | -0.67 | 0.12 | -1.08% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.18 | 0.17 | 0.14 | -0.08 | -0.05 | -0.01 | 0.11 | 0.01 | 0.08 | 0.11 | 0.03 | 0.13 | 0.00 | 0.08 | -0.09 | -0.13 | -0.23 | -0.21 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 1.76 | -1.93 | 0.35 | -3.95 | 0.40 | -0.66 |
| 2013 | 0.30 | 1.97 | -1.99 | 1.82 | -4.12 | 1.63 | 0.20 |
| 2014 | -0.37 | -0.13 | -4.66 | -1.84 | -7.12 | 0.43 | -0.76 |
| 2015 | 0.25 | 0.39 | -2.33 | 0.28 | -2.93 | 2.64 | 2.07 |
| 2016 | 0.27 | 1.40 | -0.48 | 0.96 | -1.43 | -0.31 | -0.85 |
| 2017 | 0.20 | 1.31 | -1.44 | 0.65 | -3.53 | 0.29 | -0.88 |
| 2018 | 0.50 | 0.99 | -1.25 | 1.48 | -1.40 | 0.17 | -0.75 |
| 2019 | -0.28 | -1.16 | -3.49 | -1.34 | -3.88 | -1.84 | -2.84 |
| 2020 | 0.50 | 1.17 | -0.21 | 1.45 | -0.44 | -0.16 | -0.59 |
| 2021 | -0.10 | -1.95 | -4.56 | -1.66 | -5.35 | -0.66 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.42

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.79% against 0.67%).
- Against the market: long side 0.82% a year (Sharpe 0.65), short side -0.14% (Sharpe -0.12; positive = its names lagged the market); long share 120%. Raw: long 8.69%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.03% | -0.04 | 0.31 |
| mid | 29% | 0.19% | 0.25 | 0.32 |
| high | 76% | 0.51% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MUR@2004-01-02 | MUR | 0.038% | 5.7% | 2517 |
| CLR@2007-05-15 | CLR | -0.038% | -5.7% | 2517 |
| PTIE@2004-01-02 | SAVA | 0.036% | 5.3% | 212 |
| ENDP@2004-01-02 | ENDP | 0.035% | 5.3% | 1948 |
| GIII@2004-01-02 | GIII | 0.031% | 4.6% | 2517 |
| OXY@2004-01-02 | OXY | 0.031% | 4.6% | 2517 |
| DCO@2004-01-02 | DCO | 0.030% | 4.4% | 835 |
| MGNX@2013-10-10 | MGNX | -0.029% | -4.3% | 1404 |
| GES@2004-01-02 | GES | -0.027% | -4.0% | 2517 |
| CWEI@2004-01-02 |  | -0.027% | -4.0% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | -0.00320 | 92.7% | -0.2962% | -4.4% |  |
| 2021-07-29 | PTIE@2004-01-02 | SAVA | -0.01125 | -23.6% | 0.2656% | 4.0% |  |
| 2020-08-04 | HL@2004-01-02 | HL | -0.02608 | 8.2% | -0.2146% | -3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2015% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1978% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1539% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1331% | 2.0% |  |
| 2020-08-04 | MTCH@2015-11-19 | MTCH | -0.04763 | -2.6% | 0.1223% | 1.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00191 | -60.0% | 0.1147% | 1.7% |  |
| 2021-10-05 | SWN@2004-01-02 | SWN | 0.07844 | 1.3% | 0.0995% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -67% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.43% against 0.36%).
- Against the market: long side 0.78% a year (Sharpe 0.64), short side -0.42% (Sharpe -0.36; positive = its names lagged the market); long share 217%. Raw: long 8.11%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.03% | -0.04 | 0.30 |
| mid | 23% | 0.08% | 0.11 | 0.31 |
| high | 85% | 0.30% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.039% | -10.9% | 2409 |
| MUR@2004-01-02 | MUR | 0.036% | 10.2% | 2409 |
| DK@2006-05-04 | DK | -0.035% | -9.7% | 2409 |
| OXY@2004-01-02 | OXY | 0.035% | 9.7% | 2409 |
| IMO@2004-01-02 | IMO | 0.031% | 8.7% | 2409 |
| FLR@2004-01-02 | FLR | -0.029% | -8.0% | 2409 |
| ENDP@2004-01-02 | ENDP | 0.028% | 7.9% | 1840 |
| CVI@2007-10-23 | CVI | -0.028% | -7.8% | 2409 |
| DCO@2004-01-02 | DCO | 0.027% | 7.7% | 835 |
| HAL@2004-01-02 | HAL | 0.027% | 7.6% | 2409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1977% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1536% | -4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1438% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1239% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.1004% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00088 | 112.2% | 0.0982% | 2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00100 | 92.7% | -0.0929% | -2.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00136 | 67.9% | -0.0920% | -2.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00106 | 84.4% | -0.0892% | -2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00088 | 95.2% | 0.0838% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.05 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **15,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
