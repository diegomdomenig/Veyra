# r2_in25_sell_abnormal_breadth__seas1

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252 sessions before that the issuer's Form 4 history covers (at least two) (one year back only); score -(NS - b) / sqrt(b + 1); W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 297% / 13% / -50% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.55 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.29 |
| residual Sharpe after momentum and reversal | 0.60 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.27 |
| rank IC x 100 | -0.13 | -0.13 |
| IC t-stat | -2.55 | -2.35 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.95 |
| Sharpe, gross, best-net half-life | 0.02 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.36 |
| best-net half-life | 10 | 60 |
| style R² | 0.48 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.60** | -0.20 | 0.01 | 0.44 |
| unsmoothed (h0) | 0.22 | 0.60 | -0.20 | 0.01 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | -0.15 | 0.02 | 0.04 | 0.03 | -0.65 | -0.02 | -0.13 | -0.18 | 0.19 | 0.20 | 0.19 | 0.14 | -0.16 | 0.48 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.22 | -0.83% | 0.88% | 7.0% |
| 2 | -0.53 | 0.11 | -0.73% | 0.64% | 5.1% |
| 5 | -0.49 | 0.07 | -0.69% | 0.54% | 4.3% |
| 10 | -0.49 | 0.02 | -0.70% | 0.48% | 3.8% |
| 20 | -0.51 | -0.05 | -0.76% | 0.42% | 3.4% |
| 40 | -0.50 | -0.11 | -0.80% | 0.37% | 3.0% |
| 60 | -0.49 | -0.13 | -0.82% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.16 | -0.18 | -0.17 | -0.14 | -0.14 | -0.14 | -0.14 | -0.13 | -0.13 | -0.12 | -0.11 | -0.10 | -0.10 | -0.11 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.54 | -0.53 | 0.54 | -0.53 | -0.03 | -0.69 |
| 2013 | -0.08 | 0.17 | -1.09 | 0.17 | -1.09 | 0.35 | -0.39 |
| 2014 | 0.14 | 0.03 | -1.12 | 0.03 | -1.12 | -0.15 | -0.86 |
| 2015 | -0.43 | -1.56 | -2.47 | -1.56 | -2.47 | -1.55 | -2.10 |
| 2016 | -0.03 | 1.72 | 0.66 | 1.72 | 0.66 | 1.90 | 1.27 |
| 2017 | -0.26 | 1.09 | 0.21 | 1.09 | 0.21 | 0.08 | -0.50 |
| 2018 | -0.16 | 0.72 | -0.26 | 0.72 | -0.26 | 0.66 | 0.04 |
| 2019 | 0.21 | 2.02 | 1.06 | 2.02 | 1.06 | 1.63 | 1.05 |
| 2020 | -0.47 | -0.78 | -1.24 | -0.78 | -1.24 | -0.86 | -1.16 |
| 2021 | -0.19 | -0.05 | -0.84 | -0.05 | -0.84 | -0.32 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 297% of the gross P&L (13% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.27% against 0.30%).
- Against the market: long side 0.08% a year (Sharpe 0.09), short side 0.23% (Sharpe 0.23; positive = its names lagged the market); long share 25%. Raw: long 7.94%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.40% | 0.60 | 0.31 |
| mid | 53% | 0.16% | 0.21 | 0.33 |
| high | -86% | -0.26% | -0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -16.6% | 2285 |
| BLUE@2013-06-19 | BLUE | -0.040% | -13.3% | 1836 |
| NVDA@2004-01-02 | NVDA | -0.038% | -12.5% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.036% | 12.0% | 2006 |
| OIS@2004-01-02 | OIS | 0.032% | 10.6% | 2075 |
| SAM@2004-01-02 | SAM | -0.031% | -10.4% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.029% | -9.8% | 442 |
| MU@2004-01-02 | MU | -0.029% | -9.7% | 2517 |
| ZUMZ@2005-05-06 | ZUMZ | 0.029% | 9.5% | 2517 |
| SCSS@2004-01-02 | SNBR | -0.029% | -9.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2256% | -7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00144 | 134.8% | -0.1943% | -6.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1732% | 5.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1681% | 5.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1678% | 5.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00157 | 95.2% | -0.1495% | -5.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00141 | 103.9% | -0.1465% | -4.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00144 | 92.7% | -0.1339% | -4.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00197 | 65.2% | 0.1284% | 4.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00182 | 68.6% | -0.1249% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.13 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **52,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
