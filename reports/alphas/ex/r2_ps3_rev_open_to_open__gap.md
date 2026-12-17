# r2_ps3_rev_open_to_open__gap

Minus today's residual gap alone, z_on(t) = x_on(t)/sigma_on: does the gap revert or continue?.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.44 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.82 |
| annual return, net of 5 bps | -2.42% |
| daily turnover | 12.9% |
| cost-model cost a year | 4.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.50% / -0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.13 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.09 |
| residual Sharpe after momentum and reversal | 0.37 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.18 |
| rank IC x 100 | 0.40 | 0.46 |
| IC t-stat | 3.92 | 2.92 |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.33 |
| Sharpe, gross, best-net half-life | -0.18 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.37** | -0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.37 | -0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.17 | -0.15 | -0.01 | 0.03 | -0.06 | -0.70 | -0.13 | -0.37 | -0.19 | 0.26 | 0.33 | 0.27 | 0.17 | -0.30 | 0.59 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.44 | 0.40 | -15.88% | 16.49% | 130.9% |
| 2 | -4.13 | 0.19 | -9.28% | 9.45% | 75.0% |
| 5 | -2.76 | 0.02 | -6.36% | 6.15% | 48.8% |
| 10 | -1.89 | -0.03 | -4.59% | 4.27% | 33.9% |
| 20 | -1.28 | -0.08 | -3.38% | 2.91% | 23.1% |
| 40 | -0.93 | -0.15 | -2.67% | 2.00% | 15.8% |
| 60 | -0.82 | -0.18 | -2.42% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.08 | -0.01 | 0.05 | -0.16 | -0.12 | -0.18 | -0.05 | -0.06 | 0.01 | -0.11 | -0.10 | 0.11 | 0.06 | -0.29 | -0.11 | -0.19 | 0.04 | -0.00 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -1.09 | -14.67 | -1.09 | -14.67 | 0.91 | -0.18 |
| 2013 | 0.22 | -1.06 | -16.02 | -1.06 | -16.02 | -0.26 | -1.36 |
| 2014 | 0.78 | 0.47 | -11.38 | 0.47 | -11.38 | 0.37 | -0.55 |
| 2015 | 0.72 | 0.51 | -8.32 | 0.51 | -8.32 | -1.05 | -1.56 |
| 2016 | 0.62 | 1.44 | -6.50 | 1.44 | -6.50 | 1.47 | 0.71 |
| 2017 | 0.61 | 1.15 | -10.04 | 1.15 | -10.04 | -0.38 | -1.29 |
| 2018 | 0.26 | 0.80 | -10.03 | 0.80 | -10.03 | 1.98 | 0.89 |
| 2019 | 0.10 | 0.26 | -10.18 | 0.26 | -10.18 | 0.80 | -0.16 |
| 2020 | 0.70 | 0.39 | -3.67 | 0.39 | -3.67 | -1.11 | -1.46 |
| 2021 | 0.12 | 0.48 | -5.47 | 0.48 | -5.47 | -1.46 | -2.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -83% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.00% against 0.86%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side 0.72% (Sharpe 0.62; positive = its names lagged the market); long share 16%. Raw: long 8.00%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.02 | 0.34 |
| mid | 52% | 0.45% | 0.42 | 0.33 |
| high | 51% | 0.44% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.041% | -4.7% | 2244 |
| SSYS@2004-01-02 | SSYS | 0.032% | 3.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.032% | 3.7% | 669 |
| LE@2014-04-07 | LE | 0.031% | 3.6% | 1701 |
| DLPH@2011-11-17 |  | -0.030% | -3.4% | 1955 |
| OMER@2009-10-08 | OMER | -0.030% | -3.4% | 1742 |
| NVAX@2004-01-02 | NVAX | 0.028% | 3.2% | 984 |
| IMMU@2004-01-02 |  | 0.028% | 3.2% | 921 |
| DNJR@2018-03-20 | BTBT | 0.027% | 3.1% | 190 |
| SKX@2004-01-02 | SKX | -0.026% | -3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00175 | 134.8% | -0.2361% | -2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00221 | 95.2% | -0.2106% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2050% | -2.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00140 | 124.5% | 0.1744% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1690% | -2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00232 | 68.6% | -0.1591% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1537% | -1.8% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00235 | 59.8% | -0.1406% | -1.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00237 | 57.0% | 0.1351% | 1.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00044 | 281.1% | -0.1244% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.34 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
