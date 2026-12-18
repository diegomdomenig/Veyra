# r2_pm59_seasonality_resid__e_y2to3

Mean catalogue residual e over years 2-3 (both), over sig_e sqrt(21).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 13% / -8% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.95 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.42 |
| residual Sharpe after momentum and reversal | 0.50 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.47 |
| rank IC x 100 | 0.38 | 0.44 |
| IC t-stat | 4.85 | 4.60 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.24 |
| Sharpe, gross, best-net half-life | -0.06 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.50** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.56 | 0.50 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.09 | 0.12 | 0.07 | -0.02 | -0.01 | 0.37 | 0.00 | 0.60 | 0.01 | -0.33 | -0.38 | -0.27 | -0.30 | 0.28 | 0.47 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.56 | -3.17% | 3.83% | 30.4% |
| 2 | -0.77 | 0.44 | -1.29% | 1.78% | 14.1% |
| 5 | -0.55 | 0.33 | -0.97% | 1.29% | 10.2% |
| 10 | -0.55 | 0.14 | -1.00% | 1.01% | 8.0% |
| 20 | -0.56 | -0.01 | -1.07% | 0.79% | 6.3% |
| 40 | -0.50 | -0.07 | -1.01% | 0.62% | 4.9% |
| 60 | -0.43 | -0.06 | -0.92% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.30 | 0.27 | 0.21 | 0.18 | 0.21 | 0.18 | 0.18 | 0.17 | 0.13 | 0.11 | 0.09 | 0.09 | 0.06 | 0.01 | -0.04 | -0.02 | -0.08 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.58 | -1.16 | 2.58 | -1.16 | 1.26 | 0.66 |
| 2013 | 0.34 | 0.51 | -3.33 | 0.51 | -3.33 | -2.19 | -2.82 |
| 2014 | 0.16 | 0.09 | -3.10 | 0.09 | -3.10 | 0.92 | 0.40 |
| 2015 | 0.99 | 4.44 | 1.39 | 4.44 | 1.39 | 2.06 | 1.66 |
| 2016 | 0.72 | 1.40 | -1.11 | 1.40 | -1.11 | -1.90 | -2.26 |
| 2017 | 0.96 | 2.67 | -0.07 | 2.67 | -0.07 | -0.55 | -0.99 |
| 2018 | 0.32 | 1.09 | -1.56 | 1.09 | -1.56 | -0.12 | -0.58 |
| 2019 | -0.13 | -1.35 | -4.06 | -1.35 | -4.06 | -0.48 | -0.89 |
| 2020 | 0.26 | -0.17 | -1.86 | -0.17 | -1.86 | 1.24 | 0.96 |
| 2021 | -0.28 | -2.49 | -4.32 | -2.49 | -4.32 | -1.02 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.99% against 0.92%).
- Against the market: long side 0.46% a year (Sharpe 0.45), short side 0.44% (Sharpe 0.45; positive = its names lagged the market); long share 51%. Raw: long 8.34%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.30% | 0.34 | 0.34 |
| mid | 32% | 0.30% | 0.34 | 0.33 |
| high | 35% | 0.32% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -5.7% | 2285 |
| W@2014-10-02 | W | 0.038% | 4.2% | 1073 |
| TGTX@2013-05-30 | TGTX | -0.033% | -3.6% | 1249 |
| EXAS@2004-01-02 | EXAS | 0.032% | 3.5% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.031% | -3.4% | 1429 |
| JBL@2004-01-02 | JBL | -0.029% | -3.1% | 2517 |
| LCI@2004-01-02 | LCI | -0.028% | -3.0% | 1639 |
| PAMT@2012-03-22 | HEAR | 0.027% | 3.0% | 882 |
| CYRX@2015-07-24 | CYRX | 0.027% | 3.0% | 588 |
| GCA@2005-09-23 | EVRI | -0.027% | -2.9% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00180 | 124.5% | 0.2243% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00182 | 112.4% | -0.2040% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00114 | 168.1% | -0.1922% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00165 | 114.4% | 0.1886% | 2.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00198 | -89.9% | 0.1783% | 1.9% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00095 | 170.8% | 0.1629% | 1.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00167 | 92.4% | 0.1539% | 1.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00181 | 83.4% | 0.1509% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1506% | -1.6% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00201 | -69.4% | -0.1392% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.35 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **45,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
