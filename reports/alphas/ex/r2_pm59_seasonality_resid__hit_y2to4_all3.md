# r2_pm59_seasonality_resid__hit_y2to4_all3

Hit rate over years 2-4, all three years required.

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.59 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.64 |
| residual Sharpe after momentum and reversal | 0.73 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.67 |
| rank IC x 100 | 0.28 | 0.40 |
| IC t-stat | 4.04 | 4.66 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.04 |
| Sharpe, gross, best-net half-life | 0.14 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.73** | 0.04 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.77 | 0.73 | 0.04 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.08 | 0.09 | -0.04 | -0.03 | 0.34 | -0.00 | 0.52 | 0.01 | -0.32 | -0.37 | -0.21 | -0.27 | 0.29 | 0.40 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.59 | 0.77 | -4.81% | 5.60% | 44.4% |
| 2 | -1.35 | 0.53 | -2.00% | 2.54% | 20.2% |
| 5 | -0.81 | 0.41 | -1.27% | 1.67% | 13.2% |
| 10 | -0.61 | 0.28 | -1.02% | 1.24% | 9.8% |
| 20 | -0.47 | 0.20 | -0.84% | 0.94% | 7.4% |
| 40 | -0.34 | 0.16 | -0.66% | 0.72% | 5.7% |
| 60 | -0.29 | 0.14 | -0.58% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.23 | 0.16 | 0.13 | 0.07 | 0.11 | 0.13 | 0.09 | 0.07 | 0.09 | 0.07 | 0.07 | 0.07 | 0.08 | 0.06 | 0.04 | 0.01 | -0.04 | -0.08 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.39 | -4.47 | 1.39 | -4.47 | 0.24 | -0.55 |
| 2013 | 0.44 | 2.37 | -3.83 | 2.37 | -3.83 | -1.52 | -2.23 |
| 2014 | -0.07 | -0.38 | -5.46 | -0.38 | -5.46 | 0.27 | -0.34 |
| 2015 | 0.49 | 3.09 | -1.56 | 3.09 | -1.56 | 2.20 | 1.64 |
| 2016 | 0.81 | 1.85 | -2.44 | 1.85 | -2.44 | -1.14 | -1.54 |
| 2017 | 1.00 | 3.81 | -1.25 | 3.81 | -1.25 | 0.66 | 0.15 |
| 2018 | 0.08 | 0.59 | -3.84 | 0.59 | -3.84 | -1.63 | -2.16 |
| 2019 | 0.16 | -0.39 | -5.02 | -0.39 | -5.02 | 0.45 | 0.03 |
| 2020 | 0.06 | -0.24 | -3.50 | -0.24 | -3.50 | 1.48 | 1.17 |
| 2021 | -0.36 | -1.87 | -5.17 | -1.87 | -5.17 | -0.25 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -49% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.05% against 1.03%).
- Against the market: long side 0.57% a year (Sharpe 0.69), short side 0.45% (Sharpe 0.46; positive = its names lagged the market); long share 56%. Raw: long 8.44%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.57% | 0.74 | 0.33 |
| mid | 17% | 0.18% | 0.23 | 0.33 |
| high | 27% | 0.28% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -5.8% | 2285 |
| W@2014-10-02 | W | 0.035% | 3.4% | 821 |
| PCG@2004-01-02 | PCG | -0.035% | -3.4% | 2517 |
| PVH@2004-01-02 | PVH | -0.030% | -2.9% | 2517 |
| BW@2004-01-02 | MTRN | -0.028% | -2.8% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.028% | 2.7% | 2517 |
| CACC@2004-01-02 | CACC | 0.027% | 2.7% | 2142 |
| MIDD@2004-01-02 | MIDD | 0.027% | 2.7% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.027% | 2.6% | 874 |
| HIBB@2004-01-02 | HIBB | 0.026% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00124 | 170.8% | 0.2117% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1783% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00158 | 98.0% | -0.1552% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00108 | 140.1% | 0.1519% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1410% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00114 | 114.4% | 0.1302% | 1.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00128 | 86.9% | 0.1115% | 1.1% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00139 | 72.9% | -0.1012% | -1.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00116 | 85.2% | -0.0992% | -1.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00094 | 103.9% | -0.0972% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.23 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **46,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
