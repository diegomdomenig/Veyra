# r2_pr17_predicted_jump_premium__neg_in

Among predicted-event names only: minus the mean residual of the matched past events (the __signed result, mirrored).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 23% / 11% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.76 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 17.2% |
| cost-model cost a year | 9.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.88% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.62 |
| residual Sharpe after momentum and reversal | 0.56 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.57 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 2.52 | 1.96 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.99 |
| Sharpe, gross, best-net half-life | 0.44 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.00 |
| best-net half-life | 5 | 2 |
| style R² | 0.12 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.56** | -0.24 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.50 | 0.56 | -0.24 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.05 | -0.03 | 0.05 | -0.07 | -0.29 | -0.07 | -0.13 | -0.05 | 0.06 | 0.09 | 0.10 | 0.04 | -0.05 | 0.12 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.50 | -3.29% | 7.31% | 58.0% |
| 2 | -0.22 | 0.41 | -1.40% | 3.79% | 30.1% |
| 5 | -0.13 | 0.44 | -0.56% | 2.16% | 17.2% |
| 10 | -0.25 | 0.28 | -0.71% | 1.28% | 10.2% |
| 20 | -0.33 | 0.11 | -0.78% | 0.79% | 6.3% |
| 40 | -0.25 | 0.11 | -0.56% | 0.54% | 4.3% |
| 60 | -0.25 | 0.08 | -0.53% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.07 | 0.08 | 0.10 | 0.12 | 0.13 | 0.12 | 0.14 | 0.08 | 0.04 | 0.00 | 0.00 | 0.00 | -0.02 | -0.01 | -0.03 | 0.01 | -0.08 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 1.02 | 0.20 | 1.02 | 0.20 | 1.47 | 0.99 |
| 2013 | 0.15 | -0.62 | -1.59 | -0.62 | -1.59 | 0.08 | -0.68 |
| 2014 | 0.00 | 0.49 | -0.91 | 0.49 | -0.91 | 0.91 | 0.17 |
| 2015 | -0.21 | -1.44 | -2.57 | -1.44 | -2.57 | -0.95 | -1.64 |
| 2016 | 0.38 | 1.11 | 0.00 | 1.11 | 0.00 | 1.90 | 1.16 |
| 2017 | 0.10 | 2.03 | 1.13 | 2.03 | 1.13 | 2.44 | 1.88 |
| 2018 | 0.40 | 1.10 | -0.03 | 1.10 | -0.03 | 1.71 | 0.95 |
| 2019 | 0.46 | 2.60 | 1.77 | 2.60 | 1.77 | 0.61 | -0.03 |
| 2020 | 0.01 | 0.10 | -0.54 | 0.10 | -0.54 | -0.80 | -1.21 |
| 2021 | -0.06 | -1.03 | -1.68 | -1.03 | -1.68 | -1.40 | -1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 63% of the gross P&L (23% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 3.62% against 4.27%).
- Against the market: long side 5.38% a year (Sharpe 0.73), short side -1.15% (Sharpe -0.19; positive = its names lagged the market); long share 127%. Raw: long 12.89%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 2.68% | 0.47 | 0.29 |
| mid | 6% | 0.25% | 0.05 | 0.34 |
| high | 31% | 1.34% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WVE@2015-11-11 | WVE | 0.982% | 23.0% | 44 |
| DERM@2014-10-03 | DERM | 0.654% | 15.3% | 66 |
| EF@2004-01-02 | ACHN | -0.592% | -13.9% | 55 |
| PLAY@2014-10-10 | PLAY | -0.440% | -10.3% | 146 |
| GIII@2004-01-02 | GIII | -0.429% | -10.1% | 282 |
| RTRX@2014-01-10 | TVTX | 0.406% | 9.5% | 121 |
| PRVB@2018-07-24 | PRVB | -0.402% | -9.4% | 14 |
| FATE@2013-10-01 | FATE | -0.401% | -9.4% | 40 |
| SAGE@2014-07-18 | SAGE | 0.346% | 8.1% | 55 |
| ITMN@2004-01-02 | ITMN | 0.336% | 7.9% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.12633 | 52.8% | 6.6695% | 15.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.06680 | 84.4% | 5.6348% | 13.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02750 | 199.7% | 5.4925% | 12.9% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | 0.08899 | -58.3% | -5.1872% | -12.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.06069 | 58.7% | -3.5597% | -8.4% |  |
| 2021-12-16 | QURE@2014-02-05 | QURE | 0.10896 | -29.6% | -3.2253% | -7.6% |  |
| 2020-03-17 | XNCR@2013-12-03 | XNCR | -0.08126 | 37.7% | -3.0672% | -7.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.04227 | 70.0% | 2.9606% | 6.9% |  |
| 2021-07-06 | PRVB@2018-07-24 | PRVB | 0.11087 | -26.4% | -2.9252% | -6.9% |  |
| 2020-03-24 | JBL@2004-01-02 | JBL | -0.18337 | 14.6% | -2.6742% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.19 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **3,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
