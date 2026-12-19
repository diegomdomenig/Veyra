# r2_fq89_believable_earnings_composite__min

The weakest check: the lowest within-industry rank of the six components, at least 3 computable.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.44 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.03 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.00 |
| residual Sharpe after momentum and reversal | 0.38 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.15 |
| rank IC x 100 | 0.31 | 0.62 |
| IC t-stat | 4.44 | 4.40 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.00 |
| Sharpe, gross, best-net half-life | 0.26 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.38** | -0.04 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.24 | 0.31 | -0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.36 | 0.03 | 0.05 | -0.27 | -0.14 | 0.11 | -0.09 | 0.07 | 0.18 | 0.04 | 0.34 | 0.08 | -0.19 | 0.26 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.24 | -0.33% | 0.42% | 3.3% |
| 2 | -0.23 | 0.18 | -0.33% | 0.33% | 2.6% |
| 5 | -0.25 | 0.15 | -0.34% | 0.30% | 2.4% |
| 10 | -0.25 | 0.14 | -0.35% | 0.28% | 2.3% |
| 20 | -0.23 | 0.16 | -0.31% | 0.27% | 2.2% |
| 40 | -0.16 | 0.22 | -0.22% | 0.26% | 2.1% |
| 60 | -0.12 | 0.26 | -0.16% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 0.26 | -0.20 | 0.44 | -0.20 | 0.26 | -0.20 |
| 2013 | 0.27 | -0.23 | -0.68 | -0.29 | -0.89 | -0.23 | -0.68 |
| 2014 | 0.57 | 0.66 | 0.24 | 1.16 | 0.61 | 0.66 | 0.24 |
| 2015 | 0.51 | 2.17 | 1.72 | 1.60 | 1.06 | 2.17 | 1.72 |
| 2016 | 0.43 | 1.56 | 1.15 | 1.72 | 1.20 | 1.56 | 1.15 |
| 2017 | 0.25 | -0.35 | -0.73 | -0.42 | -0.92 | -0.35 | -0.73 |
| 2018 | 0.21 | 0.28 | -0.12 | 0.74 | 0.23 | 0.28 | -0.12 |
| 2019 | 0.14 | 0.97 | 0.54 | 0.84 | 0.26 | 0.97 | 0.54 |
| 2020 | -0.44 | -2.26 | -2.56 | -2.50 | -2.87 | -2.26 | -2.56 |
| 2021 | 0.66 | 1.33 | 1.00 | 1.06 | 0.69 | 1.33 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -38% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.45% against 0.35%).
- Against the market: long side 0.25% a year (Sharpe 0.26), short side 0.09% (Sharpe 0.09; positive = its names lagged the market); long share 73%. Raw: long 8.12%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 154% | 0.54% | 0.72 | 0.31 |
| mid | 22% | 0.08% | 0.11 | 0.33 |
| high | -76% | -0.27% | -0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.073% | -20.7% | 2478 |
| CD@2004-01-02 | CAR | 0.052% | 14.8% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.045% | -12.8% | 2517 |
| QDEL@2004-01-02 | QDEL | 0.041% | 11.5% | 2473 |
| MED@2004-01-02 | MED | 0.039% | 11.0% | 2465 |
| MANH@2004-01-02 | MANH | 0.038% | 10.7% | 2480 |
| THO@2004-01-02 | THO | 0.037% | 10.6% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.037% | -10.6% | 2468 |
| W@2014-10-02 | W | -0.036% | -10.2% | 1574 |
| EXAS@2004-01-02 | EXAS | -0.036% | -10.1% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 230.9% | 0.2062% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00109 | 172.2% | -0.1882% | -5.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1652% | -4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1647% | -4.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00135 | 108.3% | 0.1465% | 4.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00134 | 103.9% | 0.1392% | 4.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1195% | -3.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00157 | -69.2% | -0.1089% | -3.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00119 | 86.9% | -0.1033% | -2.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00064 | 151.2% | -0.0973% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -48% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.47% against 0.34%).
- Against the market: long side 0.38% a year (Sharpe 0.39), short side -0.06% (Sharpe -0.05; positive = its names lagged the market); long share 118%. Raw: long 8.25%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | 0.57% | 0.78 | 0.31 |
| mid | 39% | 0.13% | 0.18 | 0.33 |
| high | -108% | -0.37% | -0.46 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.071% | -21.0% | 2478 |
| CD@2004-01-02 | CAR | 0.047% | 13.9% | 2517 |
| QDEL@2004-01-02 | QDEL | 0.044% | 13.0% | 2473 |
| AMZN@2004-01-02 | AMZN | -0.044% | -12.9% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.038% | -11.1% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.037% | -11.0% | 2466 |
| ETSY@2015-04-16 | ETSY | 0.037% | 10.9% | 1449 |
| THO@2004-01-02 | THO | 0.036% | 10.7% | 2517 |
| MANH@2004-01-02 | MANH | 0.036% | 10.5% | 2480 |
| EXAS@2004-01-02 | EXAS | -0.035% | -10.3% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2172% | 6.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1830% | -5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1695% | -5.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1472% | -4.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00118 | 108.3% | 0.1278% | 3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1196% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00103 | 114.4% | -0.1176% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00075 | 151.2% | -0.1141% | -3.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00154 | -69.2% | -0.1062% | -3.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00099 | 103.9% | 0.1026% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.25 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **89,777**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
