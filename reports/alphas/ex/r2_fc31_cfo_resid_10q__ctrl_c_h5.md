# r2_fc31_cfo_resid_10q__ctrl_c_h5

Control on the __h5 book: c = SUR(cfo_q / A1) itself, DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.88** |
| Sharpe, gross, unsmoothed | 1.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.88 / 1.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.91 / 1.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 23% / 8% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 4.56 |
| IC t-stat (Newey-West, 10 lags) | 7.77 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0238 / 8.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.38 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -6.53 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 35.5% |
| cost-model cost a year | 30.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.59% / 1.80% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.88 | 1.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.88 | 1.71 |
| residual Sharpe after momentum and reversal | 1.88 | 1.77 |
| Sharpe, gross, returns clipped at ±30% | 1.91 | 1.79 |
| rank IC x 100 | 0.66 | 0.66 |
| IC t-stat | 7.77 | 7.65 |
| P&L t-stat, gross, unsmoothed | 5.38 | 4.70 |
| Sharpe, gross, best-net half-life | 1.88 | 1.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.30 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.88 | **1.88** | 0.07 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.88 | 1.88 | 0.07 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.02 | 0.02 | -0.05 | -0.07 | 0.09 | 0.03 | -0.01 | 0.09 | -0.06 | -0.06 | -0.06 | -0.05 | 0.08 | 0.04 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 1.88 | 0.81% | 4.48% | 35.5% |
| 2 | 0.13 | 1.32 | 0.32% | 2.68% | 21.3% |
| 5 | -0.26 | 0.97 | -0.42% | 1.77% | 14.1% |
| 10 | -0.42 | 0.70 | -0.61% | 1.40% | 11.1% |
| 20 | -0.01 | 0.59 | -0.01% | 0.63% | 5.0% |
| 40 | 0.07 | 0.52 | 0.12% | 0.47% | 3.7% |
| 60 | 0.10 | 0.51 | 0.16% | 0.43% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.38 | 0.29 | 0.26 | 0.23 | 0.14 | 0.21 | 0.17 | 0.15 | 0.22 | 0.15 | 0.12 | 0.14 | 0.06 | 0.01 | 0.03 | 0.09 | 0.07 | 0.03 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.30 | -0.94 | 1.30 | -0.94 | 1.30 | -0.94 |
| 2013 | 0.72 | 2.93 | 0.32 | 2.93 | 0.32 | 2.93 | 0.32 |
| 2014 | 0.48 | 1.66 | -0.52 | 1.66 | -0.52 | 1.66 | -0.52 |
| 2015 | 0.94 | 3.20 | 1.29 | 3.20 | 1.29 | 3.20 | 1.29 |
| 2016 | 0.73 | 3.52 | 1.56 | 3.52 | 1.56 | 3.52 | 1.56 |
| 2017 | 1.42 | 3.72 | 1.63 | 3.72 | 1.63 | 3.72 | 1.63 |
| 2018 | 0.91 | 2.71 | 1.02 | 2.71 | 1.02 | 2.71 | 1.02 |
| 2019 | 0.59 | 1.13 | -0.64 | 1.13 | -0.64 | 1.13 | -0.64 |
| 2020 | 0.31 | 1.23 | 0.32 | 1.23 | 0.32 | 1.23 | 0.32 |
| 2021 | 0.02 | 0.33 | -1.09 | 0.33 | -1.09 | 0.33 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.88

- Top 1% of name-days: 33% of the gross P&L (23% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.91 (return a year 5.44% against 5.40%).
- Against the market: long side 3.59% a year (Sharpe 1.54), short side 1.80% (Sharpe 0.75; positive = its names lagged the market); long share 67%. Raw: long 4.60%, short 0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 3.35% | 1.66 | 0.13 |
| mid | 29% | 1.55% | 0.85 | 0.14 |
| high | 9% | 0.51% | 0.33 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZIXI@2004-01-02 | ZIXI | 0.198% | 3.7% | 10 |
| KMRT@2004-01-02 | SHLD | 0.175% | 3.2% | 40 |
| CTRN@2005-05-18 | CTRN | 0.165% | 3.1% | 87 |
| DOMO@2018-06-29 | DOMO | 0.163% | 3.0% | 14 |
| LORL@2005-12-08 | LORL | 0.157% | 2.9% | 153 |
| ITEK@2015-02-18 | RCKT | -0.155% | -2.9% | 40 |
| FRAN@2011-07-22 | FRAN | -0.149% | -2.8% | 68 |
| TDSC@2004-01-02 | DDD | -0.144% | -2.7% | 164 |
| JWN@2004-01-02 | JWN | 0.136% | 2.5% | 119 |
| LE@2014-04-07 | LE | -0.134% | -2.5% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.04482 | -32.2% | 1.4451% | 2.7% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.04876 | -26.2% | 1.2775% | 2.4% |  |
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.04027 | -29.9% | -1.2035% | -2.2% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.04979 | 23.6% | -1.1761% | -2.2% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.05229 | -20.7% | 1.0819% | 2.0% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.04781 | 20.8% | 0.9961% | 1.8% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.06030 | -15.5% | 0.9353% | 1.7% |  |
| 2021-03-17 | VUZI@2015-01-28 | VUZI | 0.05776 | 16.0% | 0.9241% | 1.7% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.04106 | -21.8% | 0.8953% | 1.7% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.04164 | 21.4% | -0.8912% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.07 | 0.46 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **74,839**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
