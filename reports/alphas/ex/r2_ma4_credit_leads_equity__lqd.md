# r2_ma4_credit_leads_equity__lqd

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: decompression factor HYG - LQD in place of HYG - IEF, k = 3.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 14% / 33% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.42 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.05 | 0.24 |
| residual Sharpe after momentum and reversal | 0.39 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.43 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.32 | 0.12 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.71 |
| Sharpe, gross, best-net half-life | 0.41 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.39** | 0.11 | -0.04 | 0.08 |
| unsmoothed (h0) | -0.05 | -0.02 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.11 | -0.03 | 0.07 | -0.02 | 0.19 | 0.08 | 0.19 | 0.02 | -0.17 | -0.25 | -0.16 | -0.21 | 0.16 | 0.13 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.92 | -0.05 | -8.00% | 7.66% | 60.8% |
| 2 | -2.86 | 0.24 | -5.89% | 6.13% | 48.6% |
| 5 | -2.26 | 0.15 | -4.58% | 4.61% | 36.6% |
| 10 | -1.93 | 0.09 | -3.78% | 3.71% | 29.4% |
| 20 | -1.19 | 0.32 | -2.28% | 2.64% | 21.0% |
| 40 | -0.73 | 0.31 | -1.39% | 1.74% | 13.8% |
| 60 | -0.42 | 0.41 | -0.81% | 1.34% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.09 | 0.03 | -0.06 | -0.06 | -0.01 | 0.01 | -0.06 | -0.10 | 0.00 | -0.10 | 0.03 | 0.05 | -0.15 | -0.04 | 0.10 | 0.21 | -0.05 | 0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.26 | -1.97 | -0.36 | -6.91 | -0.26 | -1.97 |
| 2013 | 0.25 | -0.26 | -2.99 | 1.18 | -7.52 | -0.26 | -2.99 |
| 2014 | -0.24 | -0.47 | -1.68 | -0.46 | -7.71 | -0.47 | -1.68 |
| 2015 | 0.69 | 0.88 | 0.13 | 1.03 | -2.06 | 0.88 | 0.13 |
| 2016 | -0.95 | -0.15 | -0.75 | -1.60 | -4.84 | -0.15 | -0.75 |
| 2017 | -0.15 | 0.24 | -0.63 | 0.05 | -5.81 | 0.24 | -0.63 |
| 2018 | -0.34 | -1.44 | -2.63 | -0.58 | -5.29 | -1.44 | -2.63 |
| 2019 | 0.05 | 1.97 | 0.87 | -0.50 | -4.80 | 1.97 | 0.87 |
| 2020 | -0.32 | 1.27 | 0.76 | -0.89 | -3.06 | 1.27 | 0.76 |
| 2021 | 0.73 | 0.96 | 0.38 | 1.81 | -1.44 | 0.96 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: 59% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.74% against 0.78%).
- Against the market: long side 1.18% a year (Sharpe 0.86), short side -0.40% (Sharpe -0.31; positive = its names lagged the market); long share 151%. Raw: long 9.04%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.27% | 0.26 | 0.32 |
| mid | 21% | 0.17% | 0.14 | 0.33 |
| high | 44% | 0.34% | 0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | 0.141% | 18.1% | 1136 |
| SM@2004-01-02 | SM | 0.137% | 17.6% | 2307 |
| AMC@2013-12-18 | AMC | -0.102% | -13.1% | 1173 |
| GME@2004-01-02 | GME | 0.090% | 11.6% | 2285 |
| XENT@2014-07-24 | XENT | 0.056% | 7.2% | 1299 |
| ALEC@2019-02-07 | ALEC | -0.053% | -6.8% | 144 |
| TLRY@2018-07-19 | TLRY | -0.052% | -6.7% | 291 |
| HOME@2016-08-04 |  | 0.045% | 5.8% | 352 |
| SIG@2004-11-16 | SIG | -0.044% | -5.7% | 2517 |
| ZYME@2017-04-28 | ZYME | 0.044% | 5.6% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.04437 | 22.5% | 1.0001% | 12.9% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.02375 | 37.8% | 0.8972% | 11.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.02061 | -41.2% | -0.8494% | -10.9% |  |
| 2021-02-03 | SM@2004-01-02 | SM | 0.04152 | 12.6% | 0.5247% | 6.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00346 | 134.8% | 0.4663% | 6.0% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | -0.01352 | 30.3% | -0.4100% | -5.3% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.01564 | -25.4% | 0.3970% | 5.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00517 | 72.5% | -0.3752% | -4.8% |  |
| 2016-10-05 | TOH@2007-10-08 | REN | -0.01906 | 19.5% | -0.3727% | -4.8% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | -0.00542 | 57.1% | -0.3094% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 117% of the gross P&L (11% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.10%).
- Against the market: long side 0.57% a year (Sharpe 0.45), short side -0.67% (Sharpe -0.54; positive = its names lagged the market); long share -577%. Raw: long 8.45%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 250% | -0.25% | -0.29 | 0.31 |
| mid | -101% | 0.10% | 0.10 | 0.33 |
| high | -49% | 0.05% | 0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCX@2004-01-02 | FCX | -0.038% | 38.1% | 2497 |
| KRA@2009-12-17 | KRA | -0.037% | 37.3% | 2475 |
| CCw@2015-06-19 | CC | -0.032% | 32.5% | 1068 |
| SM@2004-01-02 | SM | -0.030% | 30.1% | 2307 |
| TEX@2004-01-02 | TEX | -0.029% | 29.2% | 2517 |
| PI@2016-07-21 | PI | 0.028% | -28.8% | 795 |
| ESIO@2004-01-02 |  | 0.028% | -28.6% | 819 |
| RAD@2004-01-02 | RAD | -0.028% | 28.3% | 1196 |
| ELY@2004-01-02 | ELY | 0.028% | -28.2% | 2517 |
| CLR@2007-05-15 | CLR | -0.028% | 28.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1981% | 20.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00170 | 88.3% | -0.1500% | 15.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00177 | -84.5% | -0.1500% | 15.2% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00150 | -86.4% | 0.1297% | -13.2% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00133 | 83.9% | -0.1116% | 11.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00122 | 91.1% | 0.1108% | -11.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00111 | 99.8% | -0.1108% | 11.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1057% | 10.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00164 | -61.3% | -0.1003% | 10.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00160 | -60.9% | -0.0971% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.01 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **14,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
