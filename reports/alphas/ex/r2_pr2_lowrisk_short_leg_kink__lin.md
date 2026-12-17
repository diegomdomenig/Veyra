# r2_pr2_lowrisk_short_leg_kink__lin

Control: minus the iv63 percentile, linear (no kink).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 104% / 14% / 32% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: -0.06.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | -0.05 |
| residual Sharpe after momentum and reversal | 0.74 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.03 |
| rank IC x 100 | 0.27 | 0.98 |
| IC t-stat | 2.75 | 3.72 |
| P&L t-stat, gross, unsmoothed | 2.21 | -0.15 |
| Sharpe, gross, best-net half-life | 0.62 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.26 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.74** | -0.11 | 0.07 | 0.09 |
| unsmoothed (h0) | 0.71 | 0.74 | -0.11 | 0.07 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.26 | -0.05 | -0.05 | -0.03 | -0.11 | -0.21 | 0.03 | -0.16 | -0.12 | 0.21 | 0.19 | 0.05 | 0.05 | -0.25 | 0.26 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.71 | -0.04% | 1.16% | 9.2% |
| 2 | 0.19 | 0.67 | 0.37% | 0.66% | 5.3% |
| 5 | 0.25 | 0.65 | 0.48% | 0.53% | 4.2% |
| 10 | 0.27 | 0.62 | 0.52% | 0.45% | 3.6% |
| 20 | 0.23 | 0.55 | 0.46% | 0.40% | 3.1% |
| 40 | 0.18 | 0.47 | 0.36% | 0.36% | 2.8% |
| 60 | 0.14 | 0.43 | 0.30% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.26 | 0.23 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 | 0.24 | 0.23 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.04 | -0.97 | -0.04 | -0.97 | 0.08 | -0.37 |
| 2013 | 0.17 | -0.56 | -1.57 | -0.56 | -1.57 | -0.83 | -1.36 |
| 2014 | 0.31 | 0.74 | -0.14 | 0.74 | -0.14 | 1.41 | 0.99 |
| 2015 | 0.56 | 1.35 | 0.50 | 1.35 | 0.50 | 1.68 | 1.25 |
| 2016 | 0.85 | 2.20 | 1.42 | 2.20 | 1.42 | 2.13 | 1.73 |
| 2017 | 0.13 | 1.13 | 0.20 | 1.13 | 0.20 | 1.08 | 0.63 |
| 2018 | 0.31 | 0.78 | -0.24 | 0.78 | -0.24 | -0.24 | -0.74 |
| 2019 | 0.29 | 1.50 | 0.84 | 1.50 | 0.84 | 1.12 | 0.79 |
| 2020 | -0.28 | -0.03 | -0.48 | -0.03 | -0.48 | -0.45 | -0.68 |
| 2021 | 0.18 | 0.71 | 0.07 | 0.71 | 0.07 | 1.11 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 104% of the gross P&L (14% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.07% against 1.37%).
- Against the market: long side 1.05% a year (Sharpe 0.82), short side 0.24% (Sharpe 0.26; positive = its names lagged the market); long share 81%. Raw: long 8.89%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.79% | 0.80 | 0.31 |
| mid | 35% | 0.48% | 0.44 | 0.34 |
| high | 7% | 0.10% | 0.10 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.102% | 7.5% | 2285 |
| AVII@2004-01-02 | SRPT | 0.102% | 7.4% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.094% | 6.9% | 985 |
| STRP@2013-08-01 |  | 0.056% | 4.1% | 519 |
| PBYI@2012-10-19 | PBYI | 0.046% | 3.3% | 1926 |
| TSLA@2010-06-29 | TSLA | -0.044% | -3.2% | 2517 |
| PCG@2004-01-02 | PCG | 0.043% | 3.1% | 2517 |
| CWEI@2004-01-02 |  | 0.037% | 2.7% | 1340 |
| MPWR@2004-11-19 | MPWR | 0.035% | 2.6% | 2517 |
| WTW@2004-01-02 | WW | -0.034% | -2.5% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00347 | 199.7% | 0.6922% | 5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4770% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00183 | 134.8% | 0.2467% | 1.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00294 | 74.6% | 0.2196% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00203 | 103.9% | 0.2114% | 1.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00261 | 74.6% | 0.1949% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00116 | 151.2% | 0.1751% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00184 | 95.2% | 0.1748% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00183 | 92.7% | 0.1699% | 1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00216 | 78.6% | 0.1696% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.27 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **1,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
