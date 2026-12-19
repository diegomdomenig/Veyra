# r2_an52_pt_batch_relative__u_ctrl_unb

Control: unbatched U, every named-broker item with a valid target, DECAY(U, k, 42); overlaps summed.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 17% / 20% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.96 |
| residual Sharpe after momentum and reversal | 0.87 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.90 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 0.97 | 0.27 |
| P&L t-stat, gross, unsmoothed | 3.25 | 3.06 |
| Sharpe, gross, best-net half-life | 0.77 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.87** | 0.10 | 0.13 | 0.06 |
| unsmoothed (h0) | 1.05 | 0.87 | 0.10 | 0.13 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.22 | -0.03 | 0.04 | 0.13 | 0.27 | -0.17 | 0.31 | -0.08 | -0.30 | -0.24 | -0.31 | -0.24 | 0.28 | 0.27 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 1.05 | 0.78% | 1.80% | 14.3% |
| 2 | 0.25 | 0.84 | 0.65% | 1.27% | 10.1% |
| 5 | 0.23 | 0.73 | 0.56% | 1.01% | 8.0% |
| 10 | 0.29 | 0.72 | 0.70% | 0.80% | 6.3% |
| 20 | 0.41 | 0.78 | 0.97% | 0.61% | 4.8% |
| 40 | 0.46 | 0.77 | 1.09% | 0.47% | 3.7% |
| 60 | 0.46 | 0.74 | 1.09% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.05 | 0.05 | 0.03 | 0.03 | 0.04 | 0.05 | 0.03 | 0.02 | 0.01 | 0.04 | 0.03 | 0.03 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.93 | 0.68 | 1.93 | 0.68 | 1.62 | 1.15 |
| 2013 | 0.21 | 1.17 | -0.14 | 1.17 | -0.14 | 1.17 | 0.68 |
| 2014 | 0.12 | 1.96 | 1.01 | 1.96 | 1.01 | 1.72 | 1.31 |
| 2015 | 0.08 | -0.36 | -1.16 | -0.36 | -1.16 | 0.69 | 0.35 |
| 2016 | -0.09 | -0.36 | -0.97 | -0.36 | -0.97 | -1.68 | -1.91 |
| 2017 | -0.03 | 1.11 | 0.59 | 1.11 | 0.59 | 0.54 | 0.25 |
| 2018 | 0.02 | 2.03 | 1.12 | 2.03 | 1.12 | 1.20 | 0.91 |
| 2019 | 0.10 | 1.42 | 0.50 | 1.42 | 0.50 | 1.88 | 1.52 |
| 2020 | -0.22 | 1.42 | 0.84 | 1.42 | 0.84 | 1.08 | 0.81 |
| 2021 | 0.11 | 1.53 | 0.75 | 1.53 | 0.75 | 1.39 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 82% of the gross P&L (17% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.48% against 2.84%).
- Against the market: long side 1.81% a year (Sharpe 0.60), short side 1.02% (Sharpe 0.49; positive = its names lagged the market); long share 64%. Raw: long 9.69%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.07% | 0.65 | 0.16 |
| mid | 23% | 0.64% | 0.39 | 0.30 |
| high | 40% | 1.12% | 0.57 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.238% | 8.4% | 956 |
| ZGNX@2010-11-23 | ZGNX | 0.210% | 7.4% | 682 |
| WLL@2004-01-02 | WLL | -0.121% | -4.3% | 1782 |
| ZYNE@2015-08-05 | ZYNE | -0.117% | -4.1% | 256 |
| AAPL@2004-01-02 | AAPL | 0.102% | 3.6% | 2501 |
| SM@2004-01-02 | SM | -0.096% | -3.4% | 1600 |
| IPOA@2017-09-29 | SPCE | 0.095% | 3.4% | 464 |
| MU@2004-01-02 | MU | 0.091% | 3.2% | 2182 |
| BE@2018-07-25 | BE | 0.089% | 3.1% | 493 |
| GBT@2015-08-12 | GBT | 0.082% | 2.9% | 1028 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.01167 | 172.2% | 2.0103% | 7.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.01252 | 119.6% | 1.4970% | 5.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01109 | 73.9% | 0.8194% | 2.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00949 | 72.0% | 0.6833% | 2.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01217 | -55.7% | -0.6778% | -2.4% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00938 | -57.4% | 0.5381% | 1.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00573 | 89.7% | 0.5141% | 1.8% |  |
| 2016-09-15 | AERI@2013-10-25 | AERI | 0.01056 | 44.9% | 0.4736% | 1.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00822 | 51.7% | -0.4248% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00325 | 130.4% | -0.4245% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.08 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **93,319**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
