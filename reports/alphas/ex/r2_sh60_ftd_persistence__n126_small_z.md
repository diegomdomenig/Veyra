# r2_sh60_ftd_persistence__n126_small_z

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 24% / -6% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.93 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 3.64% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 3.55% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 0.90 |
| residual Sharpe after momentum and reversal | 1.11 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.01 |
| rank IC x 100 | -0.03 | 0.24 |
| IC t-stat | -0.22 | 1.95 |
| P&L t-stat, gross, unsmoothed | 3.40 | 2.56 |
| Sharpe, gross, best-net half-life | 1.12 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 | 0.75 |
| best-net half-life | 20 | 20 |
| style R² | 0.35 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.11** | -0.04 | 0.07 | 0.00 |
| unsmoothed (h0) | 1.14 | 1.11 | -0.04 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.33 | -0.03 | 0.20 | -0.47 | -0.03 | -0.07 | 0.00 | 0.14 | 0.06 | 0.12 | 0.21 | 0.08 | -0.15 | 0.35 | 0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 1.14 | 3.44% | 1.13% | 8.9% |
| 2 | 0.86 | 1.12 | 3.55% | 0.86% | 6.8% |
| 5 | 0.90 | 1.13 | 3.64% | 0.69% | 5.5% |
| 10 | 0.92 | 1.13 | 3.66% | 0.57% | 4.5% |
| 20 | 0.93 | 1.12 | 3.64% | 0.48% | 3.8% |
| 40 | 0.91 | 1.09 | 3.52% | 0.44% | 3.5% |
| 60 | 0.92 | 1.09 | 3.52% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.05 | -0.03 | -0.02 | -0.00 | -0.04 | -0.01 | 0.01 | 0.01 | -0.02 | -0.04 | -0.05 | -0.05 | -0.06 | -0.06 | -0.04 | -0.06 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.18 | 2.75 | 3.18 | 2.75 | 2.89 | 2.67 |
| 2013 | 0.13 | 1.47 | 1.09 | 1.47 | 1.09 | 1.03 | 0.82 |
| 2014 | -0.31 | 2.45 | 2.02 | 2.45 | 2.02 | 2.19 | 1.97 |
| 2015 | -0.22 | 1.50 | 1.13 | 1.50 | 1.13 | 2.24 | 2.02 |
| 2016 | 0.93 | 2.34 | 1.97 | 2.34 | 1.97 | 2.15 | 1.94 |
| 2017 | -0.38 | -0.49 | -0.85 | -0.49 | -0.85 | -0.37 | -0.56 |
| 2018 | 0.05 | 1.27 | 0.88 | 1.27 | 0.88 | 0.98 | 0.76 |
| 2019 | -0.11 | 0.51 | 0.17 | 0.51 | 0.17 | 0.74 | 0.51 |
| 2020 | -0.42 | -0.46 | -0.72 | -0.46 | -0.72 | -0.46 | -0.63 |
| 2021 | -0.16 | 1.28 | 1.07 | 1.28 | 1.07 | 1.18 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: -24% of the gross P&L (24% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 4.91% against 4.82%).
- Against the market: long side 0.90% a year (Sharpe 0.32), short side 3.90% (Sharpe 0.88; positive = its names lagged the market); long share 19%. Raw: long 8.78%, short -3.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 4.46% | 1.05 | 0.65 |
| mid | 6% | 0.27% | 0.09 | 0.35 |
| high | 2% | 0.09% | 0.53 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USNA@2004-01-02 | USNA | -0.174% | -3.6% | 2501 |
| KERX@2004-01-02 | KERX | 0.163% | 3.4% | 695 |
| ZYNE@2015-08-05 | ZYNE | 0.157% | 3.3% | 621 |
| CVM@2004-01-02 | CVM | -0.154% | -3.2% | 587 |
| ITCI@2014-01-31 | ITCI | -0.146% | -3.0% | 1410 |
| EOLS@2018-02-08 | EOLS | 0.140% | 2.9% | 273 |
| ZGNX@2010-11-23 | ZGNX | -0.137% | -2.8% | 1335 |
| NBR@2004-01-02 | NBR | -0.135% | -2.8% | 331 |
| CWEI@2004-01-02 |  | -0.133% | -2.8% | 1181 |
| GTT@2013-06-17 | GTT | 0.130% | 2.7% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00944 | 193.5% | -1.8259% | -3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00796 | 172.2% | -1.3705% | -2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00514 | 168.1% | -0.8648% | -1.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01157 | 72.5% | -0.8395% | -1.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00969 | -78.8% | 0.7639% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00822 | -81.2% | 0.6673% | 1.4% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.01031 | 61.6% | -0.6353% | -1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00722 | -87.3% | 0.6304% | 1.3% | yes |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01046 | -59.5% | 0.6226% | 1.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00789 | 76.3% | -0.6022% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.20 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **72,865**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
