# r2_ps45_rule201_trigger_daily__1530_rd13

__1530 with the triggered side cut to (-13%, -10%]: names just past the threshold against names just short of it (a discontinuity design; deeper falls are news and continue).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 60% / -211% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0106 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.19 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.74% |
| daily turnover | 8.6% |
| cost-model cost a year | 6.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / -0.25% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.11 |
| residual Sharpe after momentum and reversal | 0.16 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.27 |
| rank IC x 100 | -0.36 | -0.24 |
| IC t-stat | -1.45 | -1.43 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.36 |
| Sharpe, gross, best-net half-life | -0.08 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.16** | -0.04 | -0.11 | 0.00 |
| unsmoothed (h0) | 0.12 | 0.16 | -0.04 | -0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.25 | 0.04 | 0.04 | -0.20 | -0.00 | 0.07 | 0.00 | 0.10 | -0.03 | -0.04 | 0.11 | 0.03 | -0.02 | 0.10 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.19 | 0.12 | -19.01% | 19.78% | 157.0% |
| 2 | -2.15 | -0.82 | -10.54% | 6.28% | 49.8% |
| 5 | -1.43 | -0.63 | -6.30% | 3.30% | 26.2% |
| 10 | -0.91 | -0.39 | -4.15% | 2.11% | 16.7% |
| 20 | -0.59 | -0.23 | -2.81% | 1.47% | 11.7% |
| 40 | -0.39 | -0.12 | -2.01% | 1.17% | 9.2% |
| 60 | -0.33 | -0.08 | -1.74% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.20 | -0.17 | -0.44 | -0.30 | -0.55 | -0.51 | -0.57 | -0.38 | -0.35 | -0.37 | -0.75 | -0.32 | -0.30 | -0.36 | -0.70 | -0.53 | -0.71 | -0.17 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.75 | -0.08 | -2.30 | -0.08 | -2.30 | -0.86 | -0.95 |
| 2013 | 0.20 | 0.40 | -1.98 | 0.40 | -1.98 | 0.44 | 0.04 |
| 2014 | -1.46 | 1.72 | -0.26 | 1.72 | -0.26 | 0.55 | 0.22 |
| 2015 | -0.47 | 1.00 | -1.56 | 1.00 | -1.56 | 0.31 | -0.06 |
| 2016 | 1.42 | 1.32 | -1.23 | 1.32 | -1.23 | 0.06 | -0.36 |
| 2017 | 0.02 | 0.32 | -2.32 | 0.32 | -2.32 | -0.33 | -0.75 |
| 2018 | -0.51 | -1.81 | -3.97 | -1.81 | -3.97 | 0.24 | -0.18 |
| 2019 | -0.38 | 0.32 | -2.19 | 0.32 | -2.19 | 0.09 | -0.36 |
| 2020 | -0.50 | -1.41 | -3.85 | -1.41 | -3.85 | -0.34 | -0.91 |
| 2021 | -0.15 | -0.34 | -2.31 | -0.34 | -2.31 | 0.75 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -23% of the gross P&L (60% of the absolute contributions); top 10 names: -211%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 2.04% against 1.01%).
- Against the market: long side -5.63% a year (Sharpe -0.90), short side 6.65% (Sharpe 0.73; positive = its names lagged the market); long share -555%. Raw: long 2.46%, short -1.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -160% | -1.62% | -0.28 | 0.33 |
| mid | 171% | 1.73% | 0.31 | 0.34 |
| high | 89% | 0.90% | 0.21 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITEK@2015-02-18 | RCKT | -0.412% | -40.7% | 463 |
| MDXG@2013-04-25 | MDXG | -0.408% | -40.4% | 927 |
| CCXI@2012-02-08 | CCXI | -0.402% | -39.7% | 475 |
| DNJR@2018-03-20 | BTBT | -0.346% | -34.2% | 186 |
| ADXS@2013-10-17 | ADXS | 0.345% | 34.1% | 636 |
| WATT@2014-03-28 | WATT | -0.331% | -32.7% | 658 |
| JCP@2004-01-02 | JCP | -0.294% | -29.1% | 1309 |
| PLSE@2016-05-18 | PLSE | -0.287% | -28.4% | 290 |
| TASR@2004-01-02 | AXON | -0.286% | -28.2% | 2189 |
| AAMC@2013-09-12 | AAMC | 0.284% | 28.1% | 221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.10355 | 53.7% | -5.5618% | -55.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02296 | 199.7% | -4.5868% | -45.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.05306 | 83.4% | -4.4249% | -43.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.04220 | 96.0% | -4.0503% | -40.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.02749 | 109.7% | -3.0155% | -29.8% |  |
| 2014-07-10 | LL@2007-11-09 | LL | -0.10805 | -21.5% | 2.3277% | 23.0% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.10195 | 21.9% | 2.2341% | 22.1% |  |
| 2014-07-22 | HLF@2004-12-16 | HLF | 0.08653 | 25.5% | 2.2024% | 21.8% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | -0.05325 | 40.3% | -2.1464% | -21.2% |  |
| 2016-06-24 | WLL@2004-01-02 | WLL | 0.14412 | -14.8% | -2.1262% | -21.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.61 | -0.37 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **46,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
