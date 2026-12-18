# r2_in25_sell_abnormal_breadth__routine

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); score -(NS - b) / sqrt(b + 1), carried; W = 63 sessions, traded only in 2-digit SIC 28, 36, 38 and 73, where selling is routine (catalogue prediction).

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 11% / 4% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 29% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.36% / -1.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.53 |
| residual Sharpe after momentum and reversal | 0.68 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.53 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.59 | 0.25 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.70 |
| Sharpe, gross, best-net half-life | 0.32 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.16 |
| best-net half-life | 60 | 5 |
| style R² | 0.35 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.68** | -0.23 | 0.00 | 0.26 |
| unsmoothed (h0) | 0.39 | 0.68 | -0.23 | 0.00 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | -0.20 | -0.00 | 0.03 | -0.03 | -0.53 | 0.05 | -0.33 | -0.05 | 0.24 | 0.25 | 0.23 | 0.26 | -0.26 | 0.35 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.39 | -0.27% | 0.83% | 6.6% |
| 2 | -0.06 | 0.35 | -0.12% | 0.60% | 4.8% |
| 5 | -0.00 | 0.35 | -0.01% | 0.52% | 4.1% |
| 10 | 0.00 | 0.33 | 0.01% | 0.47% | 3.7% |
| 20 | -0.01 | 0.27 | -0.03% | 0.42% | 3.3% |
| 40 | 0.03 | 0.28 | 0.07% | 0.37% | 2.9% |
| 60 | 0.09 | 0.32 | 0.23% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.06 | -0.06 | -0.04 | -0.03 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.02 | -0.02 | -0.01 | -0.02 | -0.01 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.50 | -1.05 | -0.50 | -1.05 | -0.76 | -1.00 |
| 2013 | -0.05 | 0.61 | -0.04 | 0.61 | -0.04 | 1.10 | 0.78 |
| 2014 | 0.04 | 0.73 | 0.10 | 0.73 | 0.10 | 0.50 | 0.20 |
| 2015 | -0.19 | -1.19 | -1.66 | -1.19 | -1.66 | -1.13 | -1.33 |
| 2016 | 0.17 | 1.09 | 0.53 | 1.09 | 0.53 | 1.61 | 1.38 |
| 2017 | -0.11 | 0.11 | -0.49 | 0.11 | -0.49 | -0.97 | -1.21 |
| 2018 | -0.18 | 0.35 | -0.28 | 0.35 | -0.28 | 2.21 | 1.91 |
| 2019 | 0.19 | 2.53 | 1.95 | 2.53 | 1.95 | 1.69 | 1.42 |
| 2020 | -0.23 | -0.49 | -0.85 | -0.49 | -0.85 | -0.84 | -1.02 |
| 2021 | 0.11 | 1.51 | 1.01 | 1.51 | 1.01 | 1.29 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 80% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.80% against 0.81%).
- Against the market: long side 2.28% a year (Sharpe 0.82), short side -1.45% (Sharpe -0.41; positive = its names lagged the market); long share 276%. Raw: long 10.13%, short -9.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.52% | 0.45 | 0.32 |
| mid | 57% | 0.46% | 0.37 | 0.32 |
| high | -21% | -0.17% | -0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.108% | -13.4% | 2328 |
| NVDA@2004-01-02 | NVDA | -0.103% | -12.8% | 2517 |
| IMAX@2004-01-02 | IMAX | 0.064% | 8.0% | 2517 |
| LRW@2004-01-02 | TBI | 0.063% | 7.8% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.061% | 7.6% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.061% | -7.6% | 714 |
| IIVI@2004-01-02 | IIVI | 0.060% | 7.5% | 2517 |
| RTRX@2014-01-10 | TVTX | -0.059% | -7.3% | 1660 |
| NVAX@2004-01-02 | NVAX | 0.057% | 7.0% | 985 |
| REGI@2012-01-19 | REGI | 0.056% | 6.9% | 2098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00331 | 199.7% | -0.6616% | -8.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00340 | 87.7% | 0.2986% | 3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00236 | 120.1% | 0.2836% | 3.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00341 | -81.4% | -0.2777% | -3.5% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00291 | 92.8% | 0.2700% | 3.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00307 | -84.5% | -0.2594% | -3.2% | yes |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00452 | 54.5% | -0.2459% | -3.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00347 | 68.6% | -0.2379% | -3.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00222 | 106.0% | 0.2352% | 2.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00377 | 59.0% | -0.2221% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.01 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **52,978**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
