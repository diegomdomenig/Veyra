# r2_pm59_seasonality_resid__hit_y2to4_small

Hit rate over years 2-4, less liquid half only.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.97 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 7.6% |
| cost-model cost a year | 3.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.69 |
| residual Sharpe after momentum and reversal | 0.66 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.71 |
| rank IC x 100 | 0.23 | 0.27 |
| IC t-stat | 4.07 | 4.53 |
| P&L t-stat, gross, unsmoothed | 2.12 | 2.19 |
| Sharpe, gross, best-net half-life | 0.34 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.22 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.66** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.69 | 0.66 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.02 | 0.01 | 0.03 | -0.03 | 0.10 | -0.02 | 0.29 | 0.00 | -0.13 | -0.17 | -0.07 | -0.09 | 0.10 | 0.11 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 0.69 | -4.97% | 5.87% | 46.6% |
| 2 | -1.03 | 0.59 | -1.82% | 2.60% | 20.7% |
| 5 | -0.52 | 0.57 | -0.94% | 1.70% | 13.5% |
| 10 | -0.36 | 0.47 | -0.66% | 1.27% | 10.0% |
| 20 | -0.31 | 0.34 | -0.57% | 0.95% | 7.6% |
| 40 | -0.35 | 0.17 | -0.66% | 0.73% | 5.8% |
| 60 | -0.35 | 0.10 | -0.68% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.17 | 0.16 | 0.14 | 0.10 | 0.08 | 0.14 | 0.13 | 0.12 | 0.12 | 0.12 | 0.11 | 0.06 | 0.11 | 0.05 | 0.04 | 0.03 | 0.02 | -0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.10 | -3.82 | 1.10 | -3.82 | 2.20 | 1.17 |
| 2013 | 0.52 | 2.37 | -2.41 | 2.37 | -2.41 | -0.36 | -1.19 |
| 2014 | -0.06 | 0.45 | -3.42 | 0.45 | -3.42 | 1.05 | 0.34 |
| 2015 | 0.52 | 2.36 | -1.40 | 2.36 | -1.40 | 2.35 | 1.58 |
| 2016 | 0.42 | 1.04 | -2.24 | 1.04 | -2.24 | -0.57 | -1.15 |
| 2017 | 0.62 | 3.26 | -0.61 | 3.26 | -0.61 | 1.03 | 0.38 |
| 2018 | 0.04 | -0.23 | -3.99 | -0.23 | -3.99 | -1.68 | -2.35 |
| 2019 | 0.13 | 0.34 | -3.12 | 0.34 | -3.12 | -0.51 | -1.11 |
| 2020 | 0.04 | -1.16 | -4.10 | -1.16 | -4.10 | 0.33 | -0.20 |
| 2021 | -0.06 | -1.16 | -4.47 | -1.16 | -4.47 | 0.61 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: -17% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.07% against 1.15%).
- Against the market: long side 0.73% a year (Sharpe 0.37), short side 0.41% (Sharpe 0.20; positive = its names lagged the market); long share 64%. Raw: long 8.60%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 1.26% | 0.90 | 0.67 |
| mid | -10% | -0.11% | -0.10 | 0.33 |
| high | 0% | 0.00% | 0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BW@2004-01-02 | MTRN | -0.050% | -4.3% | 2517 |
| SSP@2004-01-02 | SSP | 0.049% | 4.2% | 2054 |
| GTS@2007-12-07 | GTS | 0.049% | 4.2% | 2285 |
| GHL@2004-05-06 | GHL | 0.048% | 4.2% | 2244 |
| MGNX@2013-10-10 | MGNX | -0.048% | -4.2% | 1226 |
| HIBB@2004-01-02 | HIBB | 0.047% | 4.1% | 2425 |
| TRUP@2014-07-18 | TRUP | 0.047% | 4.1% | 795 |
| WMIH@2015-09-28 | COOP | -0.046% | -4.0% | 774 |
| IMGN@2004-01-02 | IMGN | -0.044% | -3.8% | 1478 |
| STRP@2013-08-01 |  | 0.043% | 3.7% | 326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00228 | 170.8% | 0.3888% | 3.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00277 | 114.4% | 0.3168% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00179 | 171.6% | 0.3079% | 2.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00272 | 106.0% | 0.2878% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00236 | 112.4% | -0.2651% | -2.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00287 | -89.9% | 0.2577% | 2.2% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00222 | 109.7% | -0.2434% | -2.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00268 | 86.9% | 0.2325% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00241 | 92.4% | 0.2228% | 1.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00260 | 85.2% | -0.2211% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.14 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **46,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
