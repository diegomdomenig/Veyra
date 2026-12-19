# r2_fq89_believable_earnings_composite__xst_xr

__xst with each component ranked across the ex-financial universe (xrank).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 2.71 |
| IC t-stat (Newey-West, 10 lags) | 7.67 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 7.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.24 |
| residual Sharpe after momentum and reversal | 1.00 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.38 |
| rank IC x 100 | 0.71 | 0.96 |
| IC t-stat | 7.67 | 5.76 |
| P&L t-stat, gross, unsmoothed | 2.72 | 0.68 |
| Sharpe, gross, best-net half-life | 1.01 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **1.00** | 0.09 | -0.03 | 0.07 |
| unsmoothed (h0) | 1.01 | 1.00 | 0.09 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.23 | 0.08 | 0.05 | -0.23 | 0.20 | 0.08 | 0.21 | 0.15 | -0.09 | -0.25 | 0.19 | -0.20 | 0.10 | 0.31 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 1.01 | 1.04% | 0.34% | 2.7% |
| 2 | 0.58 | 0.92 | 0.94% | 0.29% | 2.3% |
| 5 | 0.54 | 0.87 | 0.87% | 0.28% | 2.2% |
| 10 | 0.51 | 0.83 | 0.82% | 0.27% | 2.1% |
| 20 | 0.50 | 0.82 | 0.80% | 0.26% | 2.1% |
| 40 | 0.52 | 0.85 | 0.82% | 0.26% | 2.0% |
| 60 | 0.55 | 0.87 | 0.86% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.69 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.65 | 0.64 | 0.64 | 0.63 | 0.63 | 0.63 | 0.63 | 0.63 | 0.64 | 0.63 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | -0.22 | -0.62 | -0.22 | -0.62 | -0.22 | -0.62 |
| 2013 | 0.13 | -1.00 | -1.46 | -1.00 | -1.46 | -1.00 | -1.46 |
| 2014 | 0.88 | 0.49 | 0.06 | 0.49 | 0.06 | 0.49 | 0.06 |
| 2015 | 1.09 | 3.44 | 3.05 | 3.44 | 3.05 | 3.44 | 3.05 |
| 2016 | 0.46 | 1.07 | 0.64 | 1.07 | 0.64 | 1.07 | 0.64 |
| 2017 | 0.87 | 0.71 | 0.28 | 0.71 | 0.28 | 0.71 | 0.28 |
| 2018 | 1.19 | 3.15 | 2.75 | 3.15 | 2.75 | 3.15 | 2.75 |
| 2019 | 0.36 | 0.16 | -0.25 | 0.16 | -0.25 | 0.16 | -0.25 |
| 2020 | 0.13 | -0.61 | -0.93 | -0.61 | -0.93 | -0.61 | -0.93 |
| 2021 | 1.48 | 2.69 | 2.42 | 2.69 | 2.42 | 2.69 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: -42% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.86% against 1.63%).
- Against the market: long side 0.97% a year (Sharpe 0.75), short side 0.64% (Sharpe 0.51; positive = its names lagged the market); long share 60%. Raw: long 8.84%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.95% | 1.13 | 0.32 |
| mid | 22% | 0.36% | 0.43 | 0.33 |
| high | 20% | 0.33% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.052% | 3.2% | 2465 |
| GME@2004-01-02 | GME | -0.051% | -3.1% | 2285 |
| NVDA@2004-01-02 | NVDA | 0.049% | 3.0% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.048% | 2.9% | 2468 |
| UBNT@2011-10-14 | UI | 0.046% | 2.8% | 2307 |
| SEDG@2015-03-26 | SEDG | 0.046% | 2.8% | 1449 |
| CVNA@2017-04-28 | CVNA | -0.046% | -2.8% | 903 |
| BCEI@2011-12-15 |  | 0.045% | 2.8% | 1590 |
| AMBA@2012-10-10 | AMBA | 0.045% | 2.8% | 2078 |
| USNA@2004-01-02 | USNA | 0.042% | 2.6% | 2466 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00122 | 171.6% | -0.2097% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1669% | -1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00166 | 99.8% | 0.1657% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1534% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00077 | 199.7% | -0.1531% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00124 | 112.4% | -0.1399% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00197 | 70.5% | 0.1388% | 0.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00198 | -69.2% | -0.1371% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1350% | -0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00144 | -89.9% | 0.1293% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.79 | 0.61 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **90,211**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
