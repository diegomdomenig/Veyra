# r2_sh60_ftd_persistence__n126_small_spike_z_ctrl

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; Control (the doubt test at the best form): raw = -(fm_126 - the median of fs over the 126 dates), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 21% / -16% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 2.76% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 2.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.69 |
| residual Sharpe after momentum and reversal | 0.91 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.80 |
| rank IC x 100 | 0.01 | 0.28 |
| IC t-stat | 0.11 | 2.24 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.00 |
| Sharpe, gross, best-net half-life | 0.91 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.55 |
| best-net half-life | 5 | 20 |
| style R² | 0.40 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.91** | -0.05 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.93 | 0.91 | -0.05 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.01 | -0.37 | -0.03 | 0.19 | -0.49 | -0.07 | -0.06 | -0.03 | 0.18 | 0.09 | 0.17 | 0.26 | 0.13 | -0.18 | 0.40 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 0.93 | 2.66% | 0.75% | 6.0% |
| 2 | 0.71 | 0.91 | 2.75% | 0.56% | 4.4% |
| 5 | 0.72 | 0.91 | 2.76% | 0.49% | 3.9% |
| 10 | 0.71 | 0.90 | 2.70% | 0.45% | 3.6% |
| 20 | 0.69 | 0.87 | 2.55% | 0.42% | 3.3% |
| 40 | 0.64 | 0.82 | 2.32% | 0.40% | 3.2% |
| 60 | 0.62 | 0.80 | 2.22% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | -0.00 | -0.00 | 0.00 | 0.01 | -0.01 | 0.00 | 0.02 | 0.03 | 0.03 | 0.02 | 0.00 | -0.00 | 0.01 | 0.02 | 0.01 | 0.01 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 3.20 | 2.88 | 3.20 | 2.88 | 3.21 | 2.98 |
| 2013 | 0.21 | 0.26 | -0.05 | 0.26 | -0.05 | 0.13 | -0.10 |
| 2014 | -0.29 | 1.84 | 1.50 | 1.84 | 1.50 | 1.84 | 1.59 |
| 2015 | -0.13 | 0.89 | 0.62 | 0.89 | 0.62 | 1.06 | 0.85 |
| 2016 | 0.95 | 2.57 | 2.31 | 2.57 | 2.31 | 2.52 | 2.31 |
| 2017 | -0.21 | 0.15 | -0.12 | 0.15 | -0.12 | -0.07 | -0.27 |
| 2018 | 0.11 | 1.10 | 0.80 | 1.10 | 0.80 | 1.09 | 0.86 |
| 2019 | -0.21 | 0.10 | -0.19 | 0.10 | -0.19 | 0.22 | -0.00 |
| 2020 | -0.50 | -0.81 | -1.02 | -0.81 | -1.02 | -0.93 | -1.10 |
| 2021 | -0.02 | 1.24 | 1.06 | 1.24 | 1.06 | 1.21 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -60% of the gross P&L (21% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.87% against 3.66%).
- Against the market: long side 0.90% a year (Sharpe 0.33), short side 2.75% (Sharpe 0.67; positive = its names lagged the market); long share 25%. Raw: long 8.78%, short -5.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 3.86% | 0.92 | 0.65 |
| mid | -6% | -0.24% | -0.07 | 0.35 |
| high | 1% | 0.04% | 0.41 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.213% | -5.8% | 495 |
| ALLK@2018-07-19 | ALLK | -0.161% | -4.4% | 485 |
| KERX@2004-01-02 | KERX | 0.134% | 3.6% | 695 |
| USNA@2004-01-02 | USNA | -0.131% | -3.6% | 2501 |
| CWEI@2004-01-02 |  | -0.129% | -3.5% | 1181 |
| EOLS@2018-02-08 | EOLS | 0.113% | 3.1% | 273 |
| PLT@2004-01-02 | POLY | -0.112% | -3.1% | 2470 |
| ZYNE@2015-08-05 | ZYNE | 0.107% | 2.9% | 621 |
| GKOS@2015-06-25 | GKOS | -0.105% | -2.9% | 1143 |
| SPWRA@2008-09-30 | SPWR | -0.104% | -2.8% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00648 | 171.6% | -1.1124% | -3.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00903 | 110.5% | -0.9975% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00605 | 151.2% | -0.9146% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00535 | 168.1% | -0.9001% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00535 | 130.0% | -0.6956% | -1.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00690 | 86.9% | -0.5997% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00245 | 230.9% | 0.5666% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00187 | 281.1% | 0.5247% | 1.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00711 | 72.5% | -0.5156% | -1.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00567 | 87.7% | -0.4970% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.18 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **73,075**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
