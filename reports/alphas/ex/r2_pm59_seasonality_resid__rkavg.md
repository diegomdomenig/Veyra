# r2_pm59_seasonality_resid__rkavg

Mean over years 1-4 of the cross-sectional rank of W_k / sig (bounded magnitude).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.03 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.32 |
| residual Sharpe after momentum and reversal | 0.32 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.37 |
| rank IC x 100 | 0.39 | 0.51 |
| IC t-stat | 4.49 | 4.59 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.97 |
| Sharpe, gross, best-net half-life | 0.16 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.32** | 0.13 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.44 | 0.32 | 0.13 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.14 | 0.09 | -0.05 | -0.00 | 0.49 | -0.06 | 0.68 | -0.01 | -0.40 | -0.43 | -0.27 | -0.35 | 0.34 | 0.63 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.44 | -3.58% | 4.11% | 32.6% |
| 2 | -0.86 | 0.29 | -1.57% | 1.86% | 14.7% |
| 5 | -0.62 | 0.20 | -1.19% | 1.32% | 10.5% |
| 10 | -0.52 | 0.10 | -1.07% | 1.03% | 8.2% |
| 20 | -0.42 | 0.06 | -0.93% | 0.80% | 6.4% |
| 40 | -0.25 | 0.11 | -0.62% | 0.63% | 5.0% |
| 60 | -0.15 | 0.16 | -0.38% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.31 | 0.29 | 0.22 | 0.17 | 0.20 | 0.17 | 0.17 | 0.14 | 0.12 | 0.11 | 0.11 | 0.10 | 0.07 | 0.04 | -0.01 | 0.00 | -0.05 | -0.07 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 2.78 | -0.81 | 2.78 | -0.81 | 0.35 | -0.15 |
| 2013 | 0.47 | 1.50 | -2.31 | 1.50 | -2.31 | -0.59 | -1.16 |
| 2014 | 0.41 | 1.30 | -1.93 | 1.30 | -1.93 | 0.68 | 0.15 |
| 2015 | 1.13 | 3.29 | 0.52 | 3.29 | 0.52 | 2.13 | 1.77 |
| 2016 | 0.42 | -0.24 | -2.25 | -0.24 | -2.25 | -1.84 | -2.09 |
| 2017 | 1.33 | 3.28 | 0.29 | 3.28 | 0.29 | 0.09 | -0.35 |
| 2018 | 0.11 | 0.34 | -2.53 | 0.34 | -2.53 | -0.95 | -1.32 |
| 2019 | -0.40 | -1.77 | -4.43 | -1.77 | -4.43 | -0.04 | -0.34 |
| 2020 | 0.06 | -0.63 | -2.46 | -0.63 | -2.46 | 2.09 | 1.85 |
| 2021 | -0.32 | -1.70 | -3.49 | -1.70 | -3.49 | -0.32 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -86% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.85% against 0.77%).
- Against the market: long side 0.46% a year (Sharpe 0.45), short side 0.30% (Sharpe 0.33; positive = its names lagged the market); long share 60%. Raw: long 8.33%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.34% | 0.35 | 0.34 |
| mid | 32% | 0.25% | 0.26 | 0.33 |
| high | 25% | 0.19% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -6.4% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.038% | 4.9% | 2517 |
| W@2014-10-02 | W | 0.036% | 4.7% | 1325 |
| AIMT@2015-08-06 |  | 0.034% | 4.4% | 820 |
| STRP@2013-08-01 |  | 0.034% | 4.4% | 565 |
| TGTX@2013-05-30 | TGTX | -0.034% | -4.3% | 1501 |
| SHOP@2015-05-21 | SHOP | 0.029% | 3.7% | 1166 |
| WATT@2014-03-28 | WATT | -0.027% | -3.5% | 669 |
| SDRL@2010-04-15 | SDRL | 0.026% | 3.4% | 1084 |
| ECYT@2011-02-04 |  | 0.026% | 3.3% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00122 | 171.6% | 0.2101% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1896% | 2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1787% | -2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00154 | 112.4% | -0.1728% | -2.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00181 | -89.9% | 0.1629% | 2.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00175 | 92.4% | 0.1620% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00094 | 151.2% | 0.1428% | 1.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00129 | 106.0% | 0.1370% | 1.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00166 | -78.8% | -0.1307% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00108 | 114.4% | 0.1235% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.37 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **45,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
