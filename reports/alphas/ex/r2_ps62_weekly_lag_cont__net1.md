# r2_ps62_weekly_lag_cont__net1

Doubt test: z at lag 5 minus the mean of z at lags 3, 4, 6, 7 (strips plain reversal).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.68 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.81 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 14% / 4% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.23 |
| Sharpe, net, traded one session later | -2.02 |
| Sharpe, net of the cost model ($100M) | -8.46 |
| annual return, net of 5 bps | -5.15% |
| daily turnover | 47.6% |
| cost-model cost a year | 21.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.38 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.38 | 0.02 |
| residual Sharpe after momentum and reversal | 0.68 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.40 |
| rank IC x 100 | 0.17 | 0.07 |
| IC t-stat | 1.68 | 0.46 |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.08 |
| Sharpe, gross, best-net half-life | 0.48 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.27 | -2.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.80 | **0.68** | -0.02 | 0.10 | 0.04 |
| unsmoothed (h0) | 0.38 | 0.40 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.10 | 0.01 | -0.02 | 0.04 | 0.03 | -0.18 | -0.11 | 0.01 | -0.11 | 0.11 | 0.09 | 0.09 | 0.00 | 0.03 | 0.08 | -2.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.95 | 0.38 | -18.73% | 19.26% | 152.9% |
| 2 | -7.15 | 0.57 | -16.14% | 17.18% | 136.3% |
| 5 | -6.28 | 0.70 | -13.48% | 14.74% | 117.0% |
| 10 | -5.23 | 0.80 | -10.66% | 12.04% | 95.6% |
| 20 | -3.93 | 0.79 | -7.93% | 9.27% | 73.6% |
| 40 | -2.79 | 0.62 | -5.94% | 7.01% | 55.6% |
| 60 | -2.27 | 0.48 | -5.15% | 6.00% | 47.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | -0.08 | -0.01 | -0.09 | 0.17 | 0.10 | -0.08 | -0.03 | -0.12 | 0.13 | 0.15 | -0.08 | -0.03 | 0.03 | -0.02 | -0.09 | 0.25 | 0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 3.21 | -5.14 | 2.45 | -13.43 | 1.65 | -0.70 |
| 2013 | -0.17 | -0.77 | -11.48 | -0.51 | -19.96 | -0.79 | -5.06 |
| 2014 | 0.25 | 0.78 | -7.43 | 0.81 | -11.74 | -0.19 | -3.49 |
| 2015 | -0.05 | 0.27 | -6.21 | -0.59 | -9.68 | 0.93 | -2.16 |
| 2016 | 0.35 | 1.83 | -4.66 | 1.15 | -8.17 | 0.98 | -2.48 |
| 2017 | 0.30 | 0.05 | -8.28 | 1.16 | -11.52 | -0.49 | -4.30 |
| 2018 | 0.00 | 0.10 | -7.80 | 0.30 | -11.78 | 0.20 | -3.33 |
| 2019 | 0.30 | -0.35 | -6.05 | 0.31 | -10.24 | -0.53 | -2.66 |
| 2020 | 0.08 | 1.87 | -1.73 | 0.05 | -5.07 | 2.19 | -0.02 |
| 2021 | -0.04 | 0.47 | -4.30 | -0.02 | -7.47 | -0.07 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.80

- Top 1% of name-days: 33% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.57% against 1.63%).
- Against the market: long side 0.90% a year (Sharpe 0.72), short side 0.74% (Sharpe 0.70; positive = its names lagged the market); long share 55%. Raw: long 8.76%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.46% | 0.45 | 0.34 |
| mid | 42% | 0.68% | 0.63 | 0.34 |
| high | 30% | 0.49% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IFRX@2017-11-08 | IFRX | -0.088% | -5.4% | 20 |
| INHX@2004-06-04 |  | 0.060% | 3.7% | 40 |
| MARA@2014-07-28 | MARA | 0.053% | 3.2% | 251 |
| TLRY@2018-07-19 | TLRY | 0.042% | 2.6% | 588 |
| ALLK@2018-07-19 | ALLK | 0.040% | 2.4% | 610 |
| MOXC@2016-11-15 | MOXC | -0.038% | -2.4% | 85 |
| AVII@2004-01-02 | SRPT | 0.037% | 2.3% | 2328 |
| MRNA@2018-12-07 | MRNA | -0.035% | -2.2% | 525 |
| FUV@2017-09-21 | FUV | 0.034% | 2.1% | 232 |
| MGNX@2013-10-10 | MGNX | -0.034% | -2.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.01042 | -91.8% | -0.9565% | -5.9% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00440 | 140.1% | 0.6163% | 3.8% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.01829 | 23.4% | 0.4285% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00138 | 295.4% | 0.4086% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00146 | 199.7% | 0.2921% | 1.8% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01426 | -20.0% | 0.2853% | 1.8% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.01115 | 24.8% | 0.2765% | 1.7% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.00980 | 27.4% | -0.2684% | -1.6% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01182 | 19.7% | -0.2334% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2326% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.76% against 0.78%).
- Against the market: long side 0.33% a year (Sharpe 0.29), short side 0.46% (Sharpe 0.41; positive = its names lagged the market); long share 42%. Raw: long 8.21%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.32% | 0.31 | 0.34 |
| mid | 48% | 0.37% | 0.37 | 0.34 |
| high | 11% | 0.09% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.031% | 4.0% | 1951 |
| EXAS@2004-01-02 | EXAS | -0.030% | -3.9% | 2516 |
| NVTA@2015-02-12 | NVTA | -0.029% | -3.7% | 819 |
| PCG@2004-01-02 | PCG | 0.027% | 3.4% | 2517 |
| GME@2004-01-02 | GME | 0.027% | 3.4% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.025% | 3.2% | 2013 |
| EGHT@2004-01-02 | EGHT | -0.025% | -3.1% | 2307 |
| DXPE@2004-01-02 | DXPE | -0.025% | -3.1% | 2161 |
| YELL@2004-01-02 | YRCW | -0.025% | -3.1% | 1386 |
| RDFN@2017-07-28 | RDFN | 0.023% | 2.9% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2480% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1537% | 2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00104 | 134.8% | -0.1406% | -1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00143 | 85.3% | -0.1221% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00096 | 121.7% | 0.1174% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00087 | 130.0% | -0.1133% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00121 | 92.6% | 0.1116% | 1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00131 | -84.5% | -0.1109% | -1.4% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1108% | -1.4% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00194 | -52.4% | 0.1018% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.26 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **72,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
