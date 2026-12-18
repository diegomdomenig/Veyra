# r2_pr2_lowrisk_short_leg_kink__lin

Control: minus the iv63 percentile, linear (no kink).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 14% / 28% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.14% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.05.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | -0.05 |
| residual Sharpe after momentum and reversal | 0.74 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.03 |
| rank IC x 100 | 0.28 | 0.99 |
| IC t-stat | 2.86 | 3.76 |
| P&L t-stat, gross, unsmoothed | 2.22 | -0.14 |
| Sharpe, gross, best-net half-life | 0.60 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | -0.16 |
| best-net half-life | 10 | 60 |
| style R² | 0.26 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.74** | -0.11 | 0.07 | 0.08 |
| unsmoothed (h0) | 0.72 | 0.74 | -0.11 | 0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.26 | -0.06 | -0.07 | -0.03 | -0.10 | -0.20 | 0.04 | -0.15 | -0.12 | 0.23 | 0.17 | 0.04 | 0.11 | -0.24 | 0.26 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.72 | -0.02% | 1.16% | 9.2% |
| 2 | 0.19 | 0.66 | 0.36% | 0.66% | 5.3% |
| 5 | 0.23 | 0.64 | 0.45% | 0.53% | 4.2% |
| 10 | 0.24 | 0.60 | 0.47% | 0.45% | 3.6% |
| 20 | 0.20 | 0.53 | 0.40% | 0.39% | 3.1% |
| 40 | 0.15 | 0.45 | 0.30% | 0.36% | 2.8% |
| 60 | 0.12 | 0.41 | 0.25% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.27 | 0.24 | 0.24 | 0.26 | 0.26 | 0.27 | 0.26 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.23 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.69 | -1.73 | -0.69 | -1.73 | -0.56 | -1.08 |
| 2013 | 0.14 | -0.46 | -1.44 | -0.46 | -1.44 | -0.61 | -1.12 |
| 2014 | 0.31 | 0.88 | 0.00 | 0.88 | 0.00 | 1.49 | 1.07 |
| 2015 | 0.55 | 1.41 | 0.58 | 1.41 | 0.58 | 1.71 | 1.29 |
| 2016 | 0.85 | 2.12 | 1.31 | 2.12 | 1.31 | 2.04 | 1.64 |
| 2017 | 0.19 | 1.38 | 0.45 | 1.38 | 0.45 | 1.28 | 0.83 |
| 2018 | 0.34 | 0.93 | -0.07 | 0.93 | -0.07 | -0.07 | -0.57 |
| 2019 | 0.29 | 1.35 | 0.69 | 1.35 | 0.69 | 0.91 | 0.58 |
| 2020 | -0.22 | 0.11 | -0.34 | 0.11 | -0.34 | -0.38 | -0.61 |
| 2021 | 0.19 | 0.69 | 0.06 | 0.69 | 0.06 | 1.01 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 97% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.11% against 1.38%).
- Against the market: long side 1.01% a year (Sharpe 0.81), short side 0.30% (Sharpe 0.32; positive = its names lagged the market); long share 77%. Raw: long 8.88%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.77% | 0.77 | 0.32 |
| mid | 35% | 0.48% | 0.44 | 0.34 |
| high | 10% | 0.13% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.102% | 7.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.093% | 6.8% | 985 |
| STRP@2013-08-01 |  | 0.055% | 4.0% | 519 |
| AVII@2004-01-02 | SRPT | 0.050% | 3.6% | 2282 |
| PBYI@2012-10-19 | PBYI | 0.050% | 3.6% | 1905 |
| TSLA@2010-06-29 | TSLA | -0.043% | -3.1% | 2517 |
| PCG@2004-01-02 | PCG | 0.043% | 3.1% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.036% | 2.6% | 2517 |
| CWEI@2004-01-02 |  | 0.035% | 2.6% | 1340 |
| WTW@2004-01-02 | WW | -0.034% | -2.4% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00167 | 295.4% | 0.4937% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2463% | 1.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00300 | 76.3% | 0.2289% | 1.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00292 | 74.6% | 0.2177% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00204 | 103.9% | 0.2124% | 1.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00266 | 74.6% | 0.1982% | 1.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00184 | 95.9% | 0.1769% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00181 | 95.2% | 0.1728% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00113 | 151.2% | 0.1715% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00183 | 92.7% | 0.1696% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.26 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **8,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
