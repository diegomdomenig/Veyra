# r2_pm59_seasonality_resid__rkavg_y2to4

Rank average over years 2-4.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 5.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 5.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.04 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.56 |
| residual Sharpe after momentum and reversal | 0.58 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.60 |
| rank IC x 100 | 0.39 | 0.50 |
| IC t-stat | 5.04 | 5.29 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.76 |
| Sharpe, gross, best-net half-life | 0.15 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.58** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.65 | 0.58 | 0.06 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.10 | 0.10 | -0.05 | -0.01 | 0.36 | 0.00 | 0.55 | 0.02 | -0.34 | -0.38 | -0.24 | -0.28 | 0.29 | 0.44 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.04 | 0.65 | -3.25% | 4.05% | 32.1% |
| 2 | -0.75 | 0.51 | -1.25% | 1.84% | 14.6% |
| 5 | -0.48 | 0.42 | -0.83% | 1.31% | 10.4% |
| 10 | -0.40 | 0.30 | -0.73% | 1.03% | 8.2% |
| 20 | -0.34 | 0.21 | -0.65% | 0.80% | 6.4% |
| 40 | -0.26 | 0.16 | -0.54% | 0.63% | 5.0% |
| 60 | -0.21 | 0.15 | -0.46% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.32 | 0.30 | 0.21 | 0.17 | 0.21 | 0.19 | 0.18 | 0.16 | 0.14 | 0.12 | 0.13 | 0.10 | 0.09 | 0.06 | 0.02 | 0.03 | -0.04 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.94 | -2.10 | 1.94 | -2.10 | 0.46 | -0.13 |
| 2013 | 0.44 | 1.42 | -2.86 | 1.42 | -2.86 | -1.82 | -2.48 |
| 2014 | 0.08 | 0.19 | -3.03 | 0.19 | -3.03 | 0.78 | 0.23 |
| 2015 | 0.86 | 3.15 | 0.08 | 3.15 | 0.08 | 1.88 | 1.40 |
| 2016 | 0.72 | 1.21 | -1.47 | 1.21 | -1.47 | -1.70 | -2.04 |
| 2017 | 1.07 | 3.14 | 0.17 | 3.14 | 0.17 | 0.57 | 0.14 |
| 2018 | 0.18 | 0.44 | -2.38 | 0.44 | -2.38 | -0.53 | -0.99 |
| 2019 | 0.12 | -0.37 | -3.27 | -0.37 | -3.27 | 0.20 | -0.16 |
| 2020 | 0.31 | 0.07 | -1.81 | 0.07 | -1.81 | 1.46 | 1.20 |
| 2021 | -0.25 | -1.92 | -3.87 | -1.92 | -3.87 | -0.21 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -60% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.10% against 1.05%).
- Against the market: long side 0.66% a year (Sharpe 0.71), short side 0.37% (Sharpe 0.39; positive = its names lagged the market); long share 64%. Raw: long 8.54%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.45% | 0.52 | 0.34 |
| mid | 27% | 0.28% | 0.32 | 0.33 |
| high | 30% | 0.31% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -4.4% | 2285 |
| W@2014-10-02 | W | 0.038% | 3.6% | 1073 |
| ITMN@2004-01-02 |  | 0.033% | 3.1% | 691 |
| DXCM@2005-04-14 | DXCM | 0.031% | 3.0% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.029% | -2.8% | 1249 |
| TRUP@2014-07-18 | TRUP | 0.029% | 2.8% | 946 |
| BW@2004-01-02 | MTRN | -0.029% | -2.8% | 2517 |
| CACC@2004-01-02 | CACC | 0.028% | 2.7% | 2142 |
| STRP@2013-08-01 |  | 0.028% | 2.7% | 401 |
| PVH@2004-01-02 | PVH | -0.028% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00165 | 170.8% | 0.2815% | 2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1793% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1783% | 1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00184 | -89.9% | 0.1649% | 1.6% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00166 | 92.4% | 0.1532% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1425% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00120 | 114.4% | 0.1367% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00134 | 98.0% | -0.1310% | -1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00115 | 109.7% | -0.1259% | -1.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00108 | 106.0% | 0.1144% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.34 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **45,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
