# r2_ma4_credit_leads_equity__vix

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 3) with the credit factor purged of the VIX log change as well as SPY (exposure and shock).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 13% / 35% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.78 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.20 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.12 | -0.21 |
| residual Sharpe after momentum and reversal | 0.26 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.20 |
| rank IC x 100 | -0.03 | -0.08 |
| IC t-stat | -0.23 | -0.43 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.59 |
| Sharpe, gross, best-net half-life | 0.33 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.26** | 0.19 | -0.04 | 0.20 |
| unsmoothed (h0) | -0.12 | -0.06 | 0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | 0.10 | -0.01 | 0.04 | -0.07 | 0.37 | 0.07 | 0.28 | 0.02 | -0.22 | -0.31 | -0.20 | -0.25 | 0.22 | 0.25 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.85 | -0.12 | -8.02% | 7.54% | 59.9% |
| 2 | -2.78 | 0.19 | -5.77% | 5.89% | 46.8% |
| 5 | -2.31 | 0.00 | -4.73% | 4.48% | 35.6% |
| 10 | -2.04 | -0.24 | -4.13% | 3.41% | 27.1% |
| 20 | -1.20 | 0.15 | -2.48% | 2.54% | 20.1% |
| 40 | -0.70 | 0.31 | -1.41% | 1.78% | 14.1% |
| 60 | -0.50 | 0.33 | -0.99% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.08 | 0.16 | -0.12 | -0.10 | -0.23 | -0.05 | -0.02 | -0.10 | -0.07 | -0.18 | 0.02 | -0.02 | -0.15 | -0.09 | -0.01 | -0.02 | -0.03 | 0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.17 | -2.12 | -0.98 | -7.12 | -0.17 | -2.12 |
| 2013 | 0.08 | 0.06 | -1.41 | 0.48 | -6.26 | 0.06 | -1.41 |
| 2014 | -0.47 | 0.79 | -0.69 | -1.26 | -8.03 | 0.79 | -0.69 |
| 2015 | 0.45 | -0.11 | -0.82 | 0.38 | -2.41 | -0.11 | -0.82 |
| 2016 | -0.62 | -0.95 | -1.69 | -1.11 | -4.15 | -0.95 | -1.69 |
| 2017 | 0.05 | 1.29 | 0.44 | 1.15 | -3.68 | 1.29 | 0.44 |
| 2018 | 0.28 | -0.42 | -1.53 | 0.90 | -4.37 | -0.42 | -1.53 |
| 2019 | -0.17 | 0.80 | -0.02 | -0.74 | -4.63 | 0.80 | -0.02 |
| 2020 | -0.08 | 1.27 | 0.93 | -0.53 | -2.66 | 1.27 | 0.93 |
| 2021 | 0.50 | 0.78 | -0.15 | 0.99 | -2.53 | 0.78 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 60% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.63% against 0.66%).
- Against the market: long side 0.96% a year (Sharpe 0.83), short side -0.31% (Sharpe -0.23; positive = its names lagged the market); long share 148%. Raw: long 8.82%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.40% | 0.43 | 0.32 |
| mid | -11% | -0.07% | -0.07 | 0.33 |
| high | 50% | 0.33% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLNE@2007-05-25 | CLNE | -0.093% | -14.2% | 1136 |
| XENT@2014-07-24 | XENT | 0.058% | 8.9% | 1299 |
| CARA@2014-01-31 | CARA | 0.052% | 7.9% | 1257 |
| CCXI@2012-02-08 | CCXI | -0.050% | -7.7% | 162 |
| RNG@2013-09-27 | RNG | 0.050% | 7.6% | 1299 |
| ONE@2010-06-17 | ONE | 0.046% | 7.1% | 396 |
| GME@2004-01-02 | GME | 0.044% | 6.6% | 2285 |
| JRCC@2005-01-25 | JRCC | 0.043% | 6.6% | 104 |
| GPRO@2014-06-26 | GPRO | 0.041% | 6.3% | 926 |
| ICHR@2016-12-09 | ICHR | 0.041% | 6.2% | 711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.02151 | 37.8% | -0.8125% | -12.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00449 | 96.0% | -0.4309% | -6.6% |  |
| 2018-08-09 | LJPC@2004-01-02 | LJPC | -0.01659 | -25.4% | 0.4213% | 6.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00883 | -41.2% | 0.3637% | 5.6% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.01519 | 22.5% | -0.3425% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00357 | 95.2% | -0.3400% | -5.2% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01740 | -19.1% | 0.3330% | 5.1% |  |
| 2018-12-13 | HIIQ@2013-02-08 | HIIQ | 0.01331 | 19.1% | 0.2541% | 3.9% |  |
| 2012-11-07 | ONE@2010-06-17 | ONE | -0.01637 | -14.5% | 0.2369% | 3.6% |  |
| 2019-03-11 | ICHR@2016-12-09 | ICHR | 0.03091 | 7.2% | 0.2237% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 142% of the gross P&L (11% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.11% against -0.23%).
- Against the market: long side 0.51% a year (Sharpe 0.40), short side -0.74% (Sharpe -0.57; positive = its names lagged the market); long share -226%. Raw: long 8.40%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 243% | -0.55% | -0.68 | 0.31 |
| mid | -18% | 0.04% | 0.04 | 0.33 |
| high | -125% | 0.28% | 0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COHR@2004-01-02 | COHR | 0.032% | -14.1% | 2517 |
| PFGC@2015-10-01 | PFGC | 0.030% | -13.0% | 942 |
| GME@2004-01-02 | GME | -0.028% | 12.2% | 2285 |
| LAKE@2004-01-02 | LAKE | 0.027% | -11.9% | 379 |
| RNG@2013-09-27 | RNG | 0.024% | -10.3% | 1299 |
| CREE@2004-01-02 | WOLF | 0.023% | -10.3% | 2517 |
| EBIX@2004-01-02 | EBIX | 0.023% | -10.2% | 2517 |
| ESIO@2004-01-02 |  | 0.023% | -10.1% | 819 |
| CLR@2007-05-15 | CLR | 0.023% | -9.9% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.022% | -9.8% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00163 | 134.8% | -0.2194% | 9.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00207 | 88.3% | -0.1826% | 8.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00165 | 95.2% | 0.1569% | -6.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00183 | -84.5% | -0.1549% | 6.8% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00162 | 92.7% | -0.1498% | 6.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00162 | -86.4% | -0.1402% | 6.2% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1182% | 5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1163% | 5.1% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00186 | -60.9% | -0.1132% | 5.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00123 | 91.1% | 0.1124% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.01 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **14,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
