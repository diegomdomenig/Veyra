# r2_pm59_seasonality_resid__y2to4

enow over years 2-4: no year 1 (which sits inside the 12-1 momentum window).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 4.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.35 |
| residual Sharpe after momentum and reversal | 0.35 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.40 |
| rank IC x 100 | 0.35 | 0.43 |
| IC t-stat | 4.39 | 4.62 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.09 |
| Sharpe, gross, best-net half-life | 0.03 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.35** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.43 | 0.35 | 0.06 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | 0.12 | 0.08 | -0.04 | -0.03 | 0.35 | 0.01 | 0.54 | 0.02 | -0.32 | -0.37 | -0.24 | -0.28 | 0.28 | 0.41 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.43 | -3.42% | 3.90% | 30.9% |
| 2 | -0.91 | 0.26 | -1.58% | 1.79% | 14.2% |
| 5 | -0.68 | 0.18 | -1.22% | 1.29% | 10.2% |
| 10 | -0.59 | 0.09 | -1.10% | 1.02% | 8.1% |
| 20 | -0.51 | 0.03 | -0.99% | 0.79% | 6.3% |
| 40 | -0.41 | 0.02 | -0.85% | 0.63% | 5.0% |
| 60 | -0.35 | 0.03 | -0.74% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.27 | 0.24 | 0.15 | 0.12 | 0.15 | 0.13 | 0.10 | 0.09 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 | -0.01 | -0.04 | -0.02 | -0.08 | -0.08 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.49 | -2.18 | 1.49 | -2.18 | 0.13 | -0.52 |
| 2013 | 0.29 | 0.79 | -3.34 | 0.79 | -3.34 | -1.22 | -1.92 |
| 2014 | 0.15 | 0.59 | -2.45 | 0.59 | -2.45 | 0.93 | 0.39 |
| 2015 | 0.93 | 3.25 | 0.29 | 3.25 | 0.29 | 1.90 | 1.43 |
| 2016 | 0.65 | 1.07 | -1.45 | 1.07 | -1.45 | -1.94 | -2.28 |
| 2017 | 1.04 | 2.59 | -0.02 | 2.59 | -0.02 | -0.17 | -0.60 |
| 2018 | 0.15 | 0.69 | -1.87 | 0.69 | -1.87 | -0.44 | -0.91 |
| 2019 | 0.02 | -0.82 | -3.45 | -0.82 | -3.45 | -0.17 | -0.53 |
| 2020 | 0.18 | -0.27 | -1.89 | -0.27 | -1.89 | 1.45 | 1.18 |
| 2021 | -0.27 | -2.30 | -4.08 | -2.30 | -4.08 | -0.47 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -101% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.77% against 0.72%).
- Against the market: long side 0.50% a year (Sharpe 0.47), short side 0.21% (Sharpe 0.21; positive = its names lagged the market); long share 71%. Raw: long 8.38%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.36% | 0.39 | 0.34 |
| mid | 26% | 0.19% | 0.20 | 0.33 |
| high | 25% | 0.18% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -6.2% | 2285 |
| ITMN@2004-01-02 |  | 0.040% | 5.6% | 691 |
| TGTX@2013-05-30 | TGTX | -0.038% | -5.2% | 1249 |
| WATT@2014-03-28 | WATT | -0.035% | -4.9% | 551 |
| EXAS@2004-01-02 | EXAS | 0.033% | 4.5% | 2517 |
| W@2014-10-02 | W | 0.033% | 4.5% | 1073 |
| ARWR@2004-09-03 | ARWR | -0.031% | -4.3% | 1429 |
| PLUG@2004-01-02 | PLUG | -0.031% | -4.2% | 442 |
| DXCM@2005-04-14 | DXCM | 0.030% | 4.2% | 2517 |
| PVH@2004-01-02 | PVH | -0.030% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00201 | 170.8% | 0.3440% | 4.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00151 | 168.1% | -0.2538% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00179 | 112.4% | -0.2013% | -2.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00203 | -89.9% | 0.1823% | 2.5% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00157 | 114.4% | 0.1800% | 2.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00182 | 92.4% | 0.1683% | 2.3% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00222 | 72.9% | -0.1620% | -2.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00194 | 83.4% | -0.1619% | -2.2% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00192 | -75.9% | -0.1458% | -2.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00132 | 109.7% | -0.1447% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.29 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **44,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
