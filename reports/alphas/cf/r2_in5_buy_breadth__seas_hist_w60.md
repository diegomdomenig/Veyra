# r2_in5_buy_breadth__seas_hist_w60

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0 (windows ending 252, 504, 756 sessions before); W = 60 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 11% / -29% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0092 / 2.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.42 |
| residual Sharpe after momentum and reversal | 0.89 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.56 |
| rank IC x 100 | 0.11 | 0.07 |
| IC t-stat | 0.55 | 0.33 |
| P&L t-stat, gross, unsmoothed | 0.95 | 0.57 |
| Sharpe, gross, best-net half-life | 0.70 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.43 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.89** | -0.12 | 0.01 | 0.19 |
| unsmoothed (h0) | 0.70 | 0.89 | -0.12 | 0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.27 | 0.08 | 0.29 | 0.05 | 0.18 | -0.44 | -0.03 | 0.07 | -0.28 | -0.19 | -0.35 | -0.26 | -0.39 | 0.09 | 0.43 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.70 | 0.05% | 0.70% | 5.5% |
| 2 | 0.02 | 0.58 | 0.04% | 0.56% | 4.4% |
| 5 | -0.06 | 0.44 | -0.09% | 0.50% | 4.0% |
| 10 | -0.16 | 0.30 | -0.25% | 0.47% | 3.7% |
| 20 | -0.28 | 0.14 | -0.44% | 0.42% | 3.4% |
| 40 | -0.40 | -0.02 | -0.65% | 0.38% | 3.0% |
| 60 | -0.40 | -0.04 | -0.67% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.06 | 0.05 | 0.02 | 0.03 | 0.04 | 0.04 | 0.04 | -0.00 | 0.01 | -0.00 | 0.00 | -0.03 | -0.04 | -0.08 | -0.09 | -0.11 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.50 | 0.04 | -0.58 | 0.04 | -0.58 | 0.04 | -0.58 |
| 2023 | -0.28 | 1.53 | 0.80 | 1.53 | 0.80 | 1.53 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -101% of the gross P&L (11% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.18% against 0.99%).
- Against the market: long side 0.51% a year (Sharpe 0.82), short side 0.50% (Sharpe 0.33; positive = its names lagged the market); long share 51%. Raw: long 1.41%, short -0.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.87% | 1.06 | 0.35 |
| mid | -5% | -0.05% | -0.06 | 0.33 |
| high | 18% | 0.17% | 0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.187% | -18.8% | 481 |
| HMST@2012-02-10 | HMST | 0.172% | 17.3% | 461 |
| RETA@2016-05-26 |  | -0.159% | -16.0% | 439 |
| PRVB@2018-07-24 |  | -0.148% | -14.8% | 81 |
| SI@2019-11-07 | SI | 0.147% | 14.8% | 314 |
| AXSM@2015-11-19 | AXSM | -0.107% | -10.8% | 501 |
| MAXR@2017-10-10 |  | -0.104% | -10.5% | 355 |
| WOW@2017-05-25 | WOW | 0.097% | 9.8% | 357 |
| CCXI@2012-02-08 |  | -0.096% | -9.6% | 210 |
| YMAB@2018-09-21 | YMAB | 0.094% | 9.5% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00129 | 259.7% | -0.3353% | -17.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00115 | 198.9% | -0.2286% | -11.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00155 | 124.8% | -0.1938% | -9.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00157 | 97.0% | -0.1526% | -7.7% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00124 | 109.2% | -0.1355% | -6.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00107 | 118.4% | -0.1263% | -6.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00156 | -74.6% | 0.1164% | 5.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00039 | 268.1% | 0.1046% | 5.3% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00122 | -83.1% | 0.1014% | 5.1% | yes |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00120 | -80.6% | 0.0969% | 4.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.36 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **3,214**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
