# r2_fc31_cfo_resid_10q__gap0_h5

__h5 where the 10-Q came with the release (gap 0, or no earlier release).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.04** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 16% / 17% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0143 / 2.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -2.39 |
| annual return, net of 5 bps | 2.14% |
| daily turnover | 12.6% |
| cost-model cost a year | 14.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.92% / 1.88% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.35.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.04 | 0.82 |
| residual Sharpe after momentum and reversal | 1.01 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.81 |
| rank IC x 100 | 0.26 | 0.24 |
| IC t-stat | 2.94 | 2.95 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.61 |
| Sharpe, gross, best-net half-life | 0.99 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.56 |
| best-net half-life | 2 | 20 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.04 | **1.01** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 1.04 | 1.01 | 0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.08 | 0.03 | 0.09 | -0.09 | -0.03 | 0.03 | 0.17 | 0.05 | 0.01 | -0.04 | -0.05 | -0.10 | -0.06 | 0.05 | 0.06 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 1.04 | 1.41% | 2.31% | 18.3% |
| 2 | 0.56 | 0.99 | 2.14% | 1.59% | 12.6% |
| 5 | 0.37 | 0.80 | 1.29% | 1.38% | 10.9% |
| 10 | 0.29 | 0.69 | 1.06% | 1.35% | 10.7% |
| 20 | -0.09 | 0.25 | -0.32% | 1.02% | 8.1% |
| 40 | 0.20 | 0.40 | 0.74% | 0.50% | 4.0% |
| 60 | 0.21 | 0.40 | 0.82% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.28 | 0.20 | 0.23 | 0.13 | 0.03 | 0.04 | 0.18 | 0.07 | 0.07 | 0.08 | -0.04 | -0.00 | -0.03 | -0.04 | 0.03 | 0.08 | 0.09 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.48 | -0.03 | 0.48 | -0.03 | -0.18 | -0.48 |
| 2013 | 0.67 | 2.27 | 1.56 | 2.27 | 1.56 | 1.29 | 0.63 |
| 2014 | 0.20 | 1.20 | 0.23 | 1.20 | 0.23 | -0.42 | -1.01 |
| 2015 | 0.58 | 1.14 | 0.54 | 1.14 | 0.54 | 1.64 | 1.09 |
| 2016 | 0.07 | 2.03 | 1.49 | 2.03 | 1.49 | 1.76 | 1.25 |
| 2017 | 0.60 | 1.10 | -0.07 | 1.10 | -0.07 | 0.95 | 0.14 |
| 2018 | -0.06 | 0.51 | -0.08 | 0.51 | -0.08 | 1.48 | 1.03 |
| 2019 | 0.26 | 0.16 | -0.50 | 0.16 | -0.50 | 1.16 | 0.65 |
| 2020 | 0.13 | 1.44 | 0.83 | 1.44 | 0.83 | 1.75 | 1.50 |
| 2021 | 0.15 | 0.53 | -0.09 | 0.53 | -0.09 | 0.10 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.04

- Top 1% of name-days: 18% of the gross P&L (16% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.75% against 3.77%).
- Against the market: long side 1.25% a year (Sharpe 0.46), short side 2.50% (Sharpe 0.84; positive = its names lagged the market); long share 33%. Raw: long 0.99%, short 2.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.39% | 0.61 | 0.08 |
| mid | 42% | 1.60% | 0.63 | 0.08 |
| high | 21% | 0.78% | 0.43 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGS@2018-01-26 | AGS | 0.388% | 10.3% | 4 |
| FNKO@2017-11-02 | FNKO | -0.325% | -8.6% | 3 |
| ITEK@2015-02-18 | RCKT | -0.318% | -8.4% | 32 |
| OMER@2009-10-08 | OMER | -0.275% | -7.3% | 112 |
| CEMP@2012-02-03 | CEMP | 0.236% | 6.2% | 20 |
| VTUS@2010-12-17 | ASMB | 0.200% | 5.3% | 19 |
| DCPH@2017-09-28 | DCPH | 0.191% | 5.1% | 33 |
| CINF@2004-01-02 | CINF | 0.186% | 4.9% | 117 |
| MDR@2004-01-02 | MDR | 0.180% | 4.8% | 62 |
| SRNE@2013-10-25 | SRNE | 0.165% | 4.4% | 55 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | ITEK@2015-02-18 | RCKT | 0.17095 | -20.5% | -3.4960% | -9.3% |  |
| 2020-03-12 | AGS@2018-01-26 | AGS | -0.12901 | -24.9% | 3.2128% | 8.5% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.03969 | -60.9% | 2.4154% | 6.4% |  |
| 2020-03-12 | FNKO@2017-11-02 | FNKO | 0.12901 | -18.7% | -2.4104% | -6.4% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.03328 | 72.0% | -2.3967% | -6.4% |  |
| 2016-08-17 | PTLA@2013-05-22 | PTLA | -0.14700 | -11.0% | 1.6131% | 4.3% |  |
| 2020-03-12 | DCPH@2017-09-28 | DCPH | -0.12327 | -11.3% | 1.3876% | 3.7% |  |
| 2021-08-19 | RMG@2019-05-01 | RMO | -0.10738 | -12.3% | 1.3227% | 3.5% |  |
| 2014-05-16 | RAX@2008-08-08 | RAX | 0.07316 | 17.7% | 1.2971% | 3.4% |  |
| 2021-02-23 | SRNE@2013-10-25 | SRNE | -0.09014 | -14.2% | 1.2762% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.11 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **74,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
