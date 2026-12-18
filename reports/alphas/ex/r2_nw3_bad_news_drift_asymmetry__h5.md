# r2_nw3_bad_news_drift_asymmetry__h5

Main, H = 5 (variant d).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 16% / 18% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.84% / 0.49% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.52 |
| residual Sharpe after momentum and reversal | 0.63 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.54 |
| rank IC x 100 | 0.01 | 0.04 |
| IC t-stat | 0.29 | 0.78 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.72 |
| Sharpe, gross, best-net half-life | -0.15 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.63** | 0.06 | -0.23 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.63 | 0.06 | -0.23 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.20 | 0.00 | -0.01 | 0.12 | 0.30 | 0.01 | 0.11 | -0.06 | -0.16 | -0.12 | -0.17 | -0.13 | 0.18 | 0.14 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.56 | -5.11% | 9.09% | 72.1% |
| 2 | -0.60 | 0.30 | -3.25% | 4.62% | 36.7% |
| 5 | -0.69 | 0.03 | -2.81% | 2.70% | 21.4% |
| 10 | -0.73 | -0.14 | -2.37% | 1.66% | 13.2% |
| 20 | -0.70 | -0.23 | -1.89% | 1.03% | 8.1% |
| 40 | -0.58 | -0.19 | -1.43% | 0.70% | 5.6% |
| 60 | -0.50 | -0.15 | -1.19% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.06 | 0.06 | 0.05 | 0.02 | -0.10 | -0.05 | -0.04 | -0.05 | -0.02 | -0.06 | -0.04 | -0.02 | -0.03 | -0.02 | -0.04 | -0.06 | -0.05 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.45 | -1.88 | -0.45 | -1.88 | -0.19 | -0.58 |
| 2013 | 0.11 | 0.95 | -0.72 | 0.95 | -0.72 | 1.44 | 1.01 |
| 2014 | -0.15 | -0.84 | -2.65 | -0.84 | -2.65 | -2.26 | -2.64 |
| 2015 | 0.03 | 0.09 | -1.43 | 0.09 | -1.43 | -0.81 | -1.18 |
| 2016 | 0.12 | 1.14 | -0.13 | 1.14 | -0.13 | -0.46 | -0.90 |
| 2017 | 0.04 | 1.52 | 0.14 | 1.52 | 0.14 | 0.46 | 0.04 |
| 2018 | -0.09 | -0.74 | -1.89 | -0.74 | -1.89 | -0.20 | -0.57 |
| 2019 | -0.37 | -1.07 | -2.23 | -1.07 | -2.23 | -0.30 | -0.60 |
| 2020 | 0.46 | 3.05 | 2.17 | 3.05 | 2.17 | 0.52 | 0.20 |
| 2021 | -0.11 | 0.82 | -0.13 | 0.82 | -0.13 | 0.29 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 66% of the gross P&L (16% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.67% against 4.23%).
- Against the market: long side -1.89% a year (Sharpe -0.33), short side 6.12% (Sharpe 0.96; positive = its names lagged the market); long share -45%. Raw: long 5.96%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.89% | 0.63 | 0.22 |
| mid | 8% | 0.33% | 0.07 | 0.29 |
| high | 24% | 1.01% | 0.23 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCXI@2012-02-08 | CCXI | 0.378% | 9.0% | 23 |
| ITEK@2015-02-18 | RCKT | 0.370% | 8.7% | 17 |
| PCG@2004-01-02 | PCG | 0.316% | 7.5% | 176 |
| SLDB@2018-01-26 | SLDB | -0.314% | -7.4% | 5 |
| VVUS@2004-01-02 | VVUS | -0.304% | -7.2% | 103 |
| COTY@2013-06-13 | COTY | 0.301% | 7.1% | 93 |
| ARCT@2017-11-16 | ARCT | 0.284% | 6.7% | 28 |
| ERI@2014-09-22 | CZR | -0.273% | -6.5% | 91 |
| ALNY@2004-05-28 | ALNY | 0.272% | 6.4% | 315 |
| HZNP@2011-07-28 | HZNP | -0.261% | -6.2% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.06456 | -61.9% | 3.9993% | 9.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.04099 | 83.4% | 3.4182% | 8.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.03958 | 74.6% | 2.9523% | 7.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.02135 | 121.7% | 2.5975% | 6.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.04504 | 57.0% | -2.5662% | -6.1% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | -0.07958 | -29.3% | 2.3318% | 5.5% |  |
| 2020-06-29 | REGI@2012-01-19 | REGI | -0.23542 | 8.7% | -2.0471% | -4.8% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.06676 | -30.5% | 2.0328% | 4.8% |  |
| 2020-10-21 | SNAP@2017-03-02 | SNAP | 0.06647 | 28.3% | 1.8807% | 4.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02715 | 68.1% | 1.8478% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.03 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **33,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
