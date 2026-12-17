# r2_pm2_resid_mom_pca__common_xraw

PCA factor part 12-1 with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 15% / 1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.84% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.36 |
| residual Sharpe after momentum and reversal | 0.36 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.42 |
| rank IC x 100 | 0.06 | 0.33 |
| IC t-stat | 0.57 | 2.20 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.17 |
| Sharpe, gross, best-net half-life | 0.39 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.15 |
| best-net half-life | 10 | 5 |
| style R² | 0.07 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.36** | 0.05 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.36 | 0.05 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.21 | 0.09 | -0.01 | -0.08 | 0.03 | 0.06 | 0.08 | 0.08 | -0.04 | -0.04 | -0.00 | 0.05 | -0.02 | 0.07 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.40 | -0.36% | 1.16% | 9.2% |
| 2 | 0.08 | 0.39 | 0.20% | 0.57% | 4.5% |
| 5 | 0.14 | 0.40 | 0.36% | 0.43% | 3.4% |
| 10 | 0.15 | 0.39 | 0.38% | 0.37% | 2.9% |
| 20 | 0.13 | 0.35 | 0.32% | 0.33% | 2.6% |
| 40 | 0.10 | 0.33 | 0.26% | 0.31% | 2.5% |
| 60 | 0.09 | 0.32 | 0.23% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.07 | 0.07 | 0.08 | 0.09 | 0.09 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.09 | 0.10 | 0.12 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.08 | -0.63 | 0.08 | -0.63 | 0.29 | -0.00 |
| 2013 | 0.23 | 0.54 | -0.19 | 0.54 | -0.19 | 0.68 | 0.35 |
| 2014 | -0.02 | 0.23 | -0.52 | 0.23 | -0.52 | 0.02 | -0.31 |
| 2015 | 0.39 | 2.07 | 1.43 | 2.07 | 1.43 | 2.26 | 1.97 |
| 2016 | 0.32 | 1.47 | 0.92 | 1.47 | 0.92 | 1.35 | 1.10 |
| 2017 | -0.47 | -0.73 | -1.41 | -0.73 | -1.41 | -0.79 | -1.08 |
| 2018 | -0.43 | -0.88 | -1.86 | -0.88 | -1.86 | -0.65 | -1.04 |
| 2019 | 0.72 | 1.63 | 0.84 | 1.63 | 0.84 | 1.43 | 1.09 |
| 2020 | 0.31 | 1.37 | 1.06 | 1.37 | 1.06 | 1.16 | 0.99 |
| 2021 | -0.60 | -1.07 | -1.40 | -1.07 | -1.40 | -0.98 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 127% of the gross P&L (15% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.09% against 1.05%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side 0.82% (Sharpe 0.49; positive = its names lagged the market); long share 20%. Raw: long 8.05%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.47% | 0.39 | 0.35 |
| mid | 13% | 0.14% | 0.12 | 0.33 |
| high | 42% | 0.44% | 0.38 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.046% | 4.4% | 2517 |
| IACI@2004-01-02 | IAC | 0.044% | 4.2% | 2495 |
| PBYI@2012-10-19 | PBYI | -0.044% | -4.2% | 1839 |
| FLGT@2016-09-29 | FLGT | 0.043% | 4.1% | 442 |
| OMI@2004-01-02 | OMI | -0.043% | -4.1% | 2367 |
| GMCR@2004-01-02 |  | -0.041% | -3.9% | 1068 |
| OSTK@2004-01-02 | OSTK | 0.039% | 3.7% | 2181 |
| PTCT@2013-06-20 | PTCT | -0.039% | -3.7% | 1734 |
| AVII@2004-01-02 | SRPT | -0.038% | -3.6% | 2328 |
| ANGI@2011-11-17 | ANGI | 0.037% | 3.5% | 1901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00149 | 171.6% | 0.2564% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2521% | -2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00144 | 168.1% | 0.2425% | 2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00160 | 140.1% | -0.2237% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00155 | 130.0% | 0.2012% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00129 | 145.0% | -0.1865% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1846% | 1.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00317 | 50.7% | -0.1609% | -1.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00226 | 66.2% | -0.1499% | -1.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00202 | 72.9% | 0.1469% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.03 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **3,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
