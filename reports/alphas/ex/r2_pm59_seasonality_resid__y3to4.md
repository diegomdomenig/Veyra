# r2_pm59_seasonality_resid__y3to4

enow over years 3-4 only (distant half; variant d capped).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.17 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.41 |
| residual Sharpe after momentum and reversal | 0.40 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.44 |
| rank IC x 100 | 0.25 | 0.32 |
| IC t-stat | 3.46 | 3.64 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.28 |
| Sharpe, gross, best-net half-life | 0.27 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.40** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.40 | 0.04 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.09 | 0.09 | -0.05 | -0.03 | 0.30 | 0.03 | 0.35 | -0.00 | -0.26 | -0.32 | -0.18 | -0.24 | 0.26 | 0.25 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.44 | -3.41% | 3.86% | 30.6% |
| 2 | -1.01 | 0.26 | -1.61% | 1.78% | 14.1% |
| 5 | -0.70 | 0.25 | -1.13% | 1.28% | 10.2% |
| 10 | -0.48 | 0.28 | -0.79% | 1.01% | 8.0% |
| 20 | -0.29 | 0.32 | -0.50% | 0.79% | 6.2% |
| 40 | -0.18 | 0.31 | -0.32% | 0.62% | 4.9% |
| 60 | -0.16 | 0.27 | -0.29% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.18 | 0.14 | 0.09 | 0.06 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 | 0.13 | 0.09 | 0.09 | 0.05 | 0.04 | 0.05 | -0.01 | -0.00 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.46 | -3.21 | 0.46 | -3.21 | -0.78 | -1.55 |
| 2013 | 0.03 | -0.01 | -4.18 | -0.01 | -4.18 | -0.12 | -0.85 |
| 2014 | 0.11 | 0.61 | -2.64 | 0.61 | -2.64 | 0.73 | 0.15 |
| 2015 | 0.59 | 1.68 | -1.45 | 1.68 | -1.45 | 1.61 | 1.06 |
| 2016 | 0.37 | 1.03 | -1.71 | 1.03 | -1.71 | -1.43 | -1.87 |
| 2017 | 0.72 | 1.94 | -1.18 | 1.94 | -1.18 | 0.02 | -0.55 |
| 2018 | 0.37 | 1.68 | -0.55 | 1.68 | -0.55 | -0.04 | -0.47 |
| 2019 | 0.03 | -0.72 | -3.33 | -0.72 | -3.33 | 0.14 | -0.25 |
| 2020 | 0.17 | 0.21 | -1.55 | 0.21 | -1.55 | 1.79 | 1.49 |
| 2021 | -0.13 | -1.49 | -3.57 | -1.49 | -3.57 | -0.02 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -0% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.70% against 0.69%).
- Against the market: long side 0.53% a year (Sharpe 0.51), short side 0.16% (Sharpe 0.15; positive = its names lagged the market); long share 77%. Raw: long 8.40%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.46% | 0.51 | 0.34 |
| mid | 27% | 0.19% | 0.21 | 0.33 |
| high | 7% | 0.05% | 0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | 0.045% | 6.4% | 691 |
| EXAS@2004-01-02 | EXAS | 0.035% | 5.0% | 2517 |
| ITEK@2015-02-18 | RCKT | -0.033% | -4.8% | 483 |
| PVH@2004-01-02 | PVH | -0.033% | -4.7% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.032% | 4.6% | 1574 |
| IBTX@2013-04-03 | IBTX | 0.032% | 4.6% | 882 |
| LAD@2004-01-02 | LAD | 0.031% | 4.5% | 2517 |
| GIII@2004-01-02 | GIII | 0.031% | 4.5% | 2517 |
| TGTX@2013-05-30 | TGTX | -0.031% | -4.5% | 1078 |
| SCSS@2004-01-02 | SNBR | 0.029% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00228 | 170.8% | 0.3886% | 5.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00162 | 172.2% | 0.2797% | 4.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00175 | 112.4% | -0.1970% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1760% | 2.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00233 | 72.9% | -0.1698% | -2.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00198 | 83.4% | -0.1650% | -2.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00200 | -75.9% | -0.1519% | -2.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00177 | 78.7% | -0.1394% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1356% | 2.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00176 | -73.9% | 0.1303% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.15 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **44,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
