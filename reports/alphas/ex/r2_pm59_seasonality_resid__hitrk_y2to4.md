# r2_pm59_seasonality_resid__hitrk_y2to4

Hit rate over years 2-4, ties broken by the rank average.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.11 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.64 |
| residual Sharpe after momentum and reversal | 0.71 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.67 |
| rank IC x 100 | 0.32 | 0.44 |
| IC t-stat | 4.42 | 5.05 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.02 |
| Sharpe, gross, best-net half-life | 0.21 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.71** | 0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.75 | 0.71 | 0.05 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.06 | 0.09 | -0.04 | -0.03 | 0.32 | 0.02 | 0.52 | 0.03 | -0.32 | -0.37 | -0.21 | -0.26 | 0.27 | 0.39 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.11 | 0.75 | -4.38% | 5.18% | 41.1% |
| 2 | -1.16 | 0.54 | -1.79% | 2.38% | 18.9% |
| 5 | -0.68 | 0.44 | -1.12% | 1.58% | 12.6% |
| 10 | -0.51 | 0.32 | -0.88% | 1.19% | 9.4% |
| 20 | -0.38 | 0.24 | -0.71% | 0.91% | 7.2% |
| 40 | -0.27 | 0.21 | -0.53% | 0.70% | 5.5% |
| 60 | -0.20 | 0.21 | -0.42% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.26 | 0.20 | 0.17 | 0.10 | 0.14 | 0.15 | 0.13 | 0.10 | 0.11 | 0.09 | 0.09 | 0.08 | 0.08 | 0.06 | 0.04 | 0.01 | -0.03 | -0.07 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.65 | -3.84 | 1.65 | -3.84 | 0.21 | -0.36 |
| 2013 | 0.44 | 2.33 | -3.48 | 2.33 | -3.48 | -1.74 | -2.43 |
| 2014 | 0.00 | -0.06 | -4.56 | -0.06 | -4.56 | 0.66 | 0.08 |
| 2015 | 0.56 | 2.97 | -1.23 | 2.97 | -1.23 | 2.10 | 1.56 |
| 2016 | 0.77 | 1.51 | -2.14 | 1.51 | -2.14 | -1.44 | -1.82 |
| 2017 | 1.01 | 3.72 | -0.69 | 3.72 | -0.69 | 0.86 | 0.39 |
| 2018 | 0.11 | 0.49 | -3.55 | 0.49 | -3.55 | -0.86 | -1.37 |
| 2019 | 0.13 | -0.35 | -4.43 | -0.35 | -4.43 | 0.47 | 0.06 |
| 2020 | 0.16 | -0.23 | -3.08 | -0.23 | -3.08 | 1.40 | 1.10 |
| 2021 | -0.33 | -1.79 | -4.68 | -1.79 | -4.68 | -0.08 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: -51% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.07% against 1.06%).
- Against the market: long side 0.52% a year (Sharpe 0.66), short side 0.52% (Sharpe 0.58; positive = its names lagged the market); long share 50%. Raw: long 8.39%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.56% | 0.70 | 0.33 |
| mid | 21% | 0.22% | 0.27 | 0.33 |
| high | 26% | 0.28% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -5.5% | 2285 |
| W@2014-10-02 | W | 0.037% | 3.5% | 1073 |
| PCG@2004-01-02 | PCG | -0.031% | -2.9% | 2517 |
| PVH@2004-01-02 | PVH | -0.031% | -2.9% | 2517 |
| STRP@2013-08-01 |  | 0.029% | 2.7% | 401 |
| DXCM@2005-04-14 | DXCM | 0.028% | 2.6% | 2517 |
| BW@2004-01-02 | MTRN | -0.027% | -2.6% | 2517 |
| CACC@2004-01-02 | CACC | 0.027% | 2.5% | 2142 |
| TRUP@2014-07-18 | TRUP | 0.026% | 2.5% | 946 |
| HOME@2016-08-04 |  | -0.026% | -2.5% | 377 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2144% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1711% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00152 | 98.0% | -0.1486% | -1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00130 | 112.4% | -0.1464% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1403% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00153 | -89.9% | 0.1372% | 1.3% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00112 | 114.4% | 0.1280% | 1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00116 | 106.0% | 0.1234% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00111 | 109.7% | -0.1215% | -1.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00129 | 92.4% | 0.1191% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.26 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **46,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
