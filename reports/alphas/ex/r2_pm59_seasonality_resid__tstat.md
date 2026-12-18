# r2_pm59_seasonality_resid__tstat

Mean / sd of the enow window return across years 1-4 times sqrt(years), at least 3 (variant c).

Family PM, catalogue idea PM59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 14% / 7% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.58 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.25 |
| residual Sharpe after momentum and reversal | 0.25 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.28 |
| rank IC x 100 | 0.31 | 0.43 |
| IC t-stat | 3.65 | 3.97 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.78 |
| Sharpe, gross, best-net half-life | 0.08 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.25** | 0.12 | 0.01 | 0.10 |
| unsmoothed (h0) | 0.38 | 0.25 | 0.12 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.11 | 0.09 | -0.04 | -0.03 | 0.45 | -0.01 | 0.66 | -0.01 | -0.38 | -0.42 | -0.24 | -0.34 | 0.32 | 0.59 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.58 | 0.38 | -4.50% | 4.91% | 39.0% |
| 2 | -1.08 | 0.23 | -1.93% | 2.10% | 16.6% |
| 5 | -0.77 | 0.12 | -1.44% | 1.42% | 11.3% |
| 10 | -0.66 | 0.01 | -1.30% | 1.08% | 8.5% |
| 20 | -0.53 | -0.03 | -1.13% | 0.82% | 6.5% |
| 40 | -0.35 | 0.03 | -0.81% | 0.64% | 5.1% |
| 60 | -0.25 | 0.08 | -0.60% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.23 | 0.21 | 0.13 | 0.08 | 0.11 | 0.07 | 0.06 | 0.05 | 0.02 | 0.02 | 0.02 | 0.00 | -0.01 | -0.04 | -0.10 | -0.08 | -0.13 | -0.15 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.96 | -1.24 | 2.96 | -1.24 | 0.22 | -0.28 |
| 2013 | 0.40 | 1.45 | -2.81 | 1.45 | -2.81 | -1.08 | -1.67 |
| 2014 | 0.26 | 0.36 | -3.46 | 0.36 | -3.46 | 0.34 | -0.17 |
| 2015 | 1.00 | 3.51 | 0.07 | 3.51 | 0.07 | 2.16 | 1.76 |
| 2016 | 0.43 | -0.29 | -2.89 | -0.29 | -2.89 | -1.84 | -2.10 |
| 2017 | 1.28 | 3.55 | 0.00 | 3.55 | 0.00 | 0.64 | 0.16 |
| 2018 | -0.01 | -0.03 | -3.53 | -0.03 | -3.53 | -1.23 | -1.64 |
| 2019 | -0.50 | -1.87 | -4.94 | -1.87 | -4.94 | -0.05 | -0.37 |
| 2020 | -0.08 | -0.87 | -2.99 | -0.87 | -2.99 | 1.45 | 1.19 |
| 2021 | -0.28 | -1.45 | -3.61 | -1.45 | -3.61 | 0.08 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -70% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.68% against 0.66%).
- Against the market: long side 0.39% a year (Sharpe 0.41), short side 0.26% (Sharpe 0.24; positive = its names lagged the market); long share 60%. Raw: long 8.26%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.39% | 0.40 | 0.33 |
| mid | 36% | 0.24% | 0.25 | 0.33 |
| high | 5% | 0.03% | 0.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.065% | -9.8% | 2285 |
| AIMT@2015-08-06 |  | 0.042% | 6.3% | 568 |
| DXCM@2005-04-14 | DXCM | 0.039% | 5.9% | 2517 |
| AMC@2013-12-18 | AMC | -0.037% | -5.7% | 1061 |
| STRP@2013-08-01 |  | 0.036% | 5.4% | 401 |
| LEAP@2005-06-29 |  | -0.032% | -4.9% | 564 |
| PVH@2004-01-02 | PVH | -0.032% | -4.8% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.032% | 4.8% | 832 |
| TRUP@2014-07-18 | TRUP | 0.031% | 4.7% | 946 |
| FLGT@2016-09-29 | FLGT | 0.031% | 4.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00178 | 171.6% | 0.3060% | 4.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00227 | 112.4% | -0.2556% | -3.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00226 | 106.0% | 0.2399% | 3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00202 | 98.0% | -0.1978% | -3.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00209 | 92.4% | 0.1927% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00119 | 145.0% | -0.1721% | -2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1657% | 2.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00170 | 95.2% | -0.1623% | -2.5% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | -0.00240 | -65.9% | 0.1581% | 2.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00169 | -89.9% | 0.1515% | 2.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.30 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **44,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
