# r2_nw8_soft_news_reversal__ctrl_soft_long_hold21_vsall

Style control for the down leg: +1 on every SOFTONLY name, whatever its move, held 21, against every other name at 0 (is it the move or the soft coverage?).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 429% / 13% / 34% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.63 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.13 |
| residual Sharpe after momentum and reversal | 0.39 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.14 |
| rank IC x 100 | -0.22 | -0.02 |
| IC t-stat | -2.63 | -0.21 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.45 |
| Sharpe, gross, best-net half-life | 0.19 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.39** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.38 | 0.39 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.05 | 0.28 | -0.19 | 0.14 | 0.39 | 0.08 | 0.04 | 0.06 | -0.15 | -0.07 | -0.13 | -0.26 | -0.17 | 0.16 | 0.31 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.38 | -1.01% | 1.26% | 10.0% |
| 2 | -0.64 | 0.25 | -0.87% | 0.96% | 7.6% |
| 5 | -0.57 | 0.20 | -0.80% | 0.84% | 6.7% |
| 10 | -0.46 | 0.20 | -0.67% | 0.72% | 5.7% |
| 20 | -0.34 | 0.20 | -0.53% | 0.58% | 4.6% |
| 40 | -0.24 | 0.19 | -0.40% | 0.46% | 3.7% |
| 60 | -0.19 | 0.19 | -0.33% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.24 | -0.23 | -0.25 | -0.24 | -0.24 | -0.23 | -0.22 | -0.22 | -0.21 | -0.20 | -0.21 | -0.22 | -0.21 | -0.20 | -0.22 | -0.22 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.62 | -3.08 | -1.62 | -3.08 | -0.71 | -1.19 |
| 2013 | 0.36 | 3.12 | 1.50 | 3.12 | 1.50 | 3.70 | 3.18 |
| 2014 | -0.11 | 0.28 | -1.36 | 0.28 | -1.36 | -0.32 | -0.88 |
| 2015 | -0.03 | 0.69 | -0.76 | 0.69 | -0.76 | 0.60 | 0.13 |
| 2016 | 0.28 | -0.89 | -1.99 | -0.89 | -1.99 | -1.91 | -2.28 |
| 2017 | -0.70 | -1.16 | -2.63 | -1.16 | -2.63 | 0.40 | -0.08 |
| 2018 | -0.55 | -0.44 | -1.79 | -0.44 | -1.79 | -1.14 | -1.62 |
| 2019 | -0.41 | 0.26 | -0.79 | 0.26 | -0.79 | 0.86 | 0.47 |
| 2020 | -0.48 | 2.30 | 1.60 | 2.30 | 1.60 | 1.25 | 0.97 |
| 2021 | -0.39 | 0.19 | -0.69 | 0.19 | -0.69 | -0.38 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 429% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.44% against 0.50%).
- Against the market: long side 0.38% a year (Sharpe 0.27), short side 0.15% (Sharpe 0.16; positive = its names lagged the market); long share 72%. Raw: long 8.22%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.17% | 0.21 | 0.23 |
| mid | -61% | -0.31% | -0.27 | 0.33 |
| high | 127% | 0.63% | 0.72 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.055% | 11.0% | 2328 |
| AMD@2004-01-02 | AMD | 0.040% | 8.0% | 1532 |
| MGNX@2013-10-10 | MGNX | 0.039% | 7.7% | 1742 |
| NTNX@2016-09-30 | NTNX | 0.037% | 7.3% | 1070 |
| TSLA@2010-06-29 | TSLA | 0.036% | 7.2% | 2517 |
| CWH@2016-10-07 | CWH | 0.034% | 6.8% | 1070 |
| EROS@2013-11-13 | EROS | -0.034% | -6.8% | 963 |
| NKTR@2004-01-02 | NKTR | -0.034% | -6.7% | 2517 |
| TDSC@2004-01-02 | DDD | 0.033% | 6.5% | 2434 |
| INSM@2004-01-02 | INSM | -0.033% | -6.5% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00147 | 230.9% | 0.3403% | 6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00139 | 171.6% | 0.2379% | 4.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1835% | -3.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1644% | -3.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00176 | 92.6% | 0.1629% | 3.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00180 | 84.4% | 0.1522% | 3.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00174 | 86.9% | 0.1513% | 3.0% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00199 | 69.6% | 0.1386% | 2.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00177 | 76.2% | 0.1350% | 2.7% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.00202 | 65.4% | 0.1323% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.10 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **65,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
