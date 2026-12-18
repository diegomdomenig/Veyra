# r2_fc1_growth_accel_sur__acc2_xsue

__acc2 minus its cross-sectional fit on the revenue SUE (held 60 sessions): two-quarter acceleration beyond the seasonal surprise.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.27 |
| residual Sharpe after momentum and reversal | 0.45 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.31 |
| rank IC x 100 | 0.10 | 0.13 |
| IC t-stat | 1.23 | 1.32 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.88 |
| Sharpe, gross, best-net half-life | 0.23 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.29 |
| best-net half-life | 40 | 20 |
| style R² | 0.29 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.45** | 0.00 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.45 | 0.00 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.03 | -0.18 | -0.07 | 0.06 | -0.15 | 0.00 | 0.08 | -0.37 | 0.13 | 0.19 | 0.17 | 0.21 | 0.24 | -0.28 | 0.29 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.39 | -0.60% | 0.98% | 7.8% |
| 2 | -0.41 | 0.14 | -0.66% | 0.64% | 5.1% |
| 5 | -0.35 | 0.12 | -0.57% | 0.50% | 4.0% |
| 10 | -0.23 | 0.18 | -0.37% | 0.40% | 3.2% |
| 20 | -0.14 | 0.24 | -0.23% | 0.36% | 2.9% |
| 40 | -0.12 | 0.23 | -0.21% | 0.34% | 2.7% |
| 60 | -0.19 | 0.14 | -0.34% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.07 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.03 | 0.05 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.73 | 0.76 | 1.73 | 0.76 | 1.25 | 0.82 |
| 2013 | 0.44 | 1.43 | 0.21 | 1.43 | 0.21 | 1.58 | 1.08 |
| 2014 | 0.35 | 1.49 | 0.36 | 1.49 | 0.36 | 1.18 | 0.74 |
| 2015 | 0.01 | 0.42 | -0.65 | 0.42 | -0.65 | -0.55 | -0.99 |
| 2016 | 0.53 | 0.88 | -0.01 | 0.88 | -0.01 | 1.11 | 0.72 |
| 2017 | -0.04 | 0.92 | 0.07 | 0.92 | 0.07 | 0.41 | 0.05 |
| 2018 | -0.23 | -0.71 | -1.59 | -0.71 | -1.59 | -2.50 | -2.86 |
| 2019 | -0.08 | 0.56 | -0.32 | 0.56 | -0.32 | 0.06 | -0.34 |
| 2020 | -0.32 | -1.27 | -1.78 | -1.27 | -1.78 | -1.17 | -1.47 |
| 2021 | 0.20 | 0.81 | 0.25 | 0.81 | 0.25 | 1.61 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.65% against 0.63%).
- Against the market: long side 0.77% a year (Sharpe 0.68), short side -0.15% (Sharpe -0.11; positive = its names lagged the market); long share 123%. Raw: long 8.64%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.13% | 0.15 | 0.32 |
| mid | 29% | 0.18% | 0.21 | 0.34 |
| high | 51% | 0.32% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.054% | 8.6% | 882 |
| SRNE@2013-10-25 | SRNE | 0.048% | 7.7% | 800 |
| CEMP@2012-02-03 | CEMP | -0.046% | -7.3% | 329 |
| OSTK@2004-01-02 | OSTK | 0.043% | 6.8% | 1839 |
| PTCT@2013-06-20 | PTCT | -0.042% | -6.7% | 1631 |
| ZONA@2004-01-02 | RPRX | 0.040% | 6.4% | 595 |
| NLNK@2011-11-11 | NLNK | 0.038% | 6.1% | 669 |
| MGNX@2013-10-10 | MGNX | 0.038% | 6.0% | 1568 |
| EXAS@2004-01-02 | EXAS | -0.036% | -5.7% | 1714 |
| XONE@2013-02-07 |  | -0.033% | -5.3% | 996 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00270 | 130.4% | 0.3516% | 5.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3347% | 5.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00174 | 170.8% | 0.2977% | 4.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2220% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00116 | 168.1% | -0.1944% | -3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1915% | -3.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00258 | -62.8% | 0.1621% | 2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00135 | 112.2% | -0.1510% | -2.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00232 | 64.9% | 0.1508% | 2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00120 | 120.1% | -0.1437% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.12 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **56,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
