# r2_pr17_predicted_jump_premium__q8

As the main one over quarters 1-8 (P >= 0.5).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 445% / 42% / 25% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.25 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.29 |
| rank IC x 100 | -0.11 | -0.12 |
| IC t-stat | -0.63 | -0.72 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.79 |
| Sharpe, gross, best-net half-life | 0.22 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.31** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.31 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.26 | 0.11 | -0.04 | -0.08 | -0.13 | 0.05 | -0.18 | 0.09 | 0.10 | 0.06 | 0.27 | 0.10 | -0.17 | 0.14 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.33 | -4.02% | 5.16% | 41.0% |
| 2 | -0.73 | 0.14 | -2.62% | 2.87% | 22.8% |
| 5 | -0.75 | 0.03 | -1.98% | 1.81% | 14.3% |
| 10 | -0.79 | -0.01 | -1.41% | 1.15% | 9.1% |
| 20 | -0.59 | 0.12 | -0.81% | 0.73% | 5.8% |
| 40 | -0.39 | 0.20 | -0.49% | 0.50% | 3.9% |
| 60 | -0.30 | 0.22 | -0.38% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.14 | -0.15 | -0.07 | -0.03 | -0.16 | -0.29 | -0.25 | -0.40 | -0.39 | -0.32 | -0.29 | -0.30 | -0.39 | -0.43 | -0.38 | -0.44 | -0.39 | -0.25 | -0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.57 | -0.95 | 0.57 | -0.95 | -1.34 | -1.86 |
| 2013 | 0.10 | -0.19 | -1.79 | -0.19 | -1.79 | -0.45 | -1.07 |
| 2014 | 0.32 | 2.14 | 0.41 | 2.14 | 0.41 | 1.41 | 0.81 |
| 2015 | 0.08 | -0.05 | -1.30 | -0.05 | -1.30 | 1.86 | 1.35 |
| 2016 | -0.02 | 2.14 | 0.90 | 2.14 | 0.90 | 2.25 | 1.70 |
| 2017 | -0.50 | 1.29 | 0.01 | 1.29 | 0.01 | -0.28 | -0.82 |
| 2018 | -0.74 | -0.38 | -1.81 | -0.38 | -1.81 | -0.59 | -1.12 |
| 2019 | -0.40 | -0.55 | -1.86 | -0.55 | -1.86 | -0.90 | -1.51 |
| 2020 | -0.81 | 1.48 | 0.43 | 1.48 | 0.43 | -0.42 | -0.87 |
| 2021 | 0.61 | -2.03 | -3.04 | -2.03 | -3.04 | 0.73 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 445% of the gross P&L (42% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.56% against 1.39%).
- Against the market: long side 1.07% a year (Sharpe 0.22), short side 0.35% (Sharpe 0.18; positive = its names lagged the market); long share 75%. Raw: long 8.87%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.14% | 0.06 | 0.30 |
| mid | 79% | 1.10% | 0.38 | 0.32 |
| high | 11% | 0.15% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.524% | -37.7% | 2495 |
| GIII@2004-01-02 | GIII | 0.357% | 25.6% | 2516 |
| STZ@2004-01-02 | STZ | 0.338% | 24.3% | 2516 |
| SCS@2004-01-02 | SCS | -0.253% | -18.2% | 2516 |
| AYI@2004-01-02 | AYI | 0.227% | 16.3% | 2516 |
| NKE@2004-01-02 | NKE | 0.217% | 15.6% | 2516 |
| DRI@2004-01-02 | DRI | -0.213% | -15.3% | 2516 |
| BWS@2004-01-02 | CAL | 0.206% | 14.8% | 2516 |
| CCL@2004-01-02 | CCL | -0.183% | -13.2% | 1763 |
| FATE@2013-10-01 | FATE | 0.182% | 13.1% | 591 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-22 | SCS@2004-01-02 | SCS | 0.11578 | -22.9% | -2.6553% | -19.1% |  |
| 2021-12-21 | RAD@2004-01-02 | RAD | 0.10149 | 21.4% | 2.1689% | 15.6% |  |
| 2020-03-24 | AYI@2004-01-02 | AYI | 0.10395 | 18.2% | 1.8938% | 13.6% |  |
| 2021-09-30 | BBBY@2004-01-02 | BBBY | 0.07858 | -22.2% | -1.7433% | -12.6% |  |
| 2021-06-25 | NKE@2004-01-02 | NKE | 0.09054 | 15.5% | 1.4062% | 10.1% |  |
| 2021-06-24 | RAD@2004-01-02 | RAD | 0.09213 | -14.5% | -1.3355% | -9.6% |  |
| 2019-09-25 | SNX@2004-01-02 | SNX | 0.06800 | 17.6% | 1.1960% | 8.6% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.02776 | -42.2% | -1.1722% | -8.4% |  |
| 2021-03-31 | AYI@2004-01-02 | AYI | 0.08291 | 13.3% | 1.1041% | 8.0% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.02973 | 36.4% | 1.0835% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.18 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **7,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
