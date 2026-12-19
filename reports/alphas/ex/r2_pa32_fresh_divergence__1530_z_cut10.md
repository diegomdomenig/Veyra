# r2_pa32_fresh_divergence__1530_z_cut10

__1530_z with the hard cut (gaps opened at most 10 sessions ago, unweighted).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 15% / -9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.31 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.06% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.55 |
| residual Sharpe after momentum and reversal | 0.46 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.60 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 0.67 | 0.38 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.58 |
| Sharpe, gross, best-net half-life | 0.24 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.46** | -0.25 | 0.52 | 0.62 |
| unsmoothed (h0) | 0.67 | 0.46 | -0.25 | 0.52 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.06 | -0.10 | 0.08 | 0.19 | -0.64 | -0.36 | -0.18 | -0.35 | 0.28 | 0.34 | 0.26 | 0.25 | -0.15 | 0.69 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.67 | -3.76% | 5.45% | 43.3% |
| 2 | -0.45 | 0.51 | -1.34% | 2.62% | 20.8% |
| 5 | -0.23 | 0.38 | -0.71% | 1.59% | 12.6% |
| 10 | -0.18 | 0.24 | -0.56% | 1.04% | 8.3% |
| 20 | -0.23 | 0.06 | -0.76% | 0.72% | 5.7% |
| 40 | -0.30 | -0.08 | -1.09% | 0.54% | 4.2% |
| 60 | -0.34 | -0.15 | -1.28% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.12 | -0.13 | -0.13 | -0.16 | -0.15 | -0.10 | -0.11 | -0.16 | -0.13 | -0.12 | -0.08 | -0.11 | -0.13 | -0.17 | -0.14 | -0.15 | -0.12 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.31 | -1.01 | 2.31 | -1.01 | 1.70 | 1.12 |
| 2013 | -0.13 | -0.33 | -4.44 | -0.33 | -4.44 | -0.38 | -1.14 |
| 2014 | 0.10 | 0.39 | -2.47 | 0.39 | -2.47 | -0.11 | -0.70 |
| 2015 | -0.29 | -0.88 | -3.58 | -0.88 | -3.58 | -1.48 | -2.00 |
| 2016 | 0.10 | 0.48 | -2.33 | 0.48 | -2.33 | 1.45 | 0.88 |
| 2017 | 0.10 | -0.05 | -3.23 | -0.05 | -3.23 | -0.08 | -0.63 |
| 2018 | -0.19 | 0.79 | -2.25 | 0.79 | -2.25 | -0.69 | -1.23 |
| 2019 | 0.15 | 0.54 | -2.18 | 0.54 | -2.18 | 0.90 | 0.42 |
| 2020 | 0.36 | 1.43 | 0.52 | 1.43 | 0.52 | 0.52 | 0.31 |
| 2021 | 0.13 | 1.20 | -0.52 | 1.20 | -0.52 | 0.33 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 69% of the gross P&L (15% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.01% against 1.92%).
- Against the market: long side 1.21% a year (Sharpe 0.78), short side 0.71% (Sharpe 0.45; positive = its names lagged the market); long share 63%. Raw: long 8.55%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.83% | 0.71 | 0.29 |
| mid | 27% | 0.52% | 0.45 | 0.29 |
| high | 29% | 0.56% | 0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.075% | -3.9% | 2008 |
| TDSC@2004-01-02 | DDD | -0.043% | -2.3% | 2145 |
| MGNX@2013-10-10 | MGNX | 0.040% | 2.1% | 1313 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.9% | 1734 |
| GHQ@2008-03-20 | IRDM | 0.036% | 1.9% | 2215 |
| MNTA@2004-06-22 | MNTA | -0.034% | -1.8% | 1960 |
| MU@2004-01-02 | MU | -0.031% | -1.6% | 2221 |
| HDI@2004-01-02 | HOG | 0.030% | 1.5% | 2243 |
| NVDA@2004-01-02 | NVDA | -0.029% | -1.5% | 2233 |
| COTY@2013-06-13 | COTY | -0.029% | -1.5% | 1501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2932% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00215 | 108.0% | 0.2321% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00171 | 134.8% | -0.2303% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2272% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00108 | 193.5% | -0.2093% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00180 | 112.4% | -0.2019% | -1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 130.4% | 0.1897% | 1.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00197 | 87.0% | 0.1717% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00168 | 92.7% | -0.1556% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00121 | 121.7% | 0.1478% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.06 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **74,335**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
