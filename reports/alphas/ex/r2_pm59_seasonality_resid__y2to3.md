# r2_pm59_seasonality_resid__y2to3

Mean enow over years 2-3 (both), over sig_e sqrt(21).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -73% / 13% / -9% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.96 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.46 |
| residual Sharpe after momentum and reversal | 0.44 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.51 |
| rank IC x 100 | 0.37 | 0.46 |
| IC t-stat | 4.65 | 4.78 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.40 |
| Sharpe, gross, best-net half-life | -0.04 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.44** | 0.06 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.50 | 0.44 | 0.06 | 0.00 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.12 | 0.07 | -0.03 | 0.01 | 0.38 | -0.01 | 0.60 | 0.03 | -0.33 | -0.37 | -0.26 | -0.28 | 0.29 | 0.47 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.96 | 0.50 | -3.26% | 3.85% | 30.5% |
| 2 | -0.80 | 0.39 | -1.36% | 1.78% | 14.1% |
| 5 | -0.58 | 0.29 | -1.03% | 1.29% | 10.2% |
| 10 | -0.57 | 0.11 | -1.06% | 1.01% | 8.0% |
| 20 | -0.57 | -0.03 | -1.10% | 0.79% | 6.3% |
| 40 | -0.49 | -0.07 | -1.01% | 0.62% | 4.9% |
| 60 | -0.41 | -0.04 | -0.89% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.30 | 0.28 | 0.21 | 0.17 | 0.21 | 0.17 | 0.17 | 0.17 | 0.13 | 0.10 | 0.08 | 0.07 | 0.05 | 0.00 | -0.04 | -0.02 | -0.08 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.21 | -1.39 | 2.21 | -1.39 | 1.32 | 0.73 |
| 2013 | 0.43 | 0.85 | -2.97 | 0.85 | -2.97 | -1.86 | -2.48 |
| 2014 | 0.14 | -0.24 | -3.35 | -0.24 | -3.35 | 1.06 | 0.55 |
| 2015 | 0.90 | 3.94 | 0.94 | 3.94 | 0.94 | 1.83 | 1.41 |
| 2016 | 0.62 | 0.79 | -1.66 | 0.79 | -1.66 | -1.95 | -2.29 |
| 2017 | 0.95 | 2.68 | 0.06 | 2.68 | 0.06 | -0.43 | -0.87 |
| 2018 | 0.30 | 1.01 | -1.62 | 1.01 | -1.62 | -0.30 | -0.77 |
| 2019 | -0.10 | -1.40 | -4.12 | -1.40 | -4.12 | -0.45 | -0.87 |
| 2020 | 0.24 | -0.15 | -1.78 | -0.15 | -1.78 | 1.17 | 0.90 |
| 2021 | -0.15 | -2.01 | -3.84 | -2.01 | -3.84 | -0.84 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -73% of the gross P&L (13% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.92% against 0.83%).
- Against the market: long side 0.40% a year (Sharpe 0.39), short side 0.42% (Sharpe 0.42; positive = its names lagged the market); long share 49%. Raw: long 8.28%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.23% | 0.26 | 0.34 |
| mid | 32% | 0.27% | 0.30 | 0.33 |
| high | 40% | 0.33% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -6.3% | 2285 |
| W@2014-10-02 | W | 0.038% | 4.6% | 1073 |
| TGTX@2013-05-30 | TGTX | -0.035% | -4.2% | 1249 |
| EXAS@2004-01-02 | EXAS | 0.031% | 3.8% | 2517 |
| JBL@2004-01-02 | JBL | -0.030% | -3.6% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.029% | -3.4% | 1429 |
| WATT@2014-03-28 | WATT | -0.028% | -3.4% | 551 |
| CYRX@2015-07-24 | CYRX | 0.028% | 3.4% | 588 |
| GCA@2005-09-23 | EVRI | -0.028% | -3.4% | 1070 |
| FATE@2013-10-01 | FATE | 0.027% | 3.3% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00178 | 124.5% | 0.2214% | 2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00192 | 112.4% | -0.2154% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00127 | 168.1% | -0.2129% | -2.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00208 | -89.9% | 0.1867% | 2.2% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00160 | 114.4% | 0.1829% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1664% | 2.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00195 | 83.4% | 0.1629% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00167 | 92.4% | 0.1547% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1509% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00096 | 134.8% | -0.1299% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.35 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **46,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
