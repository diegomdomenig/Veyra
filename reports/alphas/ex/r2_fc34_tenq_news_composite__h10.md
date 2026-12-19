# r2_fc34_tenq_news_composite__h10

The main at DECAY 10; other names neutral; no position on sessions with fewer than 50 live names (FC34 b).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 22% / -1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 2.48 |
| IC t-stat (Newey-West, 10 lags) | 6.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0111 / 5.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.73 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 66% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.99 |
| residual Sharpe after momentum and reversal | 1.17 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.01 |
| rank IC x 100 | 0.34 | 0.32 |
| IC t-stat | 6.46 | 5.82 |
| P&L t-stat, gross, unsmoothed | 3.73 | 3.25 |
| Sharpe, gross, best-net half-life | 0.67 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.17** | 0.00 | -0.06 | 0.01 |
| unsmoothed (h0) | 1.10 | 1.17 | 0.00 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.04 | -0.00 | -0.02 | -0.03 | 0.03 | 0.10 | -0.21 | 0.04 | 0.02 | -0.00 | 0.04 | 0.05 | 0.07 | 0.09 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 1.10 | -1.05% | 4.04% | 32.0% |
| 2 | -0.29 | 0.91 | -0.61% | 2.36% | 18.8% |
| 5 | -0.44 | 0.69 | -0.71% | 1.60% | 12.7% |
| 10 | -0.42 | 0.67 | -0.62% | 1.35% | 10.7% |
| 20 | 0.00 | 0.65 | 0.00% | 0.59% | 4.7% |
| 40 | 0.17 | 0.67 | 0.24% | 0.43% | 3.5% |
| 60 | 0.16 | 0.61 | 0.23% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.25 | 0.14 | 0.15 | 0.12 | 0.09 | 0.11 | 0.06 | 0.05 | 0.03 | -0.00 | -0.04 | -0.01 | -0.05 | -0.04 | 0.02 | 0.02 | 0.01 | 0.02 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.09 | 0.31 | 2.09 | 0.31 | 2.04 | 1.67 |
| 2013 | 0.24 | -0.60 | -2.78 | -0.60 | -2.78 | 1.63 | 1.01 |
| 2014 | 0.44 | 0.50 | -1.57 | 0.50 | -1.57 | 2.31 | 1.66 |
| 2015 | 0.45 | 1.29 | -0.47 | 1.29 | -0.47 | 2.02 | 1.43 |
| 2016 | 0.72 | 2.53 | 0.83 | 2.53 | 0.83 | 0.31 | -0.29 |
| 2017 | 0.61 | 1.74 | -0.08 | 1.74 | -0.08 | 0.08 | -0.44 |
| 2018 | 0.22 | 0.93 | -0.67 | 0.93 | -0.67 | 0.44 | -0.07 |
| 2019 | 0.32 | 2.54 | 0.81 | 2.54 | 0.81 | -0.50 | -1.03 |
| 2020 | 0.08 | 0.81 | -0.04 | 0.81 | -0.04 | -2.27 | -2.70 |
| 2021 | -0.00 | 0.34 | -0.87 | 0.34 | -0.87 | 1.77 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 20% of the gross P&L (22% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 3.16% against 3.15%).
- Against the market: long side 2.22% a year (Sharpe 0.83), short side 0.93% (Sharpe 0.35; positive = its names lagged the market); long share 70%. Raw: long 7.21%, short -4.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 2.60% | 1.24 | 0.18 |
| mid | -32% | -1.01% | -0.55 | 0.20 |
| high | 50% | 1.56% | 0.87 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | -0.215% | -6.8% | 166 |
| OSTK@2004-01-02 | OSTK | 0.193% | 6.1% | 290 |
| CTRN@2005-05-18 | CTRN | 0.170% | 5.4% | 212 |
| URBN@2004-01-02 | URBN | -0.169% | -5.4% | 305 |
| LE@2014-04-07 | LE | -0.143% | -4.6% | 214 |
| TPNL@2018-08-10 | PAYS | -0.139% | -4.4% | 43 |
| LCI@2004-01-02 | LCI | 0.131% | 4.2% | 250 |
| WSM@2004-01-02 | WSM | 0.131% | 4.2% | 290 |
| PETS@2004-01-23 | PETS | -0.126% | -4.0% | 310 |
| GME@2004-01-02 | GME | 0.121% | 3.9% | 258 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-25 | GME@2004-01-02 | GME | 0.02760 | 52.7% | 1.4543% | 4.6% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02371 | 58.4% | -1.3842% | -4.4% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.02524 | 45.2% | -1.1414% | -3.6% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.04287 | 25.8% | 1.1065% | 3.5% |  |
| 2020-03-18 | ICHR@2016-12-09 | ICHR | -0.03004 | -28.2% | 0.8479% | 2.7% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02720 | 30.9% | -0.8410% | -2.7% |  |
| 2015-06-22 | AMBA@2012-10-10 | AMBA | -0.03836 | -20.9% | 0.8031% | 2.6% |  |
| 2020-04-06 | URBN@2004-01-02 | URBN | -0.03965 | 20.0% | -0.7948% | -2.5% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03195 | 22.2% | -0.7101% | -2.3% |  |
| 2019-08-30 | LCI@2004-01-02 | LCI | 0.04366 | 16.0% | 0.6981% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.14 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **82,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
