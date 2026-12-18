# r2_pm59_seasonality_resid__hit_cal

Hit rate over years 1-4, windows aligned by calendar date.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 4.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0046 / 4.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.96 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.37 |
| residual Sharpe after momentum and reversal | 0.47 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.45 |
| rank IC x 100 | 0.37 | 0.50 |
| IC t-stat | 4.85 | 5.43 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.18 |
| Sharpe, gross, best-net half-life | 0.26 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.47** | 0.10 | -0.00 | 0.09 |
| unsmoothed (h0) | 0.55 | 0.47 | 0.10 | -0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.11 | 0.08 | -0.03 | -0.02 | 0.44 | -0.04 | 0.66 | -0.01 | -0.39 | -0.42 | -0.24 | -0.34 | 0.32 | 0.59 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.55 | -4.66% | 5.28% | 41.9% |
| 2 | -1.17 | 0.49 | -1.96% | 2.53% | 20.0% |
| 5 | -0.73 | 0.35 | -1.29% | 1.66% | 13.2% |
| 10 | -0.55 | 0.23 | -1.04% | 1.23% | 9.8% |
| 20 | -0.39 | 0.18 | -0.80% | 0.93% | 7.4% |
| 40 | -0.22 | 0.21 | -0.49% | 0.71% | 5.6% |
| 60 | -0.10 | 0.26 | -0.25% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.32 | 0.28 | 0.18 | 0.16 | 0.18 | 0.13 | 0.11 | 0.09 | 0.08 | 0.11 | 0.10 | 0.06 | 0.06 | 0.06 | 0.03 | 0.03 | 0.00 | -0.04 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 2.34 | -2.52 | 2.34 | -2.52 | 0.09 | -0.44 |
| 2013 | 0.59 | 2.11 | -2.75 | 2.11 | -2.75 | -0.25 | -0.87 |
| 2014 | 0.21 | 1.40 | -3.14 | 1.40 | -3.14 | 0.78 | 0.20 |
| 2015 | 0.81 | 3.10 | -0.79 | 3.10 | -0.79 | 2.32 | 1.91 |
| 2016 | 0.41 | -0.27 | -3.03 | -0.27 | -3.03 | -1.54 | -1.82 |
| 2017 | 1.10 | 3.07 | -1.17 | 3.07 | -1.17 | 0.31 | -0.18 |
| 2018 | 0.27 | 0.90 | -3.43 | 0.90 | -3.43 | -1.01 | -1.44 |
| 2019 | -0.03 | -1.28 | -5.14 | -1.28 | -5.14 | 0.21 | -0.15 |
| 2020 | 0.08 | -0.72 | -3.34 | -0.72 | -3.34 | 1.93 | 1.64 |
| 2021 | -0.39 | -1.66 | -4.16 | -1.66 | -4.16 | -0.11 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -95% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.96% against 0.86%).
- Against the market: long side 0.46% a year (Sharpe 0.54), short side 0.41% (Sharpe 0.45; positive = its names lagged the market); long share 53%. Raw: long 8.32%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.39% | 0.44 | 0.33 |
| mid | 41% | 0.35% | 0.39 | 0.33 |
| high | 14% | 0.12% | 0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.072% | -8.3% | 2285 |
| PTCT@2013-06-20 | PTCT | 0.038% | 4.4% | 1650 |
| SDRL@2010-04-15 | SDRL | 0.034% | 4.0% | 1084 |
| AIMT@2015-08-06 |  | 0.031% | 3.6% | 821 |
| STRP@2013-08-01 |  | 0.031% | 3.6% | 565 |
| ECYT@2011-02-04 |  | 0.030% | 3.5% | 819 |
| DXCM@2005-04-14 | DXCM | 0.030% | 3.4% | 2517 |
| W@2014-10-02 | W | 0.029% | 3.3% | 1326 |
| HOME@2016-08-04 |  | -0.028% | -3.2% | 630 |
| WATT@2014-03-28 | WATT | -0.027% | -3.1% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00125 | 171.6% | 0.2141% | 2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1809% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00172 | 98.0% | -0.1683% | -1.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00140 | 106.0% | 0.1484% | 1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00129 | 112.4% | -0.1448% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1407% | -1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00153 | -89.9% | 0.1378% | 1.6% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00134 | 101.1% | -0.1351% | -1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00144 | 92.4% | 0.1333% | 1.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00143 | 86.9% | 0.1241% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.38 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **45,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
