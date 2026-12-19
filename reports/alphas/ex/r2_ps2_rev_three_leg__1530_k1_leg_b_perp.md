# r2_ps2_rev_three_leg__1530_k1_leg_b_perp

Doubt test at 15:30: minus today's open -> VWAP leg net of minus today's VWAP -> 15:30 leg and -z of close t-1 -> 15:30, by cross-sectional OLS.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.20 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.53 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.99 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 13.9% |
| cost-model cost a year | 5.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.32 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.04 |
| residual Sharpe after momentum and reversal | 0.20 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.28 |
| rank IC x 100 | 0.15 | 0.03 |
| IC t-stat | 1.68 | 0.22 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.13 |
| Sharpe, gross, best-net half-life | 0.29 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.20** | 0.11 | 0.18 | 0.21 |
| unsmoothed (h0) | 0.45 | 0.30 | 0.03 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.14 | 0.05 | -0.06 | 0.08 | 0.14 | 0.15 | -0.24 | 0.16 | -0.01 | -0.08 | -0.04 | -0.04 | -0.03 | 0.12 | 0.13 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.45 | 0.45 | -16.08% | 16.59% | 131.7% |
| 2 | -5.02 | 0.44 | -8.95% | 9.48% | 75.3% |
| 5 | -3.05 | 0.54 | -5.51% | 6.23% | 49.4% |
| 10 | -1.99 | 0.57 | -3.60% | 4.37% | 34.7% |
| 20 | -1.34 | 0.49 | -2.40% | 3.04% | 24.1% |
| 40 | -0.97 | 0.37 | -1.72% | 2.12% | 16.9% |
| 60 | -0.84 | 0.29 | -1.48% | 1.75% | 13.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.10 | -0.03 | -0.01 | 0.02 | 0.05 | 0.11 | 0.14 | 0.04 | -0.18 | 0.08 | 0.12 | -0.06 | 0.04 | 0.10 | -0.06 | 0.16 | 0.00 | -0.01 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.70 | -1.90 | 3.44 | -10.41 | 0.34 | -0.96 |
| 2013 | 0.62 | 2.29 | -1.72 | 2.67 | -13.03 | -0.11 | -1.77 |
| 2014 | -0.18 | -0.09 | -3.48 | -0.24 | -14.09 | -0.74 | -2.06 |
| 2015 | 0.12 | 0.66 | -2.20 | 0.47 | -9.54 | 0.57 | -0.66 |
| 2016 | 0.34 | -0.10 | -2.65 | 0.91 | -9.71 | -0.93 | -1.99 |
| 2017 | -0.28 | 1.51 | -1.96 | -1.59 | -15.29 | 0.34 | -1.11 |
| 2018 | 0.20 | -0.68 | -4.33 | 1.09 | -10.56 | -3.06 | -4.51 |
| 2019 | -0.10 | -1.34 | -4.63 | -0.58 | -11.89 | -0.15 | -1.58 |
| 2020 | -0.37 | 0.51 | -0.96 | -0.35 | -5.99 | 1.96 | 1.08 |
| 2021 | 0.43 | 1.65 | -0.29 | 0.48 | -7.56 | 2.19 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: 27% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.92% against 1.02%).
- Against the market: long side 0.44% a year (Sharpe 0.42), short side 0.57% (Sharpe 0.60; positive = its names lagged the market); long share 44%. Raw: long 8.31%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.91% | 0.98 | 0.33 |
| mid | 9% | 0.09% | 0.10 | 0.34 |
| high | 2% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -4.5% | 2014 |
| ITCI@2014-01-31 | ITCI | 0.042% | 4.1% | 1595 |
| OSTK@2004-01-02 | OSTK | 0.042% | 4.1% | 2181 |
| NVAX@2004-01-02 | NVAX | -0.033% | -3.2% | 985 |
| PTLA@2013-05-22 |  | 0.031% | 3.0% | 1445 |
| GFF@2004-01-02 | GFF | -0.031% | -3.0% | 2517 |
| CVM@2004-01-02 | CVM | 0.030% | 3.0% | 469 |
| AVII@2004-01-02 | SRPT | 0.028% | 2.8% | 2328 |
| BCRX@2004-01-02 | BCRX | -0.028% | -2.8% | 987 |
| GME@2004-01-02 | GME | 0.028% | 2.7% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00140 | 281.1% | -0.3925% | -3.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00360 | 85.8% | 0.3093% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00139 | 193.5% | 0.2691% | 2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00121 | 199.7% | 0.2423% | 2.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00533 | -41.2% | -0.2195% | -2.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00184 | 110.5% | 0.2037% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00150 | 130.0% | 0.1946% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00171 | 103.9% | 0.1777% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1629% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1499% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.73% against 0.76%).
- Against the market: long side 0.08% a year (Sharpe 0.08), short side 0.69% (Sharpe 0.76; positive = its names lagged the market); long share 10%. Raw: long 7.96%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 1.37% | 1.49 | 0.32 |
| mid | -10% | -0.08% | -0.08 | 0.34 |
| high | -69% | -0.53% | -0.57 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.045% | -5.8% | 984 |
| GME@2004-01-02 | GME | -0.043% | -5.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.040% | -5.3% | 2013 |
| SPWRA@2008-09-30 | SPWR | -0.030% | -4.0% | 2331 |
| GIII@2004-01-02 | GIII | -0.028% | -3.7% | 2517 |
| AERI@2013-10-25 | AERI | 0.027% | 3.6% | 1706 |
| ONCE@2015-01-30 |  | -0.027% | -3.6% | 976 |
| MED@2004-01-02 | MED | 0.027% | 3.5% | 2517 |
| CMTL@2004-01-02 | CMTL | 0.027% | 3.5% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.027% | -3.5% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2474% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1978% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00065 | 281.1% | -0.1821% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00085 | 199.7% | 0.1695% | 2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00152 | 95.2% | 0.1449% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1350% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00140 | 92.7% | 0.1294% | 1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00129 | 99.8% | -0.1289% | -1.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00148 | 85.8% | 0.1272% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1224% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **78,255**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
