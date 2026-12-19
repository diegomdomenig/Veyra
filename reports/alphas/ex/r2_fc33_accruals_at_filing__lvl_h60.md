# r2_fc33_accruals_at_filing__lvl_h60

The unadjusted level -acc held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.83 |
| residual Sharpe after momentum and reversal | 0.87 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.86 |
| rank IC x 100 | 0.22 | 0.13 |
| IC t-stat | 3.40 | 1.69 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.58 |
| Sharpe, gross, best-net half-life | 0.75 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.87** | 0.07 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.90 | 0.87 | 0.07 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.06 | 0.22 | 0.01 | -0.03 | 0.08 | 0.22 | -0.05 | 0.08 | 0.02 | -0.24 | -0.22 | -0.27 | -0.24 | 0.18 | 0.19 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.90 | -0.00% | 1.05% | 8.4% |
| 2 | -0.17 | 0.51 | -0.25% | 0.74% | 5.9% |
| 5 | -0.15 | 0.43 | -0.22% | 0.59% | 4.7% |
| 10 | -0.03 | 0.48 | -0.04% | 0.51% | 4.0% |
| 20 | 0.17 | 0.61 | 0.26% | 0.45% | 3.5% |
| 40 | 0.35 | 0.75 | 0.58% | 0.40% | 3.1% |
| 60 | 0.39 | 0.75 | 0.67% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.14 | 0.12 | 0.10 | 0.11 | 0.11 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.11 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.25 | -0.77 | 0.25 | -0.77 | 0.33 | -0.13 |
| 2013 | 0.20 | 0.65 | -0.62 | 0.65 | -0.62 | -0.48 | -0.99 |
| 2014 | 0.45 | 1.35 | 0.32 | 1.35 | 0.32 | 0.60 | 0.20 |
| 2015 | 0.11 | -0.07 | -1.10 | -0.07 | -1.10 | -0.86 | -1.30 |
| 2016 | 0.17 | 1.76 | 0.70 | 1.76 | 0.70 | 1.36 | 0.98 |
| 2017 | 0.18 | 1.75 | 0.78 | 1.75 | 0.78 | 2.23 | 1.86 |
| 2018 | 0.69 | 2.45 | 1.54 | 2.45 | 1.54 | 2.77 | 2.44 |
| 2019 | -0.01 | -0.08 | -1.08 | -0.08 | -1.08 | -0.20 | -0.59 |
| 2020 | 0.17 | 0.79 | 0.19 | 0.79 | 0.19 | 0.46 | 0.20 |
| 2021 | 0.23 | 0.46 | -0.32 | 0.46 | -0.32 | 0.73 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 12% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.41% against 1.30%).
- Against the market: long side 1.25% a year (Sharpe 1.03), short side 0.06% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 9.11%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.60% | 0.76 | 0.34 |
| mid | 33% | 0.43% | 0.53 | 0.33 |
| high | 21% | 0.27% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.078% | -6.0% | 2087 |
| NFLX@2004-01-02 | NFLX | -0.044% | -3.4% | 2322 |
| MGNX@2013-10-10 | MGNX | -0.041% | -3.1% | 1569 |
| RDEN@2004-01-02 | RDEN | 0.038% | 2.9% | 1022 |
| ATRA@2014-10-16 | ATRA | 0.034% | 2.6% | 1416 |
| ANAC@2010-11-24 |  | 0.033% | 2.5% | 513 |
| OSTK@2004-01-02 | OSTK | -0.032% | -2.5% | 1890 |
| MU@2004-01-02 | MU | 0.031% | 2.4% | 2282 |
| FLGT@2016-09-29 | FLGT | -0.030% | -2.3% | 403 |
| PANW@2012-07-20 | PANW | 0.030% | 2.3% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00146 | 230.9% | -0.3375% | -2.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00301 | 103.9% | -0.3129% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3071% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00151 | 199.7% | -0.3024% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00195 | 130.4% | -0.2542% | -2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00144 | 171.6% | -0.2469% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1975% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00158 | 114.4% | 0.1806% | 1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00192 | 91.1% | -0.1752% | -1.3% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.00432 | 40.2% | -0.1739% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.23 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **81,881**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
