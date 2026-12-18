# r2_xs18_ea_drift_news_silence__large_hold63

As __large, held flat 63 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.74 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 15% / 41% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0073 / 6.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.49 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.54 | 0.40 |
| residual Sharpe after momentum and reversal | 0.61 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.50 |
| rank IC x 100 | 0.33 | 0.31 |
| IC t-stat | 4.82 | 4.26 |
| P&L t-stat, gross, unsmoothed | 1.74 | 1.33 |
| Sharpe, gross, best-net half-life | 0.72 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.31 |
| best-net half-life | 40 | 20 |
| style R² | 0.60 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.72 | **0.61** | 0.40 | 0.02 | 0.52 |
| unsmoothed (h0) | 0.54 | 0.35 | 0.40 | 0.03 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.18 | 0.01 | -0.02 | 0.03 | 0.65 | -0.04 | 0.44 | 0.08 | -0.39 | -0.38 | -0.24 | -0.30 | 0.45 | 0.60 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.54 | 0.25% | 0.88% | 7.0% |
| 2 | 0.22 | 0.55 | 0.55% | 0.60% | 4.8% |
| 5 | 0.31 | 0.61 | 0.79% | 0.49% | 3.9% |
| 10 | 0.40 | 0.67 | 1.01% | 0.42% | 3.3% |
| 20 | 0.47 | 0.71 | 1.18% | 0.36% | 2.9% |
| 40 | 0.50 | 0.72 | 1.24% | 0.31% | 2.4% |
| 60 | 0.49 | 0.71 | 1.23% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.32 | 0.34 | 0.34 | 0.35 | 0.35 | 0.35 | 0.36 | 0.35 | 0.34 | 0.31 | 0.32 | 0.31 | 0.31 | 0.31 | 0.32 | 0.31 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.55 | 0.27 | 0.82 | 0.24 | 0.55 | 0.27 |
| 2013 | -0.05 | -1.60 | -1.99 | -0.87 | -1.70 | -1.60 | -1.99 |
| 2014 | 0.16 | 1.54 | 1.06 | 0.70 | -0.17 | 1.54 | 1.06 |
| 2015 | 0.77 | 2.05 | 1.80 | 1.96 | 1.50 | 2.05 | 1.80 |
| 2016 | 0.22 | -0.65 | -0.90 | -0.61 | -1.13 | -0.65 | -0.90 |
| 2017 | 0.61 | 2.07 | 1.76 | 2.44 | 1.77 | 2.07 | 1.76 |
| 2018 | 0.46 | 1.82 | 1.56 | 1.05 | 0.39 | 1.82 | 1.56 |
| 2019 | 0.25 | -0.11 | -0.34 | 0.17 | -0.25 | -0.11 | -0.34 |
| 2020 | -0.04 | 0.66 | 0.52 | -0.26 | -0.50 | 0.66 | 0.52 |
| 2021 | 0.64 | 1.30 | 1.11 | 1.47 | 1.05 | 1.30 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.72

- Top 1% of name-days: -22% of the gross P&L (15% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.83% against 1.80%).
- Against the market: long side 1.20% a year (Sharpe 0.45), short side 0.59% (Sharpe 0.31; positive = its names lagged the market); long share 67%. Raw: long 9.07%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.11% | 0.47 | 0.03 |
| mid | 32% | 0.57% | 0.60 | 0.32 |
| high | 63% | 1.12% | 0.53 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.091% | 5.1% | 2372 |
| NFLX@2004-01-02 | NFLX | 0.083% | 4.6% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.080% | 4.4% | 1784 |
| HUBS@2014-10-09 | HUBS | 0.076% | 4.2% | 975 |
| DXCM@2005-04-14 | DXCM | 0.075% | 4.2% | 1978 |
| ANET@2014-06-06 | ANET | 0.075% | 4.1% | 1610 |
| SQ@2015-11-19 | SQ | 0.072% | 4.0% | 1172 |
| EPAM@2012-02-08 | EPAM | 0.067% | 3.7% | 1674 |
| NOW@2012-06-29 | NOW | 0.065% | 3.6% | 2118 |
| IDXX@2004-01-02 | IDXX | 0.063% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00351 | 98.0% | 0.3437% | 1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00349 | 68.6% | -0.2393% | -1.3% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00537 | -42.9% | -0.2301% | -1.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00326 | -69.6% | 0.2271% | 1.3% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00533 | 38.8% | 0.2067% | 1.2% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00311 | 66.3% | 0.2065% | 1.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00231 | 87.0% | -0.2013% | -1.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00304 | 64.9% | 0.1974% | 1.1% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00563 | -32.0% | 0.1805% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00189 | 95.2% | -0.1795% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -63% of the gross P&L (15% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.40% against 1.38%).
- Against the market: long side 0.99% a year (Sharpe 0.34), short side 0.37% (Sharpe 0.18; positive = its names lagged the market); long share 73%. Raw: long 8.87%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.11 | 0.03 |
| mid | 47% | 0.64% | 0.65 | 0.32 |
| high | 51% | 0.71% | 0.34 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.085% | 6.2% | 286 |
| FTNT@2009-11-18 | FTNT | 0.080% | 5.8% | 2321 |
| NFLX@2004-01-02 | NFLX | 0.077% | 5.6% | 2454 |
| SQ@2015-11-19 | SQ | 0.074% | 5.4% | 1102 |
| TSLA@2010-06-29 | TSLA | 0.072% | 5.2% | 2358 |
| NOW@2012-06-29 | NOW | 0.071% | 5.2% | 2076 |
| DXCM@2005-04-14 | DXCM | 0.065% | 4.7% | 1806 |
| ULTI@2004-01-02 |  | 0.065% | 4.7% | 1681 |
| IDXX@2004-01-02 | IDXX | 0.062% | 4.5% | 2479 |
| HUBS@2014-10-09 | HUBS | 0.061% | 4.5% | 957 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00681 | 98.0% | 0.6671% | 4.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00351 | 108.3% | -0.3799% | -2.8% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00451 | -69.6% | 0.3141% | 2.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00432 | 66.3% | 0.2868% | 2.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00437 | 64.9% | 0.2837% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00248 | 112.2% | -0.2782% | -2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00336 | 68.6% | -0.2304% | -1.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00407 | 51.7% | -0.2104% | -1.5% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00547 | -32.6% | 0.1786% | 1.3% |  |
| 2021-12-07 | NVAX@2004-01-02 | NVAX | -0.00588 | 28.9% | -0.1700% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.30 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **28,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
