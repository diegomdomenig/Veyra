# r2_sh76_constraint_x_disagreement__add_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: the two hinges added, -(max(xr(CI), 0) + max(DIS, 0)) (the additive model the product must beat).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0042 / -3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / -0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | -0.04 |
| residual Sharpe after momentum and reversal | 0.45 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.18 |
| rank IC x 100 | 0.08 | 0.57 |
| IC t-stat | 0.77 | 3.27 |
| P&L t-stat, gross, unsmoothed | 0.14 | -0.10 |
| Sharpe, gross, best-net half-life | 0.30 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.45** | -0.07 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.04 | 0.13 | -0.07 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | -0.32 | -0.17 | 0.26 | -0.77 | -0.11 | 0.06 | -0.09 | 0.08 | 0.19 | 0.17 | 0.22 | 0.10 | -0.26 | 0.71 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.04 | -1.37% | 1.20% | 9.5% |
| 2 | -0.38 | 0.10 | -0.77% | 0.72% | 5.7% |
| 5 | -0.26 | 0.14 | -0.53% | 0.56% | 4.5% |
| 10 | -0.18 | 0.16 | -0.38% | 0.47% | 3.7% |
| 20 | -0.10 | 0.20 | -0.22% | 0.39% | 3.1% |
| 40 | -0.00 | 0.26 | -0.01% | 0.34% | 2.7% |
| 60 | 0.05 | 0.30 | 0.10% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.11 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.93 | 0.64 | 1.51 | 0.65 | 0.93 | 0.64 |
| 2013 | 0.09 | 0.31 | -0.00 | 0.02 | -0.94 | 0.31 | -0.00 |
| 2014 | -0.17 | 0.75 | 0.44 | 0.44 | -0.51 | 0.75 | 0.44 |
| 2015 | 0.21 | 1.91 | 1.58 | 0.54 | -0.39 | 1.91 | 1.58 |
| 2016 | 0.66 | 2.46 | 2.16 | 2.39 | 1.49 | 2.46 | 2.16 |
| 2017 | -0.12 | -0.16 | -0.46 | 0.05 | -0.79 | -0.16 | -0.46 |
| 2018 | 0.02 | -0.36 | -0.67 | 0.19 | -0.72 | -0.36 | -0.67 |
| 2019 | 0.23 | 1.03 | 0.68 | 0.72 | -0.27 | 1.03 | 0.68 |
| 2020 | -1.00 | -2.06 | -2.23 | -2.44 | -2.86 | -2.06 | -2.23 |
| 2021 | 0.45 | 1.08 | 0.86 | 0.15 | -0.45 | 1.08 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.63% against 0.68%).
- Against the market: long side 0.83% a year (Sharpe 0.62), short side -0.19% (Sharpe -0.18; positive = its names lagged the market); long share 130%. Raw: long 8.71%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 552% | 3.73% | 0.89 | 0.37 |
| mid | -259% | -1.75% | -0.70 | 0.32 |
| high | -194% | -1.31% | -0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.063% | -9.3% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.046% | 6.8% | 2014 |
| PRTA@2012-12-21 | PRTA | 0.044% | 6.5% | 1911 |
| ENSG@2007-11-09 | ENSG | 0.037% | 5.4% | 2517 |
| SYNA@2004-01-02 | SYNA | -0.036% | -5.4% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.036% | -5.4% | 1449 |
| TWP@2004-01-02 | TREX | -0.036% | -5.3% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.036% | 5.3% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.036% | -5.3% | 2517 |
| LPX@2004-01-02 | LPX | -0.034% | -5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00135 | 281.1% | 0.3785% | 5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00119 | 171.6% | -0.2040% | -3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00120 | 119.6% | 0.1441% | 2.1% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00208 | 68.7% | 0.1428% | 2.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00218 | 55.7% | 0.1215% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1207% | 1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00140 | -82.8% | -0.1157% | -1.7% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00043 | 230.9% | 0.0997% | 1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00082 | 120.1% | -0.0986% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00058 | 170.8% | -0.0983% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: -110%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.15% against 0.09%).
- Against the market: long side 0.60% a year (Sharpe 0.48), short side -0.58% (Sharpe -0.62; positive = its names lagged the market); long share 2169%. Raw: long 8.49%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3325% | 2.92% | 0.80 | 0.35 |
| mid | -1654% | -1.45% | -0.74 | 0.33 |
| high | -1571% | -1.38% | -0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.055% | -62.1% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.034% | -38.8% | 2517 |
| EXPE@2005-08-09 | EXPE | -0.031% | -35.6% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.030% | 34.4% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.030% | -33.8% | 1449 |
| DPZ@2004-07-13 | DPZ | -0.029% | -33.4% | 2517 |
| TWP@2004-01-02 | TREX | -0.028% | -32.4% | 2517 |
| PEGA@2004-01-02 | PEGA | 0.027% | 30.6% | 2517 |
| ROG@2004-01-02 | ROG | 0.027% | 30.5% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.027% | 30.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00090 | 281.1% | 0.2533% | 28.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00142 | 119.6% | 0.1701% | 19.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1688% | -19.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1288% | 14.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00150 | -82.8% | -0.1242% | -14.1% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00116 | -89.9% | -0.1044% | -11.9% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00082 | 120.1% | -0.0990% | -11.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00091 | 108.3% | -0.0984% | -11.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00069 | 130.0% | -0.0899% | -10.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00090 | 98.0% | -0.0879% | -10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.21 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **79,249**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
