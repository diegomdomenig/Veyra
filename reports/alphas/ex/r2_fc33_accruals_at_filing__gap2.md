# r2_fc33_accruals_at_filing__gap2

The main where the 10-Q came 2 or more business days after the release (the accruals are new at the 10-Q); other names neutral; no position on sessions with fewer than 50 live names (FC33 f).

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 20% / -7% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.38 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.74 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.81 | 0.69 |
| residual Sharpe after momentum and reversal | 0.80 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.82 |
| rank IC x 100 | 0.19 | 0.19 |
| IC t-stat | 4.38 | 4.09 |
| P&L t-stat, gross, unsmoothed | 2.88 | 2.32 |
| Sharpe, gross, best-net half-life | 0.61 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.80** | -0.03 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.81 | 0.80 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.10 | -0.12 | 0.07 | -0.03 | -0.04 | -0.16 | -0.01 | -0.14 | -0.02 | 0.12 | 0.11 | 0.08 | 0.10 | -0.14 | 0.07 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.81 | -1.31% | 3.19% | 25.4% |
| 2 | -0.37 | 0.58 | -0.87% | 2.02% | 16.0% |
| 5 | -0.38 | 0.49 | -0.72% | 1.42% | 11.3% |
| 10 | -0.15 | 0.52 | -0.24% | 0.78% | 6.2% |
| 20 | 0.08 | 0.63 | 0.11% | 0.56% | 4.4% |
| 40 | 0.15 | 0.64 | 0.22% | 0.45% | 3.6% |
| 60 | 0.16 | 0.61 | 0.24% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.11 | 0.10 | 0.07 | 0.10 | 0.11 | 0.08 | 0.08 | 0.09 | 0.09 | 0.07 | 0.07 | 0.08 | 0.07 | 0.05 | 0.04 | 0.04 | 0.04 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.32 | -1.39 | 0.32 | -1.39 | 0.92 | 0.48 |
| 2013 | 0.12 | 1.90 | 0.22 | 1.90 | 0.22 | -0.42 | -1.04 |
| 2014 | 0.09 | -0.57 | -2.24 | -0.57 | -2.24 | -0.57 | -1.07 |
| 2015 | 0.23 | 1.84 | 0.40 | 1.84 | 0.40 | 1.45 | 0.90 |
| 2016 | 0.29 | 0.60 | -0.85 | 0.60 | -0.85 | 1.42 | 0.94 |
| 2017 | 0.27 | 0.39 | -1.00 | 0.39 | -1.00 | -0.89 | -1.38 |
| 2018 | 0.35 | 0.46 | -0.98 | 0.46 | -0.98 | 2.23 | 1.80 |
| 2019 | 0.34 | 1.96 | 0.59 | 1.96 | 0.59 | 1.25 | 0.78 |
| 2020 | 0.13 | 0.63 | -0.28 | 0.63 | -0.28 | -0.66 | -0.99 |
| 2021 | 0.01 | 0.76 | -0.24 | 0.76 | -0.24 | 1.64 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 35% of the gross P&L (20% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.19% against 2.10%).
- Against the market: long side 0.87% a year (Sharpe 0.32), short side 1.21% (Sharpe 0.45; positive = its names lagged the market); long share 42%. Raw: long 6.60%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.72% | 0.45 | 0.23 |
| mid | 25% | 0.52% | 0.30 | 0.24 |
| high | 41% | 0.86% | 0.49 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPLK@2012-04-19 | SPLK | -0.225% | -10.7% | 591 |
| PLCE@2004-01-02 | PLCE | -0.215% | -10.2% | 703 |
| PAY@2005-04-29 | PAY | 0.202% | 9.6% | 98 |
| EXPR@2010-05-13 | EXPR | -0.178% | -8.5% | 433 |
| GCO@2004-01-02 | GCO | -0.170% | -8.1% | 671 |
| JOYG@2004-01-02 | JOY | -0.155% | -7.4% | 385 |
| LTD@2004-01-02 | LB | 0.152% | 7.3% | 732 |
| DOMO@2018-06-29 | DOMO | 0.152% | 7.2% | 87 |
| ENTA@2013-03-21 | ENTA | 0.150% | 7.2% | 417 |
| MIK@2014-06-27 | MIK | 0.143% | 6.8% | 234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-26 | BLI@2004-01-02 | BIG | -0.03362 | 27.1% | -0.9129% | -4.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.01697 | 50.7% | -0.8605% | -4.1% |  |
| 2016-01-13 | ENTA@2013-03-21 | ENTA | -0.09222 | -8.4% | 0.7788% | 3.7% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.04915 | -15.5% | 0.7600% | 3.6% |  |
| 2020-04-17 | LE@2014-04-07 | LE | 0.03833 | 18.8% | 0.7223% | 3.5% |  |
| 2020-04-27 | LTD@2004-01-02 | LB | 0.06189 | 11.5% | 0.7143% | 3.4% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02485 | 27.1% | 0.6732% | 3.2% |  |
| 2019-01-04 | GME@2004-01-02 | GME | 0.03490 | 17.5% | 0.6108% | 2.9% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.02979 | 20.2% | -0.6025% | -2.9% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.01567 | 38.4% | 0.6015% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.20 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **80,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
