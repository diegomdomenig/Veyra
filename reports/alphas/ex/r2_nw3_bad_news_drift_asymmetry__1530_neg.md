# r2_nw3_bad_news_drift_asymmetry__1530_neg

[1530] negative leg only (z1530[t] <= -1), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 30% / -13% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0048 / 1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.72 |
| residual Sharpe after momentum and reversal | 0.94 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.71 |
| rank IC x 100 | -0.03 | -0.22 |
| IC t-stat | -0.15 | -1.59 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.43 |
| Sharpe, gross, best-net half-life | 0.44 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.94** | 0.03 | -0.15 | 0.06 |
| unsmoothed (h0) | 0.70 | 0.92 | 0.02 | -0.19 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.02 | 0.23 | -0.28 | -0.12 | 0.35 | 0.08 | 0.14 | 0.08 | -0.12 | -0.10 | -0.01 | -0.06 | 0.07 | 0.25 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.70 | -1.32% | 2.95% | 23.4% |
| 2 | -0.19 | 0.75 | -0.44% | 1.92% | 15.3% |
| 5 | -0.24 | 0.58 | -0.48% | 1.41% | 11.2% |
| 10 | -0.21 | 0.48 | -0.38% | 1.01% | 8.1% |
| 20 | -0.13 | 0.43 | -0.23% | 0.71% | 5.6% |
| 40 | -0.03 | 0.44 | -0.04% | 0.51% | 4.1% |
| 60 | -0.03 | 0.39 | -0.04% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.01 | -0.01 | -0.02 | 0.03 | 0.02 | 0.00 | 0.01 | 0.05 | 0.11 | 0.12 | 0.19 | 0.12 | 0.26 | 0.20 | 0.24 | 0.28 | 0.30 | 0.31 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.16 | -1.18 | 0.11 | -1.16 | -0.52 | -1.07 |
| 2013 | -0.25 | 0.67 | -0.54 | 1.31 | -0.19 | -1.83 | -2.49 |
| 2014 | 0.68 | -0.01 | -1.30 | 0.19 | -1.41 | 0.43 | -0.20 |
| 2015 | 0.77 | 1.43 | 0.41 | 1.31 | 0.01 | 0.96 | 0.45 |
| 2016 | -1.23 | -0.77 | -1.78 | -0.59 | -1.77 | -1.08 | -1.56 |
| 2017 | 0.45 | 1.01 | -0.06 | 1.22 | -0.06 | 2.78 | 2.25 |
| 2018 | 0.34 | 1.45 | 0.41 | 1.46 | 0.13 | 1.19 | 0.71 |
| 2019 | 0.23 | -0.45 | -1.33 | -1.57 | -2.76 | 0.72 | 0.26 |
| 2020 | -0.13 | 2.42 | 1.80 | 1.76 | 0.91 | 0.85 | 0.52 |
| 2021 | -0.85 | 0.90 | 0.08 | 1.47 | 0.38 | 0.31 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: -77% of the gross P&L (30% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.64% against 1.74%).
- Against the market: long side -0.52% a year (Sharpe -0.36), short side 2.26% (Sharpe 0.84; positive = its names lagged the market); long share -30%. Raw: long 7.15%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.04 | 0.22 |
| mid | 49% | 0.85% | 0.59 | 0.29 |
| high | 48% | 0.83% | 0.54 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.155% | -8.9% | 523 |
| NKTR@2004-01-02 | NKTR | 0.111% | 6.4% | 2514 |
| ALNY@2004-05-28 | ALNY | -0.086% | -5.0% | 2514 |
| MTSC@2004-01-02 |  | -0.085% | -4.9% | 2345 |
| VVUS@2004-01-02 | VVUS | -0.081% | -4.7% | 628 |
| VRX@2004-01-02 | BHC | 0.075% | 4.3% | 2514 |
| MNK@2013-07-01 | MNK | 0.075% | 4.3% | 1302 |
| AAPL@2004-01-02 | AAPL | -0.074% | -4.3% | 2514 |
| CD@2004-01-02 | CAR | 0.073% | 4.2% | 2514 |
| ENDP@2004-01-02 | ENDP | -0.071% | -4.1% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01059 | -62.3% | 0.6598% | 3.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00727 | 87.0% | -0.6322% | -3.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00667 | 83.9% | -0.5593% | -3.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00696 | 77.5% | -0.5397% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00716 | 74.6% | -0.5339% | -3.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00812 | -59.5% | 0.4830% | 2.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01057 | -44.4% | 0.4696% | 2.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00675 | -61.9% | 0.4183% | 2.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00321 | 124.5% | -0.4001% | -2.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00723 | 51.7% | -0.3740% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -95% of the gross P&L (35% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.89% against 1.87%).
- Against the market: long side -0.69% a year (Sharpe -0.46), short side 2.55% (Sharpe 0.82; positive = its names lagged the market); long share -37%. Raw: long 7.02%, short -5.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.25% | 0.17 | 0.22 |
| mid | 41% | 0.76% | 0.46 | 0.29 |
| high | 46% | 0.86% | 0.49 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.108% | -5.8% | 500 |
| VRX@2004-01-02 | BHC | 0.104% | 5.6% | 2487 |
| MTSC@2004-01-02 |  | -0.096% | -5.1% | 2318 |
| AVII@2004-01-02 | SRPT | -0.089% | -4.8% | 2298 |
| MAT@2004-01-02 | MAT | -0.088% | -4.7% | 2487 |
| IMMU@2004-01-02 |  | -0.086% | -4.6% | 896 |
| ENDP@2004-01-02 | ENDP | -0.083% | -4.5% | 1948 |
| CD@2004-01-02 | CAR | 0.083% | 4.4% | 2487 |
| ARIA@2004-01-02 |  | 0.082% | 4.4% | 1257 |
| VVUS@2004-01-02 | VVUS | -0.082% | -4.4% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00939 | 77.5% | -0.7282% | -3.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01153 | -62.3% | 0.7183% | 3.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00567 | 124.5% | -0.7053% | -3.8% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.01068 | -62.8% | 0.6708% | 3.6% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01030 | -61.9% | 0.6381% | 3.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00800 | 74.6% | -0.5969% | -3.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00683 | 87.0% | -0.5943% | -3.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00782 | 73.9% | -0.5772% | -3.1% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00963 | 57.0% | -0.5484% | -2.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00543 | 99.8% | -0.5415% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.14 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **33,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
