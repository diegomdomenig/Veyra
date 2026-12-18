# r2_fs29_cover_vs_bs_gap__inq_dec

Comparison leg: 1 where the count fell more than 0.3% inside the quarter (previous cover date to this period end), 0 for other filers in the 42-session hold.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.56 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.28 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 348% / 13% / 121% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.72 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.18 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.02 | -0.09 |
| residual Sharpe after momentum and reversal | 0.56 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.24 |
| rank IC x 100 | -0.21 | 0.13 |
| IC t-stat | -1.72 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.26 |
| Sharpe, gross, best-net half-life | 0.17 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.30 | **0.56** | -0.14 | -0.04 | 0.16 |
| unsmoothed (h0) | 0.02 | 0.21 | -0.14 | -0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.30 | 0.01 | 0.00 | -0.12 | -0.41 | 0.05 | -0.32 | -0.01 | 0.29 | 0.30 | 0.41 | 0.28 | -0.31 | 0.37 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.02 | -2.11% | 1.92% | 15.2% |
| 2 | -0.67 | 0.28 | -1.32% | 1.63% | 12.9% |
| 5 | -0.66 | 0.21 | -1.24% | 1.38% | 11.0% |
| 10 | -0.36 | 0.30 | -0.60% | 0.86% | 6.8% |
| 20 | -0.19 | 0.17 | -0.32% | 0.37% | 2.9% |
| 40 | -0.17 | 0.17 | -0.29% | 0.32% | 2.5% |
| 60 | -0.20 | 0.14 | -0.33% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.25 | -0.29 | -0.28 | -0.27 | -0.26 | -0.25 | -0.30 | -0.34 | -0.36 | -0.43 | -0.45 | -0.46 | -0.44 | -0.41 | -0.41 | -0.43 | -0.47 | -0.48 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 1.14 | 0.36 | 0.92 | -0.15 | 0.95 | 0.52 |
| 2013 | 0.32 | 1.17 | 0.24 | 1.24 | -0.04 | 1.57 | 1.10 |
| 2014 | -0.11 | 1.78 | 0.96 | 0.44 | -0.82 | 1.23 | 0.77 |
| 2015 | -0.78 | -0.86 | -1.52 | -0.59 | -1.74 | -0.38 | -0.73 |
| 2016 | 0.69 | 1.47 | 0.75 | 1.62 | 0.45 | 1.41 | 1.07 |
| 2017 | -0.47 | 0.67 | -0.07 | 1.15 | -0.10 | -0.36 | -0.71 |
| 2018 | -0.07 | -0.31 | -1.00 | 0.02 | -0.95 | -1.25 | -1.61 |
| 2019 | -0.65 | 0.24 | -0.44 | -0.51 | -1.59 | 0.46 | 0.13 |
| 2020 | -0.04 | -1.16 | -1.64 | -1.54 | -2.30 | -1.54 | -1.81 |
| 2021 | -0.92 | 0.56 | 0.01 | -0.82 | -1.71 | 1.24 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.30

- Top 1% of name-days: 348% of the gross P&L (13% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.46% against 0.51%).
- Against the market: long side 1.15% a year (Sharpe 0.67), short side -0.67% (Sharpe -0.61; positive = its names lagged the market); long share 238%. Raw: long 9.03%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.09% | 0.10 | 0.31 |
| mid | 90% | 0.46% | 0.47 | 0.34 |
| high | -7% | -0.04% | -0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MANH@2004-01-02 | MANH | 0.101% | 19.8% | 2389 |
| HUN@2005-02-11 | HUN | 0.089% | 17.5% | 2372 |
| PAYC@2014-04-15 | PAYC | 0.088% | 17.3% | 1623 |
| WOR@2004-01-02 | WOR | 0.084% | 16.5% | 1259 |
| VNE@2018-07-02 | VNE | 0.066% | 13.0% | 568 |
| PRFT@2004-01-02 | PRFT | 0.065% | 12.8% | 590 |
| WD@2010-12-15 | WD | 0.063% | 12.3% | 1497 |
| AAPL@2004-01-02 | AAPL | 0.060% | 11.9% | 2393 |
| TSLA@2010-06-29 | TSLA | -0.060% | -11.7% | 2374 |
| TER@2004-01-02 | TER | 0.058% | 11.4% | 2269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00692 | 72.9% | 0.5046% | 9.9% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | 0.00335 | 72.4% | 0.2424% | 4.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00365 | 58.7% | 0.2143% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00147 | 134.8% | -0.1987% | -3.9% |  |
| 2020-10-30 | ACHC@2011-11-01 | ACHC | 0.00841 | 23.0% | 0.1936% | 3.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00266 | -72.0% | -0.1912% | -3.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00178 | 103.9% | -0.1854% | -3.6% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.00328 | 56.4% | 0.1849% | 3.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00246 | 75.0% | 0.1843% | 3.6% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00313 | 52.3% | 0.1633% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 2706% of the gross P&L (17% of the absolute contributions); top 10 names: -144%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.21% against 0.05%).
- Against the market: long side 0.82% a year (Sharpe 0.36), short side -0.79% (Sharpe -0.45; positive = its names lagged the market); long share 3372%. Raw: long 8.70%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -206% | -0.11% | -0.09 | 0.30 |
| mid | 338% | 0.18% | 0.14 | 0.34 |
| high | -32% | -0.02% | -0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.185% | -352.2% | 1493 |
| FLEX@2004-01-02 | FLEX | 0.121% | 231.7% | 1677 |
| BLI@2004-01-02 | BIG | 0.109% | 207.1% | 1680 |
| CREE@2004-01-02 | WOLF | -0.104% | -198.8% | 1497 |
| MIK@2014-06-27 |  | -0.096% | -182.6% | 879 |
| WDC@2004-01-02 | WDC | -0.094% | -179.9% | 1634 |
| WOR@2004-01-02 | WOR | 0.088% | 167.8% | 879 |
| CTRN@2005-05-18 | CTRN | 0.087% | 166.6% | 1609 |
| VRA@2010-10-21 | VRA | -0.081% | -155.4% | 1018 |
| DBRN@2004-01-02 | ASNA | 0.079% | 151.3% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00833 | 134.8% | -1.1226% | -214.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00680 | 92.7% | -0.6301% | -120.3% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01506 | 40.2% | -0.6054% | -115.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00855 | 67.9% | -0.5806% | -110.9% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00744 | 72.9% | 0.5419% | 103.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00902 | 57.4% | -0.5179% | -98.9% |  |
| 2013-01-15 | EXPR@2010-05-13 | EXPR | 0.02043 | 23.8% | 0.4854% | 92.7% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.01044 | 45.4% | 0.4739% | 90.5% |  |
| 2021-01-27 | BLI@2004-01-02 | BIG | 0.02363 | 19.9% | 0.4694% | 89.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00746 | -60.0% | 0.4478% | 85.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.05 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **11,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
