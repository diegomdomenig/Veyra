# r2_pm59_seasonality_resid__hit_small

Hit rate over years 1-4, less liquid half only.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 13% / 24% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.13 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.50 |
| residual Sharpe after momentum and reversal | 0.38 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.52 |
| rank IC x 100 | 0.12 | 0.20 |
| IC t-stat | 2.23 | 3.15 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.48 |
| Sharpe, gross, best-net half-life | 0.12 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.38** | 0.06 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.46 | 0.38 | 0.06 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | 0.06 | 0.03 | 0.03 | -0.02 | 0.29 | -0.01 | 0.53 | -0.04 | -0.25 | -0.32 | -0.13 | -0.24 | 0.19 | 0.35 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 0.46 | -5.80% | 6.41% | 50.9% |
| 2 | -1.25 | 0.29 | -2.38% | 2.69% | 21.4% |
| 5 | -0.80 | 0.23 | -1.54% | 1.73% | 13.7% |
| 10 | -0.63 | 0.15 | -1.24% | 1.27% | 10.1% |
| 20 | -0.51 | 0.08 | -1.04% | 0.96% | 7.6% |
| 40 | -0.39 | 0.07 | -0.83% | 0.73% | 5.8% |
| 60 | -0.28 | 0.12 | -0.61% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.07 | 0.07 | 0.08 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.03 | 0.03 | 0.09 | 0.04 | 0.06 | 0.05 | 0.02 | 0.04 | 0.06 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.69 | -3.03 | 1.69 | -3.03 | 0.92 | 0.30 |
| 2013 | 0.18 | 1.61 | -2.90 | 1.61 | -2.90 | -0.24 | -0.79 |
| 2014 | 0.16 | 1.52 | -2.79 | 1.52 | -2.79 | 0.84 | 0.33 |
| 2015 | 0.26 | 2.68 | -1.08 | 2.68 | -1.08 | 1.74 | 1.30 |
| 2016 | 0.15 | -0.03 | -2.95 | -0.03 | -2.95 | -1.71 | -2.03 |
| 2017 | 0.65 | 2.66 | -1.29 | 2.66 | -1.29 | 0.10 | -0.36 |
| 2018 | -0.08 | -0.26 | -4.26 | -0.26 | -4.26 | -1.65 | -2.09 |
| 2019 | -0.13 | -0.66 | -4.14 | -0.66 | -4.14 | 0.28 | -0.11 |
| 2020 | -0.07 | -1.34 | -4.20 | -1.34 | -4.20 | 1.33 | 0.98 |
| 2021 | -0.22 | -1.17 | -4.37 | -1.17 | -4.37 | 0.14 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -31% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.80% against 0.86%).
- Against the market: long side 0.50% a year (Sharpe 0.25), short side 0.35% (Sharpe 0.18; positive = its names lagged the market); long share 59%. Raw: long 8.37%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.78% | 0.51 | 0.67 |
| mid | 9% | 0.07% | 0.07 | 0.33 |
| high | 0% | 0.00% | 0.02 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.065% | 7.6% | 489 |
| AGS@2018-01-26 | AGS | 0.052% | 6.1% | 48 |
| AIMT@2015-08-06 | AIMT | 0.049% | 5.7% | 678 |
| IMGN@2004-01-02 | IMGN | -0.048% | -5.5% | 1478 |
| MFRM@2011-11-18 | MFRM | 0.047% | 5.5% | 695 |
| ALDR@2014-05-08 | ALDR | -0.046% | -5.4% | 818 |
| ECYT@2011-02-04 | ECYT | 0.046% | 5.4% | 734 |
| LEAP@2005-06-29 |  | -0.044% | -5.1% | 475 |
| MHLD@2008-05-06 | MHLD | 0.043% | 5.0% | 1679 |
| TGH@2007-10-10 | TGH | 0.043% | 5.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00240 | 171.6% | 0.4115% | 4.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00332 | 114.4% | 0.3796% | 4.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00304 | 106.0% | 0.3219% | 3.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00265 | 112.4% | -0.2981% | -3.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00288 | 101.1% | -0.2913% | -3.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00297 | -89.9% | 0.2669% | 3.1% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00271 | 95.1% | 0.2577% | 3.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00278 | 92.4% | 0.2568% | 3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00165 | 151.2% | 0.2492% | 2.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00281 | 86.9% | 0.2441% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.17 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **45,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
