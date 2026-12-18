# r2_ma4_credit_leads_equity__on_o1530

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: open form orthogonal to the stock's industry-relative move to 15:30 (the move it has made by the decision) instead of its overnight move.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 13% / 0% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -2.37 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 15.4% |
| cost-model cost a year | 5.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.44 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.44 |
| residual Sharpe after momentum and reversal | 0.61 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.44 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 0.62 | 0.44 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.43 |
| Sharpe, gross, best-net half-life | 0.68 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.61** | 0.19 | -0.03 | 0.19 |
| unsmoothed (h0) | 0.37 | 0.42 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.19 | 0.09 | -0.00 | 0.04 | -0.07 | 0.36 | 0.06 | 0.25 | 0.05 | -0.23 | -0.27 | -0.21 | -0.24 | 0.18 | 0.22 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.95 | 0.37 | -12.33% | 12.79% | 101.5% |
| 2 | -4.18 | -0.24 | -10.07% | 9.26% | 73.5% |
| 5 | -3.33 | -0.01 | -6.87% | 6.60% | 52.4% |
| 10 | -2.15 | 0.19 | -4.31% | 4.42% | 35.1% |
| 20 | -1.56 | 0.27 | -3.11% | 3.41% | 27.0% |
| 40 | -0.78 | 0.55 | -1.53% | 2.34% | 18.6% |
| 60 | -0.44 | 0.68 | -0.87% | 1.93% | 15.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.05 | -0.11 | 0.04 | 0.08 | -0.04 | -0.17 | -0.04 | 0.09 | -0.08 | 0.13 | 0.10 | -0.01 | 0.02 | 0.14 | -0.04 | -0.02 | 0.19 | 0.03 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.29 | -2.38 | 0.78 | -7.58 | -0.29 | -2.38 |
| 2013 | -0.15 | -0.27 | -1.87 | -0.65 | -10.86 | -0.27 | -1.87 |
| 2014 | 0.44 | 1.62 | 0.22 | 1.58 | -7.74 | 1.62 | 0.22 |
| 2015 | 0.28 | 2.00 | 1.11 | 0.66 | -4.51 | 2.00 | 1.11 |
| 2016 | -0.19 | -0.00 | -0.91 | -0.18 | -5.54 | -0.00 | -0.91 |
| 2017 | -0.56 | -1.47 | -3.72 | -0.67 | -9.66 | -1.47 | -3.72 |
| 2018 | 0.31 | 1.96 | 1.18 | 0.78 | -6.92 | 1.96 | 1.18 |
| 2019 | -0.11 | 1.31 | 0.58 | -0.40 | -7.86 | 1.31 | 0.58 |
| 2020 | 0.66 | 1.29 | 0.83 | 1.12 | -3.08 | 1.29 | 0.83 |
| 2021 | -0.05 | 0.20 | -1.58 | 0.25 | -5.33 | 0.20 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: 28% of the gross P&L (13% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.34% against 1.32%).
- Against the market: long side 1.38% a year (Sharpe 1.18), short side -0.07% (Sharpe -0.05; positive = its names lagged the market); long share 105%. Raw: long 9.25%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.08 | 0.31 |
| mid | 60% | 0.79% | 0.82 | 0.34 |
| high | 34% | 0.45% | 0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | 0.069% | 5.2% | 2096 |
| NVAX@2004-01-02 | NVAX | -0.067% | -5.1% | 985 |
| DVAX@2004-02-19 | DVAX | -0.049% | -3.7% | 1009 |
| CEMP@2012-02-03 | CEMP | 0.047% | 3.6% | 167 |
| CYH@2004-01-02 | CYH | 0.047% | 3.6% | 1699 |
| ZONA@2004-01-02 | RPRX | -0.042% | -3.2% | 674 |
| WLL@2004-01-02 | WLL | -0.041% | -3.1% | 2077 |
| AR@2013-10-10 | AR | 0.039% | 3.0% | 1150 |
| ELNK@2004-01-02 |  | 0.037% | 2.8% | 816 |
| GTE@2008-04-08 | GTE | -0.037% | -2.8% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | SGMO@2004-01-02 | SGMO | 0.06991 | -4.9% | -0.3434% | -2.6% |  |
| 2021-12-02 | PTEN@2004-01-02 | PTEN | 0.06764 | 5.0% | 0.3411% | 2.6% |  |
| 2021-12-14 | NET@2019-09-13 | NET | 0.03100 | -9.0% | -0.2785% | -2.1% |  |
| 2021-12-07 | DDOG@2019-09-19 | DDOG | 0.02792 | 9.7% | 0.2699% | 2.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.00707 | 37.5% | -0.2648% | -2.0% |  |
| 2021-12-07 | NET@2019-09-13 | NET | 0.04547 | 5.8% | 0.2635% | 2.0% |  |
| 2013-04-25 | ARII@2006-01-20 | ARII | -0.02047 | -12.8% | 0.2630% | 2.0% |  |
| 2013-03-04 | ZONA@2004-01-02 | RPRX | 0.01872 | -13.9% | -0.2612% | -2.0% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01247 | -19.7% | 0.2458% | 1.9% |  |
| 2015-08-04 | ELNK@2004-01-02 | ELNK | 0.02621 | 9.3% | 0.2438% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.71% against 0.71%).
- Against the market: long side 1.08% a year (Sharpe 0.86), short side -0.36% (Sharpe -0.29; positive = its names lagged the market); long share 151%. Raw: long 8.96%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.22% | -0.27 | 0.30 |
| mid | 28% | 0.20% | 0.22 | 0.33 |
| high | 103% | 0.73% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.050% | -7.0% | 1257 |
| NVAX@2004-01-02 | NVAX | 0.050% | 7.0% | 985 |
| HP@2004-01-02 | HP | 0.044% | 6.1% | 2517 |
| PFGC@2015-10-01 | PFGC | -0.036% | -5.1% | 942 |
| RRR@2016-04-27 | RRR | -0.032% | -4.5% | 858 |
| VRX@2004-01-02 | BHC | 0.032% | 4.5% | 2517 |
| UAUA@2006-02-02 | UAL | 0.030% | 4.2% | 2517 |
| MHO@2004-01-02 | MHO | 0.030% | 4.2% | 2517 |
| ENVAw@2014-10-30 | ENVA | -0.030% | -4.2% | 564 |
| TEX@2004-01-02 | TEX | 0.029% | 4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00201 | 88.3% | 0.1775% | 2.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00212 | 74.1% | 0.1575% | 2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00186 | -84.5% | 0.1571% | 2.2% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00164 | -86.4% | -0.1419% | -2.0% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00122 | 103.9% | 0.1264% | 1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00088 | 134.8% | -0.1185% | -1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00105 | 112.2% | 0.1175% | 1.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00190 | -61.3% | -0.1165% | -1.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00127 | 91.1% | 0.1157% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00123 | 92.7% | -0.1141% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **15,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
