# r2_ps18_lowvol_move_rev__ctrl_bot

Plain control within the less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.08 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 17.0% |
| cost-model cost a year | 8.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.35% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.79 |
| residual Sharpe after momentum and reversal | 0.46 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.82 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 0.47 | 0.97 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.23 |
| Sharpe, gross, best-net half-life | 0.47 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.46** | -0.00 | 0.74 | 0.69 |
| unsmoothed (h0) | 0.91 | 0.46 | -0.00 | 0.74 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.03 | -0.11 | 0.05 | 0.22 | -0.38 | -0.53 | -0.10 | -0.31 | 0.18 | 0.29 | 0.18 | 0.20 | -0.05 | 0.56 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | 0.91 | -6.90% | 9.67% | 76.7% |
| 2 | -0.89 | 0.74 | -3.24% | 5.70% | 45.3% |
| 5 | -0.50 | 0.64 | -1.86% | 3.98% | 31.6% |
| 10 | -0.25 | 0.61 | -0.93% | 2.93% | 23.3% |
| 20 | -0.17 | 0.47 | -0.65% | 2.14% | 17.0% |
| 40 | -0.23 | 0.24 | -0.92% | 1.59% | 12.6% |
| 60 | -0.30 | 0.10 | -1.20% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.07 | -0.18 | -0.22 | -0.22 | -0.07 | -0.18 | -0.19 | -0.16 | 0.01 | 0.20 | 0.12 | 0.00 | -0.06 | -0.06 | -0.03 | -0.01 | 0.06 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 4.14 | -1.71 | 4.14 | -1.71 | 1.73 | 0.77 |
| 2013 | -0.02 | 0.98 | -5.47 | 0.98 | -5.47 | -1.16 | -2.36 |
| 2014 | 0.12 | -0.01 | -4.56 | -0.01 | -4.56 | -0.38 | -1.16 |
| 2015 | 0.15 | 0.74 | -3.33 | 0.74 | -3.33 | -0.79 | -1.45 |
| 2016 | -0.45 | -0.38 | -4.73 | -0.38 | -4.73 | 0.62 | -0.22 |
| 2017 | 0.18 | 0.49 | -3.98 | 0.49 | -3.98 | 0.70 | -0.22 |
| 2018 | 0.33 | 2.05 | -2.67 | 2.05 | -2.67 | 0.01 | -0.90 |
| 2019 | -0.68 | -1.15 | -5.71 | -1.15 | -5.71 | 1.43 | 0.56 |
| 2020 | 0.50 | 2.15 | 0.84 | 2.15 | 0.84 | 0.99 | 0.69 |
| 2021 | -0.18 | 0.30 | -2.32 | 0.30 | -2.32 | 0.99 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.00% against 3.01%).
- Against the market: long side 1.79% a year (Sharpe 0.72), short side 1.23% (Sharpe 0.54; positive = its names lagged the market); long share 59%. Raw: long 9.66%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.84% | 0.81 | 0.67 |
| mid | 39% | 1.18% | 0.73 | 0.33 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.056% | -1.9% | 297 |
| GCO@2004-01-02 | GCO | 0.049% | 1.6% | 2249 |
| INSM@2004-01-02 | INSM | 0.049% | 1.6% | 1991 |
| QSII@2004-01-02 | NXGN | 0.047% | 1.5% | 2322 |
| XONE@2013-02-07 |  | -0.046% | -1.5% | 1114 |
| KOP@2006-02-01 | KOP | 0.046% | 1.5% | 2517 |
| COKE@2004-01-02 | COKE | -0.046% | -1.5% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.045% | -1.5% | 901 |
| SPPI@2004-01-02 | SPPI | 0.043% | 1.4% | 1322 |
| BZH@2004-01-02 | BZH | 0.042% | 1.4% | 2135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00116 | 281.1% | -0.3267% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00166 | 193.5% | 0.3212% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3098% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00149 | 171.6% | 0.2565% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00177 | 145.0% | 0.2562% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00199 | 121.7% | 0.2415% | 0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00138 | 172.2% | 0.2384% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00180 | 119.6% | 0.2147% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00223 | 95.1% | -0.2115% | -0.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00261 | -72.0% | -0.1875% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.07 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **18,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
