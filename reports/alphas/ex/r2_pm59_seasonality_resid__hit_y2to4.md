# r2_pm59_seasonality_resid__hit_y2to4

Hit rate over years 2-4 (enow).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0029 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.50 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.65 |
| residual Sharpe after momentum and reversal | 0.72 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.68 |
| rank IC x 100 | 0.29 | 0.40 |
| IC t-stat | 4.13 | 4.79 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.06 |
| Sharpe, gross, best-net half-life | 0.22 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.72** | 0.04 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.76 | 0.72 | 0.04 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.06 | 0.09 | -0.04 | -0.04 | 0.31 | 0.02 | 0.51 | 0.03 | -0.31 | -0.37 | -0.20 | -0.26 | 0.26 | 0.38 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.50 | 0.76 | -4.78% | 5.57% | 44.2% |
| 2 | -1.29 | 0.55 | -1.96% | 2.54% | 20.1% |
| 5 | -0.75 | 0.44 | -1.21% | 1.67% | 13.2% |
| 10 | -0.55 | 0.32 | -0.94% | 1.24% | 9.8% |
| 20 | -0.40 | 0.25 | -0.73% | 0.94% | 7.4% |
| 40 | -0.27 | 0.22 | -0.54% | 0.72% | 5.7% |
| 60 | -0.20 | 0.22 | -0.42% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.23 | 0.17 | 0.14 | 0.08 | 0.12 | 0.13 | 0.11 | 0.09 | 0.10 | 0.08 | 0.08 | 0.07 | 0.09 | 0.06 | 0.05 | 0.01 | -0.03 | -0.07 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.56 | -4.39 | 1.56 | -4.39 | 0.16 | -0.41 |
| 2013 | 0.44 | 2.47 | -3.86 | 2.47 | -3.86 | -1.71 | -2.42 |
| 2014 | -0.01 | -0.11 | -5.05 | -0.11 | -5.05 | 0.64 | 0.04 |
| 2015 | 0.45 | 2.90 | -1.68 | 2.90 | -1.68 | 2.13 | 1.58 |
| 2016 | 0.76 | 1.55 | -2.45 | 1.55 | -2.45 | -1.39 | -1.77 |
| 2017 | 0.97 | 3.79 | -1.10 | 3.79 | -1.10 | 0.92 | 0.43 |
| 2018 | 0.09 | 0.50 | -3.95 | 0.50 | -3.95 | -0.92 | -1.46 |
| 2019 | 0.13 | -0.35 | -4.82 | -0.35 | -4.82 | 0.52 | 0.10 |
| 2020 | 0.12 | -0.29 | -3.47 | -0.29 | -3.47 | 1.38 | 1.07 |
| 2021 | -0.34 | -1.75 | -4.97 | -1.75 | -4.97 | -0.05 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -53% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.05% against 1.04%).
- Against the market: long side 0.50% a year (Sharpe 0.65), short side 0.53% (Sharpe 0.59; positive = its names lagged the market); long share 49%. Raw: long 8.37%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.57% | 0.73 | 0.33 |
| mid | 20% | 0.21% | 0.26 | 0.33 |
| high | 25% | 0.27% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -5.6% | 2285 |
| W@2014-10-02 | W | 0.036% | 3.4% | 1073 |
| PCG@2004-01-02 | PCG | -0.034% | -3.2% | 2517 |
| PVH@2004-01-02 | PVH | -0.031% | -2.9% | 2517 |
| STRP@2013-08-01 |  | 0.028% | 2.7% | 401 |
| DXCM@2005-04-14 | DXCM | 0.027% | 2.6% | 2517 |
| HOME@2016-08-04 |  | -0.027% | -2.6% | 377 |
| BW@2004-01-02 | MTRN | -0.027% | -2.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.027% | -2.5% | 1061 |
| MIDD@2004-01-02 | MIDD | 0.026% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00117 | 170.8% | 0.2005% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00098 | 171.6% | 0.1676% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1514% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00152 | 98.0% | -0.1489% | -1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00123 | 112.4% | -0.1385% | -1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00144 | -89.9% | 0.1297% | 1.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00109 | 114.4% | 0.1249% | 1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00116 | 106.0% | 0.1230% | 1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00108 | 109.7% | -0.1187% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00121 | 92.4% | 0.1116% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.23 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **45,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
