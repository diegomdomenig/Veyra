# r2_ma4_credit_leads_equity__neg

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: main score only after credit worsened (3-session shock < 0); flat after a credit rally.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.58 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.66 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.00% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.14 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.15 | -0.14 |
| residual Sharpe after momentum and reversal | 0.58 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.18 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 1.53 | 1.10 |
| P&L t-stat, gross, unsmoothed | 0.48 | -0.41 |
| Sharpe, gross, best-net half-life | 0.63 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.00 |
| best-net half-life | 40 | 20 |
| style R² | 0.56 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.58** | 0.24 | -0.04 | 0.33 |
| unsmoothed (h0) | 0.15 | 0.08 | 0.13 | -0.04 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.25 | 0.21 | -0.05 | 0.11 | -0.11 | 0.52 | 0.08 | 0.48 | -0.00 | -0.32 | -0.44 | -0.33 | -0.42 | 0.30 | 0.56 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.52 | 0.15 | -3.72% | 3.80% | 30.1% |
| 2 | -0.28 | 0.41 | -0.53% | 1.08% | 8.5% |
| 5 | 0.20 | 0.51 | 0.39% | 0.35% | 2.8% |
| 10 | 0.30 | 0.57 | 0.58% | 0.27% | 2.1% |
| 20 | 0.35 | 0.61 | 0.68% | 0.25% | 2.0% |
| 40 | 0.37 | 0.63 | 0.72% | 0.24% | 1.9% |
| 60 | 0.36 | 0.61 | 0.70% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.37 | 0.22 | 0.20 | 0.11 | 0.20 | 0.24 | 0.22 | 0.17 | 0.13 | 0.26 | 0.24 | 0.20 | 0.22 | 0.26 | 0.24 | 0.25 | 0.31 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.38 | -0.83 | -1.20 | -5.71 | -0.38 | -0.83 |
| 2013 | 0.24 | -0.57 | -1.04 | 0.40 | -4.86 | -0.57 | -1.04 |
| 2014 | -0.16 | 0.66 | 0.24 | -0.13 | -4.77 | 0.66 | 0.24 |
| 2015 | 1.45 | 2.03 | 1.82 | 1.53 | -0.30 | 2.03 | 1.82 |
| 2016 | -0.92 | -0.57 | -0.76 | -1.48 | -3.76 | -0.57 | -0.76 |
| 2017 | -0.01 | 0.55 | 0.20 | 1.42 | -1.94 | 0.55 | 0.20 |
| 2018 | 0.56 | 1.64 | 1.30 | 1.47 | -2.21 | 1.64 | 1.30 |
| 2019 | 0.25 | 1.16 | 0.88 | -0.18 | -2.96 | 1.16 | 0.88 |
| 2020 | 0.58 | 1.53 | 1.33 | 0.20 | -1.31 | 1.53 | 1.33 |
| 2021 | -0.02 | -0.60 | -0.86 | -0.44 | -3.27 | -0.60 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.27% against 1.21%).
- Against the market: long side 1.20% a year (Sharpe 1.08), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 9.07%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.55% | 0.65 | 0.31 |
| mid | 12% | 0.15% | 0.17 | 0.33 |
| high | 42% | 0.51% | 0.44 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -5.2% | 2282 |
| EXAS@2004-01-02 | EXAS | 0.042% | 3.4% | 2473 |
| PTCT@2013-06-20 | PTCT | 0.041% | 3.4% | 1507 |
| NFLX@2004-01-02 | NFLX | 0.039% | 3.2% | 2517 |
| RNG@2013-09-27 | RNG | 0.032% | 2.6% | 1299 |
| RRR@2016-04-27 | RRR | 0.032% | 2.6% | 858 |
| NVAX@2004-01-02 | NVAX | -0.030% | -2.5% | 980 |
| MOV@2004-01-02 | MOV | -0.029% | -2.4% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.029% | 2.4% | 2517 |
| POOL@2004-01-02 | POOL | 0.028% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1600% | -1.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00170 | 88.3% | 0.1505% | 1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00173 | -84.5% | -0.1460% | -1.2% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1459% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00138 | 103.9% | -0.1433% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00156 | 91.1% | 0.1422% | 1.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00134 | 83.9% | 0.1126% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00115 | 92.7% | -0.1065% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00072 | 146.0% | 0.1058% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.0991% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -65% of the gross P&L (11% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.30% against 0.22%).
- Against the market: long side 0.37% a year (Sharpe 0.44), short side -0.15% (Sharpe -0.14; positive = its names lagged the market); long share 168%. Raw: long 4.45%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | -0.11% | -0.19 | 0.17 |
| mid | 18% | 0.04% | 0.06 | 0.18 |
| high | 133% | 0.29% | 0.32 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.035% | -16.1% | 1257 |
| PFGC@2015-10-01 | PFGC | 0.027% | 12.4% | 524 |
| RNG@2013-09-27 | RNG | 0.027% | 12.3% | 736 |
| SM@2004-01-02 | SM | -0.026% | -11.9% | 1284 |
| EBIX@2004-01-02 | EBIX | 0.024% | 11.0% | 1401 |
| EHTH@2006-10-13 | EHTH | 0.023% | 10.9% | 1029 |
| X@2004-01-02 | X | 0.023% | 10.6% | 1401 |
| CREE@2004-01-02 | WOLF | 0.023% | 10.6% | 1401 |
| EXAS@2004-01-02 | EXAS | 0.022% | 10.2% | 1371 |
| COHR@2004-01-02 | COHR | 0.022% | 10.2% | 1401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00167 | 134.8% | -0.2255% | -10.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00168 | 92.7% | -0.1555% | -7.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00184 | -84.5% | -0.1555% | -7.2% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00161 | -86.4% | -0.1387% | -6.4% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00075 | 171.6% | -0.1286% | -6.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00126 | 91.1% | 0.1147% | 5.3% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.00185 | -60.9% | -0.1124% | -5.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00145 | 74.1% | 0.1076% | 5.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00162 | -61.3% | -0.0991% | -4.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00152 | -64.1% | -0.0977% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.19 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **14,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
