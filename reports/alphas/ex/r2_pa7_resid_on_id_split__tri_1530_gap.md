# r2_pa7_resid_on_id_split__tri_1530_gap

__tri_1530 minus 0.5 x the overnight residual of t (today's gap) over its 63-session sd.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.11 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.44 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 9.8% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 1.29% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 0.93 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.34 | 0.93 |
| residual Sharpe after momentum and reversal | 1.11 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.44 | 0.98 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 3.82 | 3.54 |
| P&L t-stat, gross, unsmoothed | 3.43 | 2.72 |
| Sharpe, gross, best-net half-life | 1.31 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.35 |
| best-net half-life | 10 | 20 |
| style R² | 0.41 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.38 | **1.11** | 0.03 | 0.37 | 0.40 |
| unsmoothed (h0) | 1.34 | 1.06 | 0.05 | 0.46 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.30 | 0.04 | -0.11 | 0.08 | 0.23 | 0.07 | -0.57 | 0.10 | -0.15 | -0.01 | 0.12 | 0.07 | 0.09 | 0.07 | 0.41 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 1.34 | -3.63% | 6.62% | 52.5% |
| 2 | 0.27 | 1.35 | 0.66% | 2.34% | 18.6% |
| 5 | 0.57 | 1.38 | 1.25% | 1.53% | 12.1% |
| 10 | 0.60 | 1.31 | 1.25% | 1.23% | 9.8% |
| 20 | 0.55 | 1.19 | 1.12% | 1.07% | 8.5% |
| 40 | 0.47 | 1.04 | 0.99% | 0.97% | 7.7% |
| 60 | 0.45 | 0.99 | 0.99% | 0.94% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.25 | 0.18 | 0.27 | 0.27 | 0.20 | 0.20 | 0.19 | 0.20 | 0.21 | 0.19 | 0.20 | 0.20 | 0.19 | 0.14 | 0.13 | 0.15 | 0.10 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.97 | 0.50 | 0.79 | -4.98 | 2.24 | 1.08 |
| 2013 | 0.22 | 1.40 | -0.28 | 0.65 | -5.88 | 1.49 | 0.09 |
| 2014 | 0.53 | 0.38 | -0.92 | 1.15 | -3.64 | -0.22 | -1.28 |
| 2015 | 0.42 | 0.96 | -0.38 | 1.34 | -4.09 | 0.42 | -0.65 |
| 2016 | 0.50 | 1.57 | 0.50 | 1.84 | -2.28 | 1.61 | 0.72 |
| 2017 | 0.54 | 1.31 | -0.25 | 2.10 | -3.89 | 1.42 | 0.14 |
| 2018 | 0.62 | 2.53 | 1.20 | 3.31 | -1.79 | 2.03 | 0.91 |
| 2019 | -0.11 | 0.29 | -1.02 | -0.50 | -5.41 | 0.55 | -0.55 |
| 2020 | 0.76 | 2.11 | 1.76 | 2.20 | 0.96 | 2.03 | 1.71 |
| 2021 | 0.41 | 2.46 | 1.63 | 1.78 | -0.85 | 2.34 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.38

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 3.05% against 3.03%).
- Against the market: long side 1.64% a year (Sharpe 1.46), short side 1.39% (Sharpe 1.17; positive = its names lagged the market); long share 54%. Raw: long 9.52%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.88% | 0.96 | 0.32 |
| mid | 37% | 1.14% | 1.16 | 0.34 |
| high | 33% | 1.01% | 1.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.043% | 1.4% | 2517 |
| GME@2004-01-02 | GME | 0.040% | 1.3% | 2185 |
| INSM@2004-01-02 | INSM | 0.037% | 1.2% | 1987 |
| PTCT@2013-06-20 | PTCT | 0.033% | 1.1% | 1777 |
| GLNG@2004-01-02 | GLNG | 0.029% | 1.0% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.0% | 901 |
| TK@2004-01-02 | TK | -0.029% | -0.9% | 1742 |
| CRR@2004-01-02 | CRR | -0.027% | -0.9% | 1721 |
| SEDG@2015-03-26 | SEDG | 0.026% | 0.9% | 1399 |
| VRX@2004-01-02 | BHC | -0.026% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1876% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00152 | 103.9% | 0.1585% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1569% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1528% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1238% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1186% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1135% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1132% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1088% | 0.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00166 | 65.2% | -0.1081% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.34

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 3.28% against 3.24%).
- Against the market: long side 1.73% a year (Sharpe 1.36), short side 1.51% (Sharpe 1.21; positive = its names lagged the market); long share 53%. Raw: long 9.62%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.00% | 1.03 | 0.32 |
| mid | 40% | 1.29% | 1.11 | 0.34 |
| high | 30% | 0.96% | 0.97 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.041% | 1.3% | 1981 |
| GLNG@2004-01-02 | GLNG | 0.036% | 1.1% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.031% | 1.0% | 2517 |
| TK@2004-01-02 | TK | -0.030% | -0.9% | 1742 |
| TGI@2004-01-02 | TGI | 0.029% | 0.9% | 2517 |
| OMER@2009-10-08 | OMER | -0.026% | -0.8% | 1693 |
| SEDG@2015-03-26 | SEDG | 0.026% | 0.8% | 1399 |
| LE@2014-04-07 | LE | 0.025% | 0.8% | 1651 |
| TGTX@2013-05-30 | TGTX | -0.025% | -0.8% | 1408 |
| VIA.B@2004-01-02 | VIAC | -0.025% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1616% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1365% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00081 | 151.2% | -0.1229% | -0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00117 | 103.9% | 0.1219% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1214% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00107 | 99.8% | 0.1066% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00112 | 95.1% | -0.1064% | -0.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1052% | -0.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00160 | 65.2% | -0.1042% | -0.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00147 | 69.1% | -0.1018% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.34 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **22,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
