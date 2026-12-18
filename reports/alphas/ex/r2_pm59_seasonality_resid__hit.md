# r2_pm59_seasonality_resid__hit

Hit rate: share of years 1-4 with a positive enow window return, minus 0.5 (variant b).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 36% |
| event IC (scored names only), mean / t-stat | 0.0044 / 4.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.57 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.39 |
| residual Sharpe after momentum and reversal | 0.43 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.44 |
| rank IC x 100 | 0.32 | 0.43 |
| IC t-stat | 4.26 | 4.54 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.20 |
| Sharpe, gross, best-net half-life | 0.22 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.43** | 0.11 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.54 | 0.43 | 0.11 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.11 | 0.09 | -0.03 | -0.02 | 0.45 | -0.05 | 0.66 | -0.01 | -0.38 | -0.42 | -0.24 | -0.34 | 0.32 | 0.59 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.57 | 0.54 | -5.58% | 6.16% | 48.9% |
| 2 | -1.36 | 0.35 | -2.29% | 2.63% | 20.9% |
| 5 | -0.84 | 0.25 | -1.50% | 1.69% | 13.4% |
| 10 | -0.62 | 0.16 | -1.19% | 1.24% | 9.9% |
| 20 | -0.44 | 0.12 | -0.93% | 0.93% | 7.4% |
| 40 | -0.25 | 0.17 | -0.58% | 0.72% | 5.7% |
| 60 | -0.14 | 0.22 | -0.34% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.27 | 0.23 | 0.16 | 0.12 | 0.14 | 0.14 | 0.13 | 0.09 | 0.11 | 0.07 | 0.10 | 0.09 | 0.08 | 0.06 | 0.04 | 0.02 | -0.01 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.32 | -3.52 | 2.32 | -3.52 | 0.22 | -0.31 |
| 2013 | 0.46 | 2.09 | -3.77 | 2.09 | -3.77 | -0.54 | -1.16 |
| 2014 | 0.23 | 1.13 | -4.16 | 1.13 | -4.16 | 0.61 | 0.04 |
| 2015 | 0.83 | 3.04 | -1.47 | 3.04 | -1.47 | 2.27 | 1.86 |
| 2016 | 0.40 | 0.11 | -3.15 | 0.11 | -3.15 | -1.53 | -1.81 |
| 2017 | 1.13 | 3.51 | -1.46 | 3.51 | -1.46 | 0.33 | -0.16 |
| 2018 | 0.06 | 0.49 | -4.26 | 0.49 | -4.26 | -1.04 | -1.47 |
| 2019 | -0.23 | -1.44 | -5.81 | -1.44 | -5.81 | 0.30 | -0.05 |
| 2020 | 0.08 | -0.73 | -3.90 | -0.73 | -3.90 | 1.79 | 1.50 |
| 2021 | -0.32 | -1.70 | -4.74 | -1.70 | -4.74 | -0.19 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -79% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.89% against 0.84%).
- Against the market: long side 0.41% a year (Sharpe 0.49), short side 0.42% (Sharpe 0.48; positive = its names lagged the market); long share 49%. Raw: long 8.28%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.48% | 0.54 | 0.33 |
| mid | 28% | 0.23% | 0.26 | 0.33 |
| high | 14% | 0.12% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -8.2% | 2285 |
| W@2014-10-02 | W | 0.037% | 4.5% | 1325 |
| DXCM@2005-04-14 | DXCM | 0.034% | 4.0% | 2517 |
| STRP@2013-08-01 |  | 0.033% | 4.0% | 565 |
| AMC@2013-12-18 | AMC | -0.032% | -3.8% | 1313 |
| AIMT@2015-08-06 |  | 0.029% | 3.5% | 820 |
| SDRL@2010-04-15 | SDRL | 0.027% | 3.3% | 1084 |
| PCG@2004-01-02 | PCG | -0.026% | -3.1% | 2517 |
| RGEN@2004-01-02 | RGEN | 0.025% | 3.0% | 1911 |
| PVH@2004-01-02 | PVH | -0.025% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00123 | 171.6% | 0.2114% | 2.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00139 | 114.4% | 0.1589% | 1.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00141 | 106.0% | 0.1493% | 1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1470% | -1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00138 | 101.1% | -0.1393% | -1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00155 | -89.9% | 0.1390% | 1.7% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00143 | 92.4% | 0.1326% | 1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00137 | 95.1% | 0.1300% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1292% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1286% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.29 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **44,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
