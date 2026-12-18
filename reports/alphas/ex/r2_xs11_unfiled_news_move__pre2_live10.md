# r2_xs11_unfiled_news_move__pre2_live10

As __pre2, a session needs 10 live names (not 30).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.84 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.80 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 99% / 54% / 14% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 3.11% |
| daily turnover | 17.3% |
| cost-model cost a year | 9.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 4.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.82 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.82 |
| residual Sharpe after momentum and reversal | 0.84 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.78 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 1.11 | 2.26 |
| P&L t-stat, gross, unsmoothed | 2.09 | 2.66 |
| Sharpe, gross, best-net half-life | 0.83 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.55 |
| best-net half-life | 5 | 40 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.84** | -0.08 | 0.11 | 0.00 |
| unsmoothed (h0) | 0.65 | 0.62 | -0.07 | 0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | 0.05 | -0.05 | 0.04 | 0.02 | -0.06 | -0.04 | -0.04 | -0.04 | 0.06 | 0.07 | 0.04 | 0.04 | 0.01 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.65 | -0.20% | 6.04% | 47.9% |
| 2 | 0.41 | 0.86 | 3.38% | 3.39% | 26.9% |
| 5 | 0.47 | 0.83 | 3.11% | 2.17% | 17.3% |
| 10 | 0.39 | 0.70 | 2.09% | 1.45% | 11.5% |
| 20 | 0.25 | 0.53 | 1.03% | 0.94% | 7.4% |
| 40 | 0.22 | 0.48 | 0.79% | 0.65% | 5.2% |
| 60 | 0.22 | 0.46 | 0.74% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.10 | 0.09 | 0.12 | 0.05 | 0.08 | 0.10 | 0.07 | 0.07 | 0.02 | 0.05 | 0.08 | 0.03 | 0.05 | 0.06 | 0.10 | 0.03 | 0.04 | 0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.21 | -0.79 | -0.95 | -1.86 | -0.18 | -0.64 |
| 2013 | -0.21 | -1.10 | -1.78 | -1.31 | -2.34 | -0.59 | -1.15 |
| 2014 | 0.39 | 1.49 | 0.90 | 2.54 | 1.63 | 1.05 | 0.56 |
| 2015 | 0.22 | 1.07 | 0.52 | 1.82 | 1.01 | 0.97 | 0.51 |
| 2016 | 0.26 | 1.44 | 1.03 | 0.38 | -0.13 | 1.81 | 1.48 |
| 2017 | -0.12 | -0.73 | -1.25 | -1.82 | -2.67 | -0.10 | -0.50 |
| 2018 | 0.21 | 0.40 | 0.07 | 0.16 | -0.34 | 0.89 | 0.60 |
| 2019 | 0.02 | 2.60 | 2.20 | 2.37 | 1.80 | 2.04 | 1.73 |
| 2020 | -0.09 | 1.62 | 1.28 | 1.83 | 1.39 | 1.27 | 1.01 |
| 2021 | 0.01 | 0.86 | 0.45 | 0.96 | 0.28 | 0.18 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 99% of the gross P&L (54% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 6.30% against 7.02%).
- Against the market: long side 2.23% a year (Sharpe 0.34), short side 4.76% (Sharpe 0.74; positive = its names lagged the market); long share 32%. Raw: long 9.37%, short -2.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 3.44% | 0.79 | 0.16 |
| mid | -14% | -1.02% | -0.19 | 0.29 |
| high | 65% | 4.60% | 0.89 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.505% | 7.2% | 838 |
| RIMM@2004-01-02 | BB | -0.489% | -7.0% | 2304 |
| MDR@2004-01-02 | MDR | 0.482% | 6.9% | 51 |
| EBIX@2004-01-02 | EBIX | 0.433% | 6.2% | 1793 |
| PTLA@2013-05-22 | PTLA | -0.404% | -5.8% | 1167 |
| SSRI@2004-01-02 | SSRM | 0.375% | 5.3% | 600 |
| SNCR@2006-06-15 | SNCR | 0.366% | 5.2% | 482 |
| ALNY@2004-05-28 | ALNY | 0.365% | 5.2% | 2291 |
| RARE@2014-01-31 | RARE | -0.333% | -4.7% | 758 |
| DB@2004-01-02 | DB | -0.332% | -4.7% | 2429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.10029 | -41.8% | -4.1937% | -6.0% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07172 | 58.5% | 4.1935% | 6.0% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.06980 | 51.3% | 3.5797% | 5.1% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | -0.11557 | 28.7% | -3.3148% | -4.7% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.09076 | -35.3% | 3.2055% | 4.6% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | 0.13180 | -19.5% | -2.5662% | -3.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.05918 | 43.1% | 2.5487% | 3.6% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.05665 | -39.9% | 2.2596% | 3.2% |  |
| 2017-10-06 | SNCR@2006-06-15 | SNCR | 0.07031 | 32.0% | 2.2496% | 3.2% |  |
| 2021-04-30 | ARDX@2014-06-19 | ARDX | -0.16051 | -13.3% | 2.1325% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 5.50% against 6.05%).
- Against the market: long side 1.71% a year (Sharpe 0.23), short side 4.30% (Sharpe 0.61; positive = its names lagged the market); long share 28%. Raw: long 7.71%, short -1.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 2.74% | 0.57 | 0.15 |
| mid | -39% | -2.35% | -0.39 | 0.25 |
| high | 94% | 5.66% | 0.94 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.865% | -14.3% | 62 |
| TSRO@2012-06-28 | TSRO | 0.590% | 9.8% | 84 |
| SNCR@2006-06-15 | SNCR | 0.492% | 8.1% | 29 |
| AGIO@2013-07-24 | AGIO | 0.436% | 7.2% | 47 |
| SGMO@2004-01-02 | SGMO | 0.422% | 7.0% | 55 |
| EBIX@2004-01-02 | EBIX | 0.409% | 6.8% | 68 |
| ALNY@2004-05-28 | ALNY | 0.397% | 6.6% | 220 |
| DB@2004-01-02 | DB | -0.382% | -6.3% | 303 |
| ADXS@2013-10-17 | ADXS | 0.375% | 6.2% | 65 |
| SSRI@2004-01-02 | SSRM | 0.374% | 6.2% | 47 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-03-20 | ARNA@2004-01-02 | ARNA | -0.17649 | 28.7% | -5.0620% | -8.4% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.11652 | -41.8% | -4.8725% | -8.1% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.07679 | 58.5% | 4.4904% | 7.4% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.15065 | 26.3% | -3.9600% | -6.6% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | 0.18364 | -19.5% | -3.5754% | -5.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.06960 | 51.3% | 3.5692% | 5.9% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.07459 | 40.9% | 3.0472% | 5.0% |  |
| 2019-02-27 | TNDM@2013-11-14 | TNDM | 0.11489 | 25.2% | 2.8950% | 4.8% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.04691 | -59.5% | -2.7921% | -4.6% |  |
| 2016-06-07 | AVII@2004-01-02 | SRPT | -0.12142 | 22.6% | -2.7385% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.06 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **17,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
