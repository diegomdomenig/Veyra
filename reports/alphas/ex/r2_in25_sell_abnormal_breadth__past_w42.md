# r2_in25_sell_abnormal_breadth__past_w42

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending every 42 from 42 to 756 sessions before that the issuer's Form 4 history covers (at least two) (the firm's norm over every past window, at least two years of them); score -(NS - b) / sqrt(b + 1); W = 42 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 11% / -10% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.56 |
| residual Sharpe after momentum and reversal | 0.83 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.64 |
| rank IC x 100 | -0.02 | 0.03 |
| IC t-stat | -0.34 | 0.45 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.80 |
| Sharpe, gross, best-net half-life | 0.09 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.83** | -0.14 | 0.00 | 0.29 |
| unsmoothed (h0) | 0.50 | 0.83 | -0.14 | 0.00 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | -0.26 | 0.08 | 0.01 | -0.02 | -0.64 | 0.00 | -0.25 | -0.06 | 0.23 | 0.26 | 0.31 | 0.25 | -0.23 | 0.46 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.50 | -0.54% | 0.87% | 6.9% |
| 2 | -0.43 | 0.36 | -0.50% | 0.68% | 5.4% |
| 5 | -0.40 | 0.30 | -0.49% | 0.60% | 4.8% |
| 10 | -0.35 | 0.26 | -0.45% | 0.53% | 4.2% |
| 20 | -0.32 | 0.19 | -0.44% | 0.45% | 3.6% |
| 40 | -0.30 | 0.12 | -0.45% | 0.38% | 3.0% |
| 60 | -0.30 | 0.09 | -0.45% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.08 | -0.10 | -0.08 | -0.08 | -0.10 | -0.09 | -0.10 | -0.11 | -0.11 | -0.12 | -0.13 | -0.12 | -0.11 | -0.11 | -0.10 | -0.10 | -0.10 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.79 | -0.28 | 0.79 | -0.28 | -0.84 | -1.30 |
| 2013 | -0.11 | -0.41 | -1.74 | -0.41 | -1.74 | -0.39 | -0.90 |
| 2014 | 0.03 | 0.77 | -0.58 | 0.77 | -0.58 | 0.16 | -0.36 |
| 2015 | -0.14 | -0.01 | -0.97 | -0.01 | -0.97 | -1.07 | -1.42 |
| 2016 | 0.24 | 2.28 | 1.30 | 2.28 | 1.30 | 2.46 | 2.09 |
| 2017 | -0.16 | 0.18 | -0.95 | 0.18 | -0.95 | -0.42 | -0.89 |
| 2018 | -0.07 | 1.55 | 0.46 | 1.55 | 0.46 | 0.85 | 0.38 |
| 2019 | 0.32 | 2.11 | 1.08 | 2.11 | 1.08 | 0.79 | 0.36 |
| 2020 | -0.21 | -0.45 | -1.07 | -0.45 | -1.07 | -0.51 | -0.78 |
| 2021 | -0.07 | -0.73 | -1.66 | -0.73 | -1.66 | 0.19 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 91% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.66% against 0.58%).
- Against the market: long side 0.46% a year (Sharpe 0.57), short side 0.11% (Sharpe 0.14; positive = its names lagged the market); long share 81%. Raw: long 8.33%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.34% | 0.53 | 0.31 |
| mid | 64% | 0.37% | 0.56 | 0.32 |
| high | -22% | -0.13% | -0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -8.7% | 2285 |
| CD@2004-01-02 | CAR | 0.042% | 7.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.034% | -5.9% | 2328 |
| GIII@2004-01-02 | GIII | 0.031% | 5.4% | 2517 |
| AEL@2004-01-02 | AEL | 0.027% | 4.7% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.026% | -4.5% | 442 |
| RUN@2015-08-05 | RUN | -0.026% | -4.4% | 1069 |
| NVDA@2004-01-02 | NVDA | -0.025% | -4.4% | 2517 |
| MED@2004-01-02 | MED | 0.025% | 4.3% | 2517 |
| BAS@2005-12-09 | BAS | -0.025% | -4.3% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00102 | 199.7% | -0.2038% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00129 | 134.8% | -0.1740% | -3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00127 | 103.9% | -0.1325% | -2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1194% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1118% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00045 | 230.9% | -0.1040% | -1.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00104 | 92.6% | -0.0965% | -1.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00143 | 65.2% | 0.0929% | 1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00131 | 68.6% | -0.0901% | -1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00078 | 114.4% | 0.0890% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.05 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **54,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
