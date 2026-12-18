# r2_fq2_cbop_true__xres

The main score without pre-revenue research firms (revenue < 2 x R&D, FQC16).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 6.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.18 |
| residual Sharpe after momentum and reversal | 0.71 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.27 |
| rank IC x 100 | 0.63 | 0.81 |
| IC t-stat | 6.68 | 5.09 |
| P&L t-stat, gross, unsmoothed | 2.18 | 0.50 |
| Sharpe, gross, best-net half-life | 0.76 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.01 |
| best-net half-life | 0 | 60 |
| style R² | 0.30 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.71** | 0.12 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.76 | 0.71 | 0.12 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.19 | 0.08 | 0.03 | -0.13 | 0.23 | 0.05 | 0.16 | 0.14 | -0.08 | -0.24 | 0.24 | -0.24 | 0.06 | 0.30 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 0.76 | 0.79% | 0.34% | 2.7% |
| 2 | 0.40 | 0.70 | 0.71% | 0.30% | 2.4% |
| 5 | 0.35 | 0.65 | 0.63% | 0.28% | 2.3% |
| 10 | 0.31 | 0.61 | 0.56% | 0.28% | 2.2% |
| 20 | 0.29 | 0.59 | 0.51% | 0.27% | 2.1% |
| 40 | 0.33 | 0.63 | 0.58% | 0.26% | 2.1% |
| 60 | 0.38 | 0.68 | 0.66% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.61 | 0.59 | 0.59 | 0.57 | 0.57 | 0.57 | 0.56 | 0.56 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.52 | 0.53 | 0.53 | 0.52 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | -0.48 | -0.83 | -0.48 | -0.83 | -0.48 | -0.83 |
| 2013 | -0.08 | -1.33 | -1.75 | -1.33 | -1.75 | -1.33 | -1.75 |
| 2014 | 0.88 | 1.21 | 0.83 | 1.21 | 0.83 | 1.21 | 0.83 |
| 2015 | 0.93 | 2.60 | 2.24 | 2.60 | 2.24 | 2.60 | 2.24 |
| 2016 | 0.27 | 0.53 | 0.15 | 0.53 | 0.15 | 0.53 | 0.15 |
| 2017 | 0.92 | 1.04 | 0.64 | 1.04 | 0.64 | 1.04 | 0.64 |
| 2018 | 1.03 | 2.15 | 1.79 | 2.15 | 1.79 | 2.15 | 1.79 |
| 2019 | 0.09 | -0.59 | -0.98 | -0.59 | -0.98 | -0.59 | -0.98 |
| 2020 | 0.28 | -0.16 | -0.43 | -0.16 | -0.43 | -0.16 | -0.43 |
| 2021 | 1.57 | 2.25 | 2.01 | 2.25 | 2.01 | 2.25 | 2.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -66% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.57% against 1.38%).
- Against the market: long side 0.90% a year (Sharpe 0.56), short side 0.46% (Sharpe 0.31; positive = its names lagged the market); long share 66%. Raw: long 8.77%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.53% | 0.54 | 0.32 |
| mid | 38% | 0.53% | 0.55 | 0.34 |
| high | 23% | 0.32% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -6.4% | 2285 |
| MED@2004-01-02 | MED | 0.068% | 4.9% | 2465 |
| STMP@2004-01-02 |  | 0.066% | 4.8% | 2424 |
| SGMS@2004-01-02 | SGMS | 0.056% | 4.1% | 2358 |
| TASR@2004-01-02 | AXON | 0.053% | 3.9% | 2266 |
| UBNT@2011-10-14 | UI | 0.053% | 3.9% | 2300 |
| MANH@2004-01-02 | MANH | 0.053% | 3.8% | 2480 |
| CVNA@2017-04-28 | CVNA | -0.052% | -3.8% | 903 |
| DPZ@2004-07-13 | DPZ | 0.049% | 3.6% | 2477 |
| ENPH@2012-03-30 | ENPH | 0.048% | 3.5% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00248 | 146.0% | 0.3619% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00141 | 145.0% | -0.2043% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00170 | 114.4% | -0.1941% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00278 | 68.6% | -0.1905% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00158 | 120.1% | -0.1902% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00176 | 103.9% | -0.1824% | -1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00130 | 134.8% | -0.1748% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1617% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00136 | 108.0% | -0.1470% | -1.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00146 | 91.1% | 0.1332% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.52 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **54,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
