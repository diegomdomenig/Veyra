# r2_fc10_cash_vs_accrual_growth__gap01_h2_n50

__h2_n50 where the 10-Q came within a business day of the release (names outside at 0).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 15% / 22% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 2.70 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0161 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.88 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.87 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 1.06 | 0.36 |
| residual Sharpe after momentum and reversal | 1.07 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.92 |
| rank IC x 100 | 0.37 | 0.27 |
| IC t-stat | 3.11 | 2.16 |
| P&L t-stat, gross, unsmoothed | 2.88 | 1.16 |
| Sharpe, gross, best-net half-life | 0.82 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.07** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.06 | 1.07 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.00 | -0.04 | -0.02 | -0.08 | 0.10 | 0.08 | -0.02 | 0.01 | -0.03 | -0.04 | -0.04 | -0.03 | 0.07 | 0.04 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 1.06 | -0.78% | 3.55% | 28.2% |
| 2 | -0.21 | 0.87 | -0.38% | 1.90% | 15.1% |
| 5 | -0.09 | 0.83 | -0.17% | 1.59% | 12.6% |
| 10 | -0.32 | 0.53 | -0.62% | 1.51% | 12.0% |
| 20 | -0.34 | 0.36 | -0.75% | 1.33% | 10.5% |
| 40 | 0.49 | 0.82 | 1.04% | 0.46% | 3.7% |
| 60 | 0.47 | 0.79 | 1.05% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.11 | 0.22 | 0.10 | 0.11 | -0.10 | 0.02 | 0.08 | 0.02 | 0.07 | 0.08 | 0.08 | 0.13 | 0.04 | 0.01 | 0.12 | 0.22 | -0.02 | -0.13 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.37 | -1.50 | -0.37 | -1.50 | 0.55 | 0.28 |
| 2013 | 0.70 | 1.51 | -0.03 | 1.51 | -0.03 | 2.72 | 2.31 |
| 2014 | 0.23 | 1.09 | -1.12 | 1.09 | -1.12 | 1.12 | 0.76 |
| 2015 | 0.25 | 2.05 | 0.91 | 2.05 | 0.91 | -0.25 | -0.61 |
| 2016 | 0.96 | 2.64 | 1.60 | 2.64 | 1.60 | 0.34 | -0.04 |
| 2017 | 1.18 | 3.74 | 2.23 | 3.74 | 2.23 | 1.57 | 1.23 |
| 2018 | 0.33 | 0.62 | -1.05 | 0.62 | -1.05 | 1.84 | 1.50 |
| 2019 | -0.08 | -0.32 | -1.81 | -0.32 | -1.81 | 1.07 | 0.72 |
| 2020 | -0.43 | -0.41 | -1.58 | -0.41 | -1.58 | -1.71 | -2.01 |
| 2021 | 0.62 | 0.18 | -1.04 | 0.18 | -1.04 | 2.28 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 25% of the gross P&L (15% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.80% against 2.82%).
- Against the market: long side 2.35% a year (Sharpe 1.04), short side 0.48% (Sharpe 0.21; positive = its names lagged the market); long share 83%. Raw: long 2.71%, short 0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 2.56% | 1.48 | 0.06 |
| mid | -20% | -0.56% | -0.32 | 0.07 |
| high | 29% | 0.82% | 0.50 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXIM@2004-01-02 | MXIM | 0.263% | 9.3% | 26 |
| CLSK@2020-01-24 | CLSK | -0.238% | -8.4% | 4 |
| OYOG@2004-01-02 | GEOS | 0.175% | 6.2% | 21 |
| LPI@2011-12-15 | LPI | 0.163% | 5.8% | 39 |
| LNG@2004-01-02 | LNG | 0.152% | 5.4% | 70 |
| AVII@2004-01-02 | SRPT | -0.142% | -5.0% | 50 |
| ACXM@2004-01-02 | RAMP | -0.132% | -4.7% | 28 |
| ISIS@2004-01-02 | IONS | 0.127% | 4.5% | 52 |
| MGNX@2013-10-10 | MGNX | 0.125% | 4.4% | 50 |
| RDEN@2004-01-02 | RDEN | 0.124% | 4.4% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-28 | MXIM@2004-01-02 | MXIM | 0.25619 | 9.3% | 2.3720% | 8.4% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.08011 | 25.9% | -2.0722% | -7.4% |  |
| 2016-02-24 | LNG@2004-01-02 | LNG | 0.13920 | 10.2% | 1.4240% | 5.1% |  |
| 2016-02-22 | LPI@2011-12-15 | LPI | 0.08825 | 13.9% | 1.2269% | 4.4% |  |
| 2013-11-14 | AVII@2004-01-02 | SRPT | -0.09417 | 11.8% | -1.1104% | -3.9% |  |
| 2015-02-09 | OYOG@2004-01-02 | GEOS | -0.13507 | -7.3% | 0.9894% | 3.5% |  |
| 2015-02-25 | CIE@2009-12-16 | CIE | 0.19656 | 4.7% | 0.9147% | 3.2% |  |
| 2012-08-14 | HANS@2004-01-02 | MNST | -0.08950 | 10.0% | -0.8938% | -3.2% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.04637 | 18.4% | 0.8521% | 3.0% |  |
| 2014-08-14 | RGEN@2004-01-02 | RGEN | -0.14846 | -5.6% | 0.8260% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | -0.10 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **50,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
