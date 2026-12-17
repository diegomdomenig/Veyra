# r2_pr17_predicted_jump_premium__annual_q12_neg

As __annual_q12_w14, double weight where the matched past events had a negative mean residual.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 1.05 |
| residual Sharpe after momentum and reversal | 1.04 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.95 |
| rank IC x 100 | 0.23 | 0.26 |
| IC t-stat | 2.42 | 2.90 |
| P&L t-stat, gross, unsmoothed | 3.22 | 3.03 |
| Sharpe, gross, best-net half-life | 0.45 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.04** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.08 | 1.04 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | -0.14 | 0.03 | 0.01 | 0.07 | -0.24 | -0.00 | -0.39 | 0.09 | 0.12 | 0.16 | 0.24 | 0.11 | -0.20 | 0.23 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 1.08 | -1.52% | 2.52% | 20.0% |
| 2 | -0.70 | 1.01 | -0.84% | 1.80% | 14.3% |
| 5 | -0.71 | 0.73 | -0.87% | 1.51% | 12.0% |
| 10 | -0.72 | 0.49 | -0.90% | 1.26% | 10.0% |
| 20 | -0.53 | 0.41 | -0.71% | 1.00% | 7.9% |
| 40 | -0.25 | 0.43 | -0.37% | 0.75% | 5.9% |
| 60 | -0.10 | 0.45 | -0.16% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.20 | 0.16 | 0.15 | 0.08 | -0.02 | -0.07 | -0.10 | -0.10 | -0.12 | -0.19 | -0.21 | -0.20 | -0.23 | -0.22 | -0.21 | -0.20 | -0.16 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 1.74 | -1.01 | 1.74 | -1.01 | -0.11 | -0.67 |
| 2013 | 0.01 | -0.86 | -4.39 | -0.86 | -4.39 | 1.09 | 0.35 |
| 2014 | 0.28 | 0.64 | -2.35 | 0.64 | -2.35 | 0.68 | -0.06 |
| 2015 | 0.44 | 0.39 | -2.15 | 0.39 | -2.15 | 0.32 | -0.23 |
| 2016 | 0.61 | 2.80 | 0.15 | 2.80 | 0.15 | 2.23 | 1.74 |
| 2017 | -0.02 | 0.52 | -2.11 | 0.52 | -2.11 | -0.56 | -1.18 |
| 2018 | 0.15 | 0.92 | -1.74 | 0.92 | -1.74 | -0.57 | -1.23 |
| 2019 | 0.29 | 1.93 | -0.62 | 1.93 | -0.62 | -0.69 | -1.33 |
| 2020 | 0.08 | 2.41 | 0.88 | 2.41 | 0.88 | -0.44 | -0.91 |
| 2021 | -0.06 | -0.50 | -2.61 | -0.50 | -2.61 | 1.99 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.07% against 1.25%).
- Against the market: long side 1.23% a year (Sharpe 1.16), short side 0.03% (Sharpe 0.05; positive = its names lagged the market); long share 97%. Raw: long 9.06%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.58% | 0.75 | 0.32 |
| mid | 34% | 0.43% | 0.60 | 0.33 |
| high | 20% | 0.24% | 0.39 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.055% | 4.4% | 1412 |
| GEB@2004-01-02 | INO | 0.037% | 2.9% | 1122 |
| PTCT@2013-06-20 | PTCT | -0.034% | -2.7% | 1643 |
| AL@2011-04-19 | AL | 0.032% | 2.5% | 2271 |
| GME@2004-01-02 | GME | 0.032% | 2.5% | 2285 |
| VSTO@2015-02-10 | VSTO | 0.031% | 2.5% | 1308 |
| CONN@2004-01-02 | CONN | 0.031% | 2.5% | 1970 |
| CIR@2004-01-02 | CIR | 0.030% | 2.4% | 2454 |
| SYNA@2004-01-02 | SYNA | 0.030% | 2.4% | 2517 |
| OPK@2007-06-13 | OPK | -0.029% | -2.3% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00207 | 193.5% | 0.4013% | 3.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00160 | 229.0% | 0.3663% | 2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00216 | 146.0% | 0.3148% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00120 | 199.7% | 0.2396% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00108 | 171.6% | 0.1854% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00118 | 134.8% | 0.1591% | 1.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00204 | 76.6% | 0.1563% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1490% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00130 | 112.2% | 0.1456% | 1.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00160 | 86.9% | 0.1393% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **4,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
