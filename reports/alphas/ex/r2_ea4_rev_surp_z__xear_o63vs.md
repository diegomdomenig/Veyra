# r2_ea4_rev_surp_z__xear_o63vs

EA4 __own63_vs less its cross-sectional fit on the 15:30 announcement reaction (close of a-1 to 15:30 of a, industry-adjusted, over the 63-session volatility; held 63): the part of the revenue surprise the first reaction did not price.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.63 |
| residual Sharpe after momentum and reversal | 0.77 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.69 |
| rank IC x 100 | 0.51 | 0.55 |
| IC t-stat | 6.00 | 5.91 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.00 |
| Sharpe, gross, best-net half-life | 0.77 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.77** | 0.19 | 0.01 | 0.44 |
| unsmoothed (h0) | 0.84 | 0.77 | 0.19 | 0.01 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.18 | 0.07 | -0.07 | 0.10 | 0.63 | -0.02 | 0.42 | 0.09 | -0.38 | -0.34 | -0.28 | -0.25 | 0.42 | 0.55 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.84 | 0.16% | 0.73% | 5.8% |
| 2 | 0.18 | 0.73 | 0.24% | 0.52% | 4.1% |
| 5 | 0.20 | 0.68 | 0.28% | 0.45% | 3.6% |
| 10 | 0.22 | 0.66 | 0.32% | 0.41% | 3.3% |
| 20 | 0.27 | 0.67 | 0.41% | 0.38% | 3.0% |
| 40 | 0.38 | 0.73 | 0.59% | 0.34% | 2.7% |
| 60 | 0.44 | 0.77 | 0.72% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.50 | 0.50 | 0.49 | 0.49 | 0.48 | 0.49 | 0.49 | 0.49 | 0.47 | 0.47 | 0.47 | 0.47 | 0.46 | 0.45 | 0.45 | 0.46 | 0.47 | 0.46 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.32 | 0.98 | 0.06 | 0.98 | 0.06 | 0.02 | -0.46 |
| 2014 | 0.18 | 0.48 | -0.83 | 0.48 | -0.83 | 2.25 | 1.60 |
| 2015 | 0.76 | 1.74 | 0.98 | 1.74 | 0.98 | 1.70 | 1.33 |
| 2016 | 0.08 | -1.99 | -2.83 | -1.99 | -2.83 | -1.84 | -2.20 |
| 2017 | 0.66 | 1.71 | 0.71 | 1.71 | 0.71 | 2.71 | 2.23 |
| 2018 | 0.62 | 1.92 | 1.04 | 1.92 | 1.04 | 1.70 | 1.26 |
| 2019 | 0.37 | 0.24 | -0.48 | 0.24 | -0.48 | -0.60 | -0.96 |
| 2020 | 0.71 | 1.24 | 0.74 | 1.24 | 0.74 | 0.96 | 0.74 |
| 2021 | 0.83 | 1.65 | 0.94 | 1.65 | 0.94 | 1.81 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -36% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.18% against 1.10%).
- Against the market: long side 1.29% a year (Sharpe 0.90), short side -0.20% (Sharpe -0.14; positive = its names lagged the market); long share 118%. Raw: long 7.53%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.30% | 0.53 | 0.24 |
| mid | 39% | 0.43% | 0.64 | 0.28 |
| high | 34% | 0.38% | 0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.076% | 6.9% | 1085 |
| SONC@2004-01-02 |  | -0.061% | -5.6% | 1215 |
| FDS@2004-01-02 | FDS | 0.040% | 3.7% | 2053 |
| SNX@2004-01-02 | SNX | 0.040% | 3.6% | 1989 |
| WAG@2004-01-02 | WBA | -0.038% | -3.5% | 2020 |
| PKE@2004-01-02 | PKE | -0.036% | -3.2% | 63 |
| ESL@2004-01-02 |  | -0.035% | -3.2% | 1233 |
| CAG@2004-01-02 | CAG | -0.029% | -2.6% | 2028 |
| SCS@2004-01-02 | SCS | -0.029% | -2.6% | 2104 |
| MLHR@2004-01-02 | MLKN | 0.029% | 2.6% | 2081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-24 | ADBE@2004-01-02 | ADBE | -0.16389 | -2.6% | 0.4283% | 3.9% |  |
| 2013-06-25 | ZQK@2004-01-02 | ZQK | -0.07441 | 5.7% | -0.4241% | -3.8% |  |
| 2013-06-20 | ADBE@2004-01-02 | ADBE | -0.17588 | -1.9% | 0.3400% | 3.1% |  |
| 2013-06-20 | ZQK@2004-01-02 | ZQK | -0.07120 | -4.6% | 0.3291% | 3.0% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.05545 | 5.7% | 0.3157% | 2.9% |  |
| 2013-06-25 | ADBE@2004-01-02 | ADBE | -0.16757 | 1.8% | -0.2959% | -2.7% |  |
| 2013-06-24 | ZQK@2004-01-02 | ZQK | -0.07436 | -3.7% | 0.2722% | 2.5% |  |
| 2013-06-18 | MW@2004-01-02 | MW | 0.14477 | 1.8% | 0.2636% | 2.4% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.10093 | 2.5% | -0.2539% | -2.3% |  |
| 2013-06-18 | ESL@2004-01-02 | ESL | -0.13885 | 1.7% | -0.2424% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.53 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **31,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
