# r2_ps42_extreme_day_info_split__1530_ts_c35

__1530_ts with the low-info cut at 0.35.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 17% / 16% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.30 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.32% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.90 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.90 |
| residual Sharpe after momentum and reversal | 0.57 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.89 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.68 | 1.54 |
| P&L t-stat, gross, unsmoothed | 1.95 | 2.65 |
| Sharpe, gross, best-net half-life | 0.48 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.57** | -0.04 | 0.32 | 0.02 |
| unsmoothed (h0) | 0.67 | 0.57 | -0.04 | 0.32 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.15 | -0.00 | -0.07 | -0.00 | 0.17 | 0.04 | -0.18 | 0.08 | -0.03 | 0.01 | 0.07 | 0.11 | 0.11 | 0.01 | 0.12 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | 0.67 | -10.38% | 15.49% | 123.0% |
| 2 | -0.81 | 0.59 | -3.62% | 6.02% | 47.8% |
| 5 | -0.63 | 0.49 | -1.88% | 3.09% | 24.6% |
| 10 | -0.36 | 0.52 | -0.84% | 1.80% | 14.3% |
| 20 | -0.27 | 0.41 | -0.53% | 1.11% | 8.8% |
| 40 | -0.06 | 0.48 | -0.10% | 0.71% | 5.7% |
| 60 | -0.01 | 0.48 | -0.01% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.07 | 0.00 | 0.00 | -0.01 | 0.04 | 0.11 | 0.02 | -0.00 | -0.08 | 0.04 | 0.02 | -0.04 | -0.02 | 0.04 | 0.04 | 0.01 | 0.03 | -0.02 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.48 | -1.64 | 0.48 | -1.64 | 0.07 | -0.67 |
| 2013 | 0.10 | 2.05 | -1.06 | 2.05 | -1.06 | -0.75 | -1.55 |
| 2014 | -0.21 | -0.27 | -2.88 | -0.27 | -2.88 | -0.51 | -1.06 |
| 2015 | -0.00 | 1.70 | -0.34 | 1.70 | -0.34 | 1.19 | 0.62 |
| 2016 | 0.21 | 0.16 | -1.64 | 0.16 | -1.64 | 0.30 | -0.40 |
| 2017 | -0.07 | -0.94 | -3.16 | -0.94 | -3.16 | 0.77 | 0.20 |
| 2018 | 0.05 | -0.49 | -2.97 | -0.49 | -2.97 | 1.31 | 0.53 |
| 2019 | 0.09 | 1.31 | -0.74 | 1.31 | -0.74 | 0.50 | -0.11 |
| 2020 | 0.75 | 1.58 | 0.39 | 1.58 | 0.39 | 0.79 | 0.52 |
| 2021 | 0.20 | 0.88 | -0.44 | 0.88 | -0.44 | 0.87 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 46% of the gross P&L (17% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 4.98% against 5.33%).
- Against the market: long side 0.25% a year (Sharpe 0.04), short side 5.05% (Sharpe 0.90; positive = its names lagged the market); long share 5%. Raw: long 6.54%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 3.91% | 0.80 | 0.32 |
| mid | 22% | 1.20% | 0.26 | 0.31 |
| high | 4% | 0.23% | 0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.422% | 7.9% | 3 |
| ASPS@2009-08-10 | ASPS | 0.372% | 7.0% | 115 |
| ICPT@2012-10-11 | ICPT | 0.314% | 5.9% | 90 |
| EIDX@2018-06-20 | EIDX | -0.264% | -5.0% | 22 |
| REGI@2012-01-19 | REGI | 0.253% | 4.7% | 103 |
| LE@2014-04-07 | LE | 0.247% | 4.6% | 41 |
| UNA@2004-01-02 | IN | -0.240% | -4.5% | 24 |
| DPII@2004-01-02 | INFI | -0.237% | -4.4% | 50 |
| ACXM@2004-01-02 | RAMP | 0.230% | 4.3% | 126 |
| ESPR@2013-06-26 | ESPR | -0.219% | -4.1% | 92 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.06476 | 85.8% | 5.5582% | 10.4% |  |
| 2012-04-18 | UNA@2004-01-02 | IN | 0.09174 | -27.6% | -2.5277% | -4.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.04702 | 50.6% | 2.3781% | 4.5% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.05505 | 41.6% | -2.2891% | -4.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01544 | 134.8% | 2.0812% | 3.9% |  |
| 2020-05-08 | SERV@2014-06-26 | SERV | -0.10181 | 19.3% | -1.9619% | -3.7% |  |
| 2021-06-03 | BBBY@2004-01-02 | BBBY | 0.06863 | -27.8% | -1.9086% | -3.6% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.02990 | -63.6% | -1.9015% | -3.6% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.06739 | 26.9% | 1.8143% | 3.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.03409 | 48.3% | 1.6468% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.12 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **37,788**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
