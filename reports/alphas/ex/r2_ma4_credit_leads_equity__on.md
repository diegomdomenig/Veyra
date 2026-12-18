# r2_ma4_credit_leads_equity__on

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: open form: Bw(CRD) x the overnight credit shock of t, orthogonal to the stock's industry-relative overnight return.

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 15.3% |
| cost-model cost a year | 5.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / -0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.47 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.47 |
| residual Sharpe after momentum and reversal | 0.48 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.47 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 0.71 | 0.50 |
| P&L t-stat, gross, unsmoothed | 1.45 | 1.52 |
| Sharpe, gross, best-net half-life | 0.55 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.48** | 0.20 | -0.03 | 0.21 |
| unsmoothed (h0) | 0.43 | 0.46 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | 0.09 | 0.00 | 0.05 | -0.05 | 0.39 | 0.06 | 0.27 | 0.03 | -0.24 | -0.28 | -0.21 | -0.25 | 0.21 | 0.25 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.69 | 0.43 | -12.01% | 12.60% | 100.0% |
| 2 | -4.36 | -0.07 | -9.44% | 9.04% | 71.7% |
| 5 | -3.21 | -0.05 | -6.82% | 6.48% | 51.4% |
| 10 | -2.17 | 0.10 | -4.42% | 4.36% | 34.6% |
| 20 | -1.52 | 0.28 | -3.08% | 3.39% | 26.9% |
| 40 | -0.82 | 0.45 | -1.67% | 2.33% | 18.5% |
| 60 | -0.51 | 0.55 | -1.05% | 1.93% | 15.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.05 | -0.12 | 0.03 | 0.07 | -0.03 | -0.18 | -0.07 | 0.05 | -0.07 | 0.13 | 0.08 | -0.04 | 0.02 | 0.14 | -0.04 | -0.03 | 0.22 | 0.02 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.30 | -2.39 | 0.88 | -7.47 | -0.30 | -2.39 |
| 2013 | -0.16 | -0.62 | -2.23 | -0.80 | -10.90 | -0.62 | -2.23 |
| 2014 | 0.42 | 1.87 | 0.48 | 1.68 | -7.58 | 1.87 | 0.48 |
| 2015 | 0.31 | 2.04 | 1.19 | 0.64 | -4.22 | 2.04 | 1.19 |
| 2016 | -0.10 | -0.12 | -0.99 | 0.02 | -5.13 | -0.12 | -0.99 |
| 2017 | -0.52 | -2.01 | -4.18 | -0.77 | -9.57 | -2.01 | -4.18 |
| 2018 | 0.25 | 1.67 | 0.88 | 0.63 | -6.84 | 1.67 | 0.88 |
| 2019 | -0.09 | 1.27 | 0.55 | -0.14 | -7.03 | 1.27 | 0.55 |
| 2020 | 0.63 | 1.19 | 0.76 | 1.21 | -2.92 | 1.19 | 0.76 |
| 2021 | -0.04 | 0.07 | -1.59 | 0.35 | -5.03 | 0.07 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 28% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.14% against 1.13%).
- Against the market: long side 1.37% a year (Sharpe 1.16), short side -0.24% (Sharpe -0.18; positive = its names lagged the market); long share 121%. Raw: long 9.24%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.13% | 0.14 | 0.31 |
| mid | 47% | 0.53% | 0.54 | 0.33 |
| high | 41% | 0.47% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | 0.069% | 6.1% | 2096 |
| DVAX@2004-02-19 | DVAX | -0.053% | -4.7% | 1009 |
| ZONA@2004-01-02 | RPRX | -0.046% | -4.1% | 674 |
| CEMP@2012-02-03 | CEMP | 0.045% | 4.0% | 167 |
| NVAX@2004-01-02 | NVAX | -0.042% | -3.7% | 985 |
| WLL@2004-01-02 | WLL | -0.042% | -3.7% | 2077 |
| NABI@2004-01-02 | VXRT | -0.039% | -3.5% | 18 |
| AR@2013-10-10 | AR | 0.038% | 3.4% | 1150 |
| PTIE@2004-01-02 | SAVA | 0.037% | 3.2% | 212 |
| GTE@2008-04-08 | GTE | -0.036% | -3.2% | 466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-02 | PTEN@2004-01-02 | PTEN | 0.07247 | 5.0% | 0.3655% | 3.2% |  |
| 2021-12-07 | NABI@2004-01-02 | VXRT | -0.03355 | 10.1% | -0.3373% | -3.0% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01603 | -19.7% | 0.3160% | 2.8% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01336 | 23.1% | 0.3087% | 2.7% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.00786 | 37.5% | -0.2945% | -2.6% |  |
| 2021-12-14 | NET@2019-09-13 | NET | 0.03276 | -9.0% | -0.2943% | -2.6% |  |
| 2020-03-03 | NVAX@2004-01-02 | NVAX | -0.02581 | -10.3% | 0.2663% | 2.4% |  |
| 2017-08-03 | DVAX@2004-02-19 | DVAX | -0.04271 | 5.9% | -0.2528% | -2.2% |  |
| 2021-12-07 | NET@2019-09-13 | NET | 0.04212 | 5.8% | 0.2441% | 2.2% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.00771 | 30.8% | -0.2373% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.86% against 0.84%).
- Against the market: long side 1.06% a year (Sharpe 0.83), short side -0.22% (Sharpe -0.17; positive = its names lagged the market); long share 126%. Raw: long 8.95%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.17% | -0.20 | 0.31 |
| mid | 24% | 0.21% | 0.23 | 0.33 |
| high | 95% | 0.80% | 0.68 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.054% | -6.4% | 1257 |
| HP@2004-01-02 | HP | 0.046% | 5.4% | 2517 |
| PFGC@2015-10-01 | PFGC | -0.036% | -4.3% | 942 |
| NVAX@2004-01-02 | NVAX | 0.034% | 4.1% | 985 |
| RRR@2016-04-27 | RRR | -0.033% | -3.9% | 858 |
| TEX@2004-01-02 | TEX | 0.031% | 3.7% | 2517 |
| UAUA@2006-02-02 | UAL | 0.030% | 3.6% | 2517 |
| MHO@2004-01-02 | MHO | 0.029% | 3.5% | 2517 |
| FFBC@2004-01-02 | FFBC | -0.029% | -3.5% | 2517 |
| GT@2004-01-02 | GT | 0.029% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | -0.00203 | 92.7% | -0.1881% | -2.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00193 | 88.3% | 0.1709% | 2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00185 | -84.5% | 0.1560% | 1.9% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00166 | -86.4% | -0.1435% | -1.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1323% | -1.6% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | 0.00211 | -57.4% | -0.1208% | -1.4% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00226 | 52.7% | 0.1191% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00105 | 112.2% | 0.1174% | 1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00123 | 91.1% | 0.1124% | 1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00106 | 99.8% | -0.1057% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.18 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **14,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
