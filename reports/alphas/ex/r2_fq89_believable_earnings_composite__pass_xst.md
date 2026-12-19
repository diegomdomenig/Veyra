# r2_fq89_believable_earnings_composite__pass_xst

__pass over the four components of __xst (at least 2 computable).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.41 |
| IC t-stat (Newey-West, 10 lags) | 7.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0047 / 6.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.20 |
| residual Sharpe after momentum and reversal | 0.85 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.34 |
| rank IC x 100 | 0.56 | 0.75 |
| IC t-stat | 7.20 | 5.88 |
| P&L t-stat, gross, unsmoothed | 2.49 | 0.55 |
| Sharpe, gross, best-net half-life | 0.87 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.85** | 0.11 | -0.02 | 0.11 |
| unsmoothed (h0) | 0.89 | 0.85 | 0.11 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.15 | -0.09 | 0.09 | 0.02 | -0.13 | 0.25 | 0.16 | 0.29 | 0.10 | -0.16 | -0.36 | 0.03 | -0.32 | 0.15 | 0.31 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.89 | 0.66% | 0.38% | 3.0% |
| 2 | 0.44 | 0.83 | 0.63% | 0.33% | 2.6% |
| 5 | 0.42 | 0.80 | 0.61% | 0.30% | 2.4% |
| 10 | 0.41 | 0.78 | 0.60% | 0.28% | 2.3% |
| 20 | 0.45 | 0.80 | 0.65% | 0.27% | 2.1% |
| 40 | 0.50 | 0.85 | 0.73% | 0.26% | 2.0% |
| 60 | 0.53 | 0.87 | 0.76% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.54 | 0.54 | 0.53 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.50 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | -0.58 | -1.07 | -0.58 | -1.07 | -0.61 | -1.00 |
| 2013 | 0.05 | -1.46 | -2.03 | -1.46 | -2.03 | -1.15 | -1.59 |
| 2014 | 0.79 | 0.69 | 0.20 | 0.69 | 0.20 | 0.28 | -0.11 |
| 2015 | 0.68 | 2.58 | 2.13 | 2.58 | 2.13 | 2.71 | 2.34 |
| 2016 | 0.32 | 0.79 | 0.29 | 0.79 | 0.29 | 0.63 | 0.23 |
| 2017 | 0.89 | 1.67 | 1.17 | 1.67 | 1.17 | 1.33 | 0.94 |
| 2018 | 0.98 | 2.65 | 2.21 | 2.65 | 2.21 | 2.30 | 1.96 |
| 2019 | 0.14 | -0.62 | -1.10 | -0.62 | -1.10 | -1.22 | -1.60 |
| 2020 | 0.19 | -0.14 | -0.52 | -0.14 | -0.52 | 0.84 | 0.54 |
| 2021 | 1.21 | 2.65 | 2.30 | 2.65 | 2.30 | 2.49 | 2.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -51% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.52% against 1.29%).
- Against the market: long side 0.84% a year (Sharpe 0.72), short side 0.44% (Sharpe 0.44; positive = its names lagged the market); long share 66%. Raw: long 8.71%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.70% | 0.93 | 0.30 |
| mid | 24% | 0.31% | 0.40 | 0.33 |
| high | 23% | 0.29% | 0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.051% | 4.0% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.048% | 3.7% | 1449 |
| UBNT@2011-10-14 | UI | 0.047% | 3.6% | 2307 |
| MPWR@2004-11-19 | MPWR | 0.043% | 3.3% | 2468 |
| GME@2004-01-02 | GME | -0.043% | -3.3% | 2285 |
| AVII@2004-01-02 | SRPT | -0.040% | -3.1% | 2328 |
| VC@2011-01-10 | VC | -0.038% | -2.9% | 2306 |
| MANH@2004-01-02 | MANH | 0.037% | 2.9% | 2480 |
| MED@2004-01-02 | MED | 0.037% | 2.9% | 2465 |
| ENTG@2004-01-02 | ENTG | 0.037% | 2.8% | 2479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00136 | 171.6% | -0.2334% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00133 | 146.0% | 0.1946% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1602% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00124 | 110.5% | -0.1376% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1360% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1304% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00119 | 106.0% | -0.1258% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1135% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00107 | 103.9% | -0.1114% | -0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00120 | 86.9% | -0.1045% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.48 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **89,819**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
