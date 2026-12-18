# r2_in25_sell_abnormal_breadth__exc

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); the excess side only: -max(NS - b, 0) / sqrt(b + 1) (variant c); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.14 / 1.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 12% / -32% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.62 |
| residual Sharpe after momentum and reversal | 1.14 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.54 |
| rank IC x 100 | 0.06 | -0.05 |
| IC t-stat | 0.74 | -0.72 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.97 |
| Sharpe, gross, best-net half-life | 0.40 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.08 |
| best-net half-life | 5 | 5 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **1.14** | -0.21 | 0.01 | 0.51 |
| unsmoothed (h0) | 0.54 | 1.14 | -0.21 | 0.01 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | -0.14 | -0.03 | 0.05 | 0.05 | -0.68 | -0.06 | -0.32 | -0.17 | 0.29 | 0.29 | 0.21 | 0.21 | -0.25 | 0.52 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.54 | -0.27% | 0.75% | 6.0% |
| 2 | -0.13 | 0.45 | -0.18% | 0.55% | 4.4% |
| 5 | -0.10 | 0.40 | -0.14% | 0.47% | 3.8% |
| 10 | -0.13 | 0.33 | -0.19% | 0.43% | 3.4% |
| 20 | -0.17 | 0.23 | -0.27% | 0.38% | 3.1% |
| 40 | -0.21 | 0.15 | -0.34% | 0.34% | 2.7% |
| 60 | -0.22 | 0.12 | -0.37% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.03 | 0.04 | 0.06 | 0.03 | 0.04 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.07 | 0.07 | 0.07 | 0.05 | 0.05 | 0.04 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.18 | 0.19 | 1.18 | 0.19 | 0.94 | 0.27 |
| 2013 | 0.21 | 1.53 | 0.31 | 1.53 | 0.31 | 1.47 | 0.66 |
| 2014 | 0.18 | 0.26 | -0.88 | 0.26 | -0.88 | 0.10 | -0.69 |
| 2015 | 0.04 | -0.59 | -1.37 | -0.59 | -1.37 | -0.84 | -1.37 |
| 2016 | -0.01 | 2.32 | 1.43 | 2.32 | 1.43 | 2.25 | 1.66 |
| 2017 | -0.06 | 1.00 | 0.11 | 1.00 | 0.11 | 0.50 | -0.11 |
| 2018 | -0.18 | 0.30 | -0.56 | 0.30 | -0.56 | 0.37 | -0.22 |
| 2019 | 0.66 | 2.32 | 1.57 | 2.32 | 1.57 | 1.87 | 1.37 |
| 2020 | 0.19 | -0.74 | -1.18 | -0.74 | -1.18 | -0.75 | -1.05 |
| 2021 | -0.59 | 0.08 | -0.60 | 0.08 | -0.60 | 0.11 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -7% of the gross P&L (12% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.65% against 0.73%).
- Against the market: long side 0.30% a year (Sharpe 0.41), short side 0.45% (Sharpe 0.30; positive = its names lagged the market); long share 40%. Raw: long 8.16%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | 0.83% | 1.30 | 0.31 |
| mid | 2% | 0.01% | 0.02 | 0.32 |
| high | -15% | -0.11% | -0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -8.1% | 2285 |
| NVTA@2015-02-12 | NVTA | -0.045% | -6.2% | 819 |
| OIS@2004-01-02 | OIS | 0.040% | 5.5% | 2075 |
| RUN@2015-08-05 | RUN | -0.040% | -5.4% | 1048 |
| FLGT@2016-09-29 | FLGT | -0.036% | -5.0% | 442 |
| SAM@2004-01-02 | SAM | -0.034% | -4.7% | 2517 |
| CDIS@2004-01-02 | HLX | 0.033% | 4.5% | 1968 |
| ARWR@2004-09-03 | ARWR | -0.032% | -4.3% | 1429 |
| NVDA@2004-01-02 | NVDA | -0.031% | -4.2% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.030% | -4.2% | 714 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2397% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00145 | 134.8% | -0.1955% | -2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00134 | 103.9% | -0.1394% | -1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00145 | 92.7% | -0.1347% | -1.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00145 | 86.9% | -0.1261% | -1.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00132 | 92.6% | -0.1227% | -1.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00136 | 85.2% | -0.1155% | -1.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00139 | -78.8% | 0.1099% | 1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00124 | -87.3% | 0.1084% | 1.5% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00152 | 68.6% | -0.1046% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.03 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **51,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
