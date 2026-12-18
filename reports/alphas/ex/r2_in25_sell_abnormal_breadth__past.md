# r2_in25_sell_abnormal_breadth__past

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 63 from 63 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past quarter, not the season; at least eight); score -(NS - b) / sqrt(b + 1); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.31 / 1.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 11% / -11% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0010 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.71 |
| residual Sharpe after momentum and reversal | 1.31 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.75 |
| rank IC x 100 | -0.06 | -0.05 |
| IC t-stat | -0.88 | -0.72 |
| P&L t-stat, gross, unsmoothed | 2.24 | 2.33 |
| Sharpe, gross, best-net half-life | 0.69 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **1.31** | -0.20 | 0.01 | 0.50 |
| unsmoothed (h0) | 0.69 | 1.31 | -0.20 | 0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | -0.21 | 0.05 | 0.01 | 0.01 | -0.65 | -0.01 | -0.20 | -0.14 | 0.25 | 0.27 | 0.28 | 0.23 | -0.22 | 0.48 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.69 | -0.03% | 0.68% | 5.4% |
| 2 | -0.04 | 0.53 | -0.05% | 0.52% | 4.1% |
| 5 | -0.05 | 0.46 | -0.07% | 0.46% | 3.7% |
| 10 | -0.10 | 0.37 | -0.14% | 0.42% | 3.4% |
| 20 | -0.17 | 0.25 | -0.26% | 0.39% | 3.1% |
| 40 | -0.21 | 0.15 | -0.35% | 0.35% | 2.7% |
| 60 | -0.22 | 0.12 | -0.37% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.11 | -0.12 | -0.10 | -0.11 | -0.11 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.43 | -0.46 | 0.43 | -0.46 | 0.43 | -0.46 |
| 2013 | -0.15 | 0.37 | -0.73 | 0.37 | -0.73 | 0.37 | -0.73 |
| 2014 | -0.04 | 0.70 | -0.30 | 0.70 | -0.30 | 0.70 | -0.30 |
| 2015 | -0.30 | -0.26 | -0.96 | -0.26 | -0.96 | -0.26 | -0.96 |
| 2016 | 0.34 | 3.00 | 2.24 | 3.00 | 2.24 | 3.00 | 2.24 |
| 2017 | -0.17 | 0.81 | -0.04 | 0.81 | -0.04 | 0.81 | -0.04 |
| 2018 | -0.25 | 0.56 | -0.29 | 0.56 | -0.29 | 0.56 | -0.29 |
| 2019 | 0.24 | 1.93 | 1.16 | 1.93 | 1.16 | 1.93 | 1.16 |
| 2020 | -0.28 | -0.11 | -0.52 | -0.11 | -0.52 | -0.11 | -0.52 |
| 2021 | 0.08 | 0.63 | -0.09 | 0.63 | -0.09 | 0.63 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 93% of the gross P&L (11% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.96% against 0.90%).
- Against the market: long side 0.65% a year (Sharpe 0.77), short side 0.25% (Sharpe 0.28; positive = its names lagged the market); long share 72%. Raw: long 8.52%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.67% | 1.02 | 0.31 |
| mid | 35% | 0.31% | 0.46 | 0.33 |
| high | -9% | -0.08% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -5.5% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.036% | -4.0% | 819 |
| AVII@2004-01-02 | SRPT | -0.032% | -3.5% | 2328 |
| NVDA@2004-01-02 | NVDA | -0.030% | -3.3% | 2517 |
| GIII@2004-01-02 | GIII | 0.029% | 3.3% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.029% | -3.2% | 442 |
| RUBI@2014-04-02 | MGNI | -0.028% | -3.1% | 714 |
| OIS@2004-01-02 | OIS | 0.028% | 3.1% | 2075 |
| SGMS@2004-01-02 | SGMS | 0.026% | 2.8% | 2517 |
| IMAX@2004-01-02 | IMAX | 0.025% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00106 | 199.7% | -0.2113% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1953% | -2.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00133 | 103.9% | -0.1379% | -1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1340% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1264% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1087% | 1.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00114 | 92.6% | -0.1055% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00035 | 295.4% | -0.1046% | -1.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00154 | 65.2% | 0.1002% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00145 | 68.6% | -0.0994% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.12 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **52,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
