# r2_pm59_seasonality_resid__y3

enow over year 3 only (lag profile).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.49 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.49 |
| residual Sharpe after momentum and reversal | 0.39 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.53 |
| rank IC x 100 | 0.27 | 0.36 |
| IC t-stat | 3.70 | 4.00 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.47 |
| Sharpe, gross, best-net half-life | 0.21 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.22 |
| best-net half-life | 40 | 20 |
| style R² | 0.24 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.42 | **0.39** | 0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.41 | 0.40 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | 0.07 | 0.08 | -0.03 | 0.03 | 0.30 | 0.02 | 0.38 | 0.02 | -0.25 | -0.30 | -0.19 | -0.19 | 0.25 | 0.24 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.21 | 0.41 | -3.39% | 3.77% | 30.0% |
| 2 | -0.90 | 0.39 | -1.41% | 1.76% | 14.0% |
| 5 | -0.53 | 0.42 | -0.85% | 1.28% | 10.1% |
| 10 | -0.39 | 0.38 | -0.64% | 1.01% | 8.0% |
| 20 | -0.31 | 0.31 | -0.51% | 0.78% | 6.2% |
| 40 | -0.29 | 0.21 | -0.50% | 0.62% | 4.9% |
| 60 | -0.30 | 0.14 | -0.54% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.21 | 0.20 | 0.16 | 0.14 | 0.19 | 0.19 | 0.20 | 0.22 | 0.22 | 0.20 | 0.20 | 0.16 | 0.16 | 0.12 | 0.07 | 0.09 | 0.04 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.63 | 0.23 | 1.08 | -2.61 | -0.07 | -0.90 |
| 2013 | -0.04 | -0.44 | -1.82 | -0.74 | -4.74 | -0.79 | -1.56 |
| 2014 | 0.16 | 0.74 | -0.41 | -0.42 | -3.48 | 1.62 | 0.96 |
| 2015 | 0.52 | 1.97 | 0.82 | 2.19 | -0.88 | 1.55 | 1.01 |
| 2016 | 0.29 | 0.01 | -0.91 | 0.17 | -2.34 | -1.18 | -1.67 |
| 2017 | 0.49 | -0.06 | -1.08 | 0.89 | -1.87 | -1.18 | -1.78 |
| 2018 | 0.72 | 1.75 | 0.85 | 2.82 | 0.40 | 1.07 | 0.58 |
| 2019 | -0.15 | -2.07 | -3.12 | -1.54 | -4.14 | -1.04 | -1.59 |
| 2020 | 0.30 | 1.32 | 0.63 | 0.65 | -1.25 | 1.62 | 1.28 |
| 2021 | 0.07 | -0.41 | -1.11 | -0.81 | -2.92 | -0.29 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.42

- Top 1% of name-days: -45% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.65% against 0.68%).
- Against the market: long side 0.33% a year (Sharpe 0.31), short side 0.33% (Sharpe 0.35; positive = its names lagged the market); long share 50%. Raw: long 8.21%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.29% | 0.33 | 0.34 |
| mid | 30% | 0.20% | 0.22 | 0.33 |
| high | 27% | 0.18% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -5.4% | 2285 |
| TGTX@2013-05-30 | TGTX | -0.036% | -5.3% | 1249 |
| TDW@2004-01-02 | TDW | 0.035% | 5.1% | 1465 |
| EXAS@2004-01-02 | EXAS | 0.032% | 4.8% | 2517 |
| PANL@2004-01-02 | OLED | -0.032% | -4.8% | 2517 |
| ARM@2004-01-02 | MTOR | -0.031% | -4.6% | 2289 |
| GIII@2004-01-02 | GIII | 0.030% | 4.4% | 2517 |
| BAS@2005-12-09 | BAS | 0.029% | 4.2% | 1383 |
| ABD@2005-08-17 | ACCO | -0.029% | -4.2% | 2454 |
| WFR@2004-01-02 | SUNE | -0.028% | -4.1% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00229 | -82.8% | -0.1892% | -2.8% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00201 | -89.9% | 0.1809% | 2.7% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1694% | 2.5% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00256 | 60.6% | 0.1554% | 2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00137 | 99.8% | -0.1371% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1308% | 1.9% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00175 | 71.9% | 0.1260% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1254% | -1.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00179 | -69.4% | -0.1241% | -1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00096 | 124.5% | -0.1191% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -56% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.67% against 0.63%).
- Against the market: long side 0.32% a year (Sharpe 0.32), short side 0.31% (Sharpe 0.32; positive = its names lagged the market); long share 51%. Raw: long 8.19%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.24% | 0.27 | 0.34 |
| mid | 47% | 0.30% | 0.34 | 0.33 |
| high | 15% | 0.10% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCI@2004-01-02 | LCI | -0.035% | -5.5% | 1639 |
| EXAS@2004-01-02 | EXAS | 0.033% | 5.2% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.032% | -5.1% | 1249 |
| ARM@2004-01-02 | MTOR | -0.031% | -4.9% | 2289 |
| PVH@2004-01-02 | PVH | -0.031% | -4.8% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.030% | 4.8% | 2517 |
| CYRX@2015-07-24 | CYRX | 0.029% | 4.6% | 588 |
| NRG@2004-03-25 | NRG | -0.029% | -4.5% | 2517 |
| W@2014-10-02 | W | 0.029% | 4.5% | 1073 |
| SRNE@2013-10-25 | SRNE | 0.028% | 4.5% | 577 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00223 | 83.4% | 0.1856% | 2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00100 | 170.8% | 0.1706% | 2.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00198 | -69.4% | -0.1376% | -2.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00159 | -82.8% | -0.1316% | -2.1% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1278% | 2.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00204 | 60.6% | 0.1238% | 2.0% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | 0.00220 | 55.9% | 0.1232% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00105 | 112.4% | -0.1175% | -1.9% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00228 | -51.0% | 0.1165% | 1.8% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00153 | -75.5% | -0.1156% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.26 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **45,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
