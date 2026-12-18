# r2_pm59_seasonality_resid__e_hit_y2to3

Hit rate of the catalogue residual e over years 2-3 (both).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.58 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 12% / -11% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.21 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.51 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.49 |
| residual Sharpe after momentum and reversal | 0.58 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.57 |
| rank IC x 100 | 0.25 | 0.35 |
| IC t-stat | 3.49 | 4.09 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.51 |
| Sharpe, gross, best-net half-life | 0.17 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.58** | 0.05 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.61 | 0.59 | 0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | 0.07 | 0.08 | -0.01 | -0.02 | 0.33 | 0.02 | 0.55 | 0.02 | -0.33 | -0.38 | -0.25 | -0.28 | 0.25 | 0.42 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.39 | 0.61 | -4.75% | 5.36% | 42.5% |
| 2 | -1.21 | 0.63 | -1.78% | 2.45% | 19.5% |
| 5 | -0.69 | 0.53 | -1.07% | 1.64% | 13.0% |
| 10 | -0.56 | 0.34 | -0.92% | 1.23% | 9.7% |
| 20 | -0.47 | 0.20 | -0.82% | 0.92% | 7.3% |
| 40 | -0.36 | 0.15 | -0.67% | 0.71% | 5.6% |
| 60 | -0.27 | 0.17 | -0.53% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | 0.17 | 0.11 | 0.07 | 0.11 | 0.08 | 0.11 | 0.10 | 0.10 | 0.12 | 0.13 | 0.11 | 0.12 | 0.09 | 0.04 | 0.04 | -0.02 | -0.04 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.70 | 0.19 | 2.24 | -3.11 | 1.05 | 0.52 |
| 2013 | 0.22 | 0.94 | -1.68 | 1.32 | -4.08 | -2.06 | -2.73 |
| 2014 | 0.02 | 0.32 | -1.82 | 0.23 | -4.44 | 0.83 | 0.26 |
| 2015 | 0.64 | 4.06 | 2.02 | 3.58 | -0.68 | 2.30 | 1.80 |
| 2016 | 0.67 | 1.27 | -0.46 | 1.74 | -2.09 | -1.35 | -1.77 |
| 2017 | 0.85 | 2.78 | 0.67 | 3.42 | -1.24 | 0.15 | -0.34 |
| 2018 | -0.02 | -0.34 | -2.31 | -0.08 | -4.21 | -0.32 | -0.84 |
| 2019 | -0.08 | -1.13 | -3.17 | -1.13 | -5.52 | 0.24 | -0.22 |
| 2020 | 0.08 | 0.02 | -1.36 | -0.87 | -3.70 | 1.24 | 0.92 |
| 2021 | -0.34 | -1.91 | -3.29 | -1.85 | -5.08 | -0.74 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.99% against 0.92%).
- Against the market: long side 0.51% a year (Sharpe 0.62), short side 0.40% (Sharpe 0.42; positive = its names lagged the market); long share 56%. Raw: long 8.38%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.30% | 0.36 | 0.33 |
| mid | 57% | 0.53% | 0.63 | 0.33 |
| high | 10% | 0.09% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -7.5% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.038% | -4.1% | 1319 |
| AMC@2013-12-18 | AMC | -0.034% | -3.7% | 1061 |
| W@2014-10-02 | W | 0.033% | 3.5% | 1073 |
| SDRL@2010-04-15 | SDRL | 0.030% | 3.3% | 832 |
| EXAS@2004-01-02 | EXAS | 0.030% | 3.2% | 2517 |
| OMI@2004-01-02 | OMI | -0.029% | -3.2% | 2367 |
| NRG@2004-03-25 | NRG | -0.029% | -3.1% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.026% | -2.9% | 2517 |
| MPET@2004-01-02 | TELL | 0.026% | 2.9% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2433% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00104 | 170.8% | 0.1768% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00144 | 112.4% | -0.1620% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1581% | -1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1471% | -1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00102 | 140.1% | 0.1436% | 1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00116 | 121.7% | 0.1413% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00133 | 92.7% | -0.1231% | -1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00132 | -89.9% | 0.1190% | 1.3% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00120 | 96.0% | 0.1154% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.92% against 0.86%).
- Against the market: long side 0.43% a year (Sharpe 0.53), short side 0.41% (Sharpe 0.44; positive = its names lagged the market); long share 51%. Raw: long 8.30%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.36% | 0.43 | 0.33 |
| mid | 31% | 0.27% | 0.32 | 0.33 |
| high | 28% | 0.24% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.065% | -7.6% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.044% | -5.1% | 1319 |
| EXAS@2004-01-02 | EXAS | 0.032% | 3.7% | 2517 |
| W@2014-10-02 | W | 0.031% | 3.6% | 1073 |
| VRX@2004-01-02 | BHC | 0.030% | 3.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.030% | -3.4% | 1061 |
| DECK@2004-01-02 | DECK | 0.028% | 3.2% | 2517 |
| PVH@2004-01-02 | PVH | -0.027% | -3.2% | 2517 |
| HOME@2016-08-04 |  | -0.027% | -3.1% | 377 |
| DDS@2004-01-02 | DDS | 0.027% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2207% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00101 | 170.8% | 0.1731% | 2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00126 | 112.4% | -0.1415% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 130.4% | -0.1347% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00107 | 121.7% | 0.1300% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00131 | 98.0% | -0.1280% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1272% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00086 | 140.1% | 0.1206% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00113 | 103.9% | -0.1174% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1159% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.23 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **46,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
