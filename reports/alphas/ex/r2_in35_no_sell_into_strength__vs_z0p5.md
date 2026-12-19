# r2_in35_no_sell_into_strength__vs_z0p5

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 0.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 666% / 19% / 221% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.06 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.58 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.83% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | -0.12 |
| residual Sharpe after momentum and reversal | 0.09 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.13 |
| rank IC x 100 | -0.11 | -0.21 |
| IC t-stat | -2.06 | -3.35 |
| P&L t-stat, gross, unsmoothed | 0.11 | -0.39 |
| Sharpe, gross, best-net half-life | -0.41 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.60 |
| best-net half-life | 60 | 40 |
| style R² | 0.24 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.09** | -0.12 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.04 | 0.09 | -0.12 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.03 | -0.15 | -0.03 | 0.06 | -0.04 | -0.42 | -0.00 | -0.30 | -0.02 | 0.24 | 0.22 | 0.21 | 0.20 | -0.20 | 0.24 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.04 | -6.93% | 6.85% | 54.4% |
| 2 | -1.18 | -0.39 | -4.98% | 3.08% | 24.4% |
| 5 | -1.21 | -0.58 | -3.96% | 1.82% | 14.4% |
| 10 | -1.10 | -0.59 | -3.06% | 1.17% | 9.3% |
| 20 | -0.90 | -0.47 | -2.15% | 0.77% | 6.1% |
| 40 | -0.77 | -0.39 | -1.58% | 0.52% | 4.1% |
| 60 | -0.76 | -0.41 | -1.46% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.09 | -0.17 | -0.11 | -0.09 | -0.11 | -0.15 | -0.16 | -0.18 | -0.16 | -0.19 | -0.20 | -0.17 | -0.24 | -0.18 | -0.13 | -0.17 | -0.14 | -0.10 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.81 | 0.04 | 1.81 | 0.04 | 0.21 | -0.19 |
| 2013 | -0.16 | 0.35 | -1.46 | 0.35 | -1.46 | 0.89 | 0.50 |
| 2014 | -0.02 | 0.27 | -1.25 | 0.27 | -1.25 | 0.37 | -0.12 |
| 2015 | -0.53 | -0.75 | -2.77 | -0.75 | -2.77 | -0.36 | -0.76 |
| 2016 | -0.02 | 1.16 | -0.62 | 1.16 | -0.62 | 0.65 | 0.25 |
| 2017 | -0.11 | -0.70 | -2.44 | -0.70 | -2.44 | -0.45 | -0.89 |
| 2018 | -0.01 | 0.26 | -1.54 | 0.26 | -1.54 | -0.42 | -0.77 |
| 2019 | -0.04 | 0.32 | -1.33 | 0.32 | -1.33 | -0.79 | -1.10 |
| 2020 | -0.34 | -2.96 | -4.44 | -2.96 | -4.44 | -1.80 | -2.07 |
| 2021 | -0.10 | 0.80 | -0.43 | 0.80 | -0.43 | -1.15 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 666% of the gross P&L (19% of the absolute contributions); top 10 names: 221%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.09% against 0.16%).
- Against the market: long side 0.96% a year (Sharpe 0.20), short side -0.76% (Sharpe -0.19; positive = its names lagged the market); long share 500%. Raw: long 7.33%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -723% | -1.16% | -0.42 | 0.23 |
| mid | 399% | 0.64% | 0.22 | 0.30 |
| high | 424% | 0.68% | 0.22 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.534% | 332.4% | 40 |
| ONNN@2004-01-02 | ON | -0.344% | -213.8% | 471 |
| HUM@2004-01-02 | HUM | -0.311% | -193.3% | 265 |
| CMN@2004-01-02 | CMD | 0.291% | 180.8% | 383 |
| FDO@2004-01-02 |  | 0.286% | 177.8% | 91 |
| WAL@2005-06-30 | WAL | 0.283% | 176.4% | 422 |
| NTLI@2004-01-02 | VMED | 0.234% | 145.5% | 79 |
| CASH@2005-01-12 | CASH | -0.216% | -134.5% | 153 |
| RRC@2004-01-02 | RRC | -0.204% | -127.1% | 186 |
| TSLA@2010-06-29 | TSLA | -0.198% | -123.4% | 203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-28 | FDO@2004-01-02 | FDO | 0.11786 | 24.9% | 2.9299% | 182.5% |  |
| 2013-02-05 | NTLI@2004-01-02 | VMED | 0.11078 | 17.9% | 1.9813% | 123.4% |  |
| 2021-01-26 | SPWRA@2008-09-30 | SPWR | 0.12412 | 13.9% | 1.7282% | 107.7% |  |
| 2021-11-01 | ONNN@2004-01-02 | ON | -0.11306 | 14.4% | -1.6275% | -101.4% |  |
| 2021-07-30 | DXCM@2005-04-14 | DXCM | -0.12369 | 13.0% | -1.6127% | -100.5% |  |
| 2021-01-27 | AMBA@2012-10-10 | AMBA | -0.20537 | -7.8% | 1.6001% | 99.7% |  |
| 2018-10-25 | BANR@2004-01-02 | BANR | 0.13531 | 11.3% | 1.5312% | 95.4% |  |
| 2020-07-10 | IBTX@2013-04-03 | IBTX | 0.29044 | 5.2% | 1.5001% | 93.5% |  |
| 2019-07-30 | CMN@2004-01-02 | CMD | 0.13650 | 10.9% | 1.4909% | 92.9% |  |
| 2021-02-24 | WAL@2005-06-30 | WAL | 0.32697 | 4.3% | 1.4154% | 88.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.17 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **74,363**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
