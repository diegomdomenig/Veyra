# r2_fc1_growth_accel_sur__acc2_xsue

__acc2 minus its cross-sectional fit on the revenue SUE (held 60 sessions): two-quarter acceleration beyond the seasonal surprise.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.69 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.34 |
| residual Sharpe after momentum and reversal | 0.54 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.38 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.69 | 1.67 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.11 |
| Sharpe, gross, best-net half-life | 0.32 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.54** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.54 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.03 | -0.17 | -0.07 | 0.06 | -0.15 | 0.02 | 0.08 | -0.36 | 0.14 | 0.16 | 0.15 | 0.18 | 0.23 | -0.29 | 0.29 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.48 | -0.46% | 0.99% | 7.8% |
| 2 | -0.32 | 0.23 | -0.52% | 0.64% | 5.1% |
| 5 | -0.26 | 0.22 | -0.41% | 0.50% | 4.0% |
| 10 | -0.14 | 0.27 | -0.22% | 0.41% | 3.2% |
| 20 | -0.06 | 0.32 | -0.09% | 0.37% | 2.9% |
| 40 | -0.06 | 0.29 | -0.10% | 0.34% | 2.7% |
| 60 | -0.14 | 0.19 | -0.25% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 | 0.10 | 0.09 | 0.10 | 0.11 | 0.09 | 0.07 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.75 | 0.78 | 1.75 | 0.78 | 1.36 | 0.91 |
| 2013 | 0.44 | 1.44 | 0.21 | 1.44 | 0.21 | 1.49 | 0.96 |
| 2014 | 0.36 | 1.55 | 0.43 | 1.55 | 0.43 | 1.16 | 0.66 |
| 2015 | 0.38 | 1.49 | 0.45 | 1.49 | 0.45 | 0.19 | -0.27 |
| 2016 | 0.53 | 0.90 | 0.00 | 0.90 | 0.00 | 1.14 | 0.73 |
| 2017 | -0.04 | 0.93 | 0.07 | 0.93 | 0.07 | 0.47 | 0.09 |
| 2018 | -0.23 | -0.67 | -1.55 | -0.67 | -1.55 | -2.10 | -2.50 |
| 2019 | -0.08 | 0.56 | -0.32 | 0.56 | -0.32 | 0.36 | -0.06 |
| 2020 | -0.32 | -1.27 | -1.78 | -1.27 | -1.78 | -1.07 | -1.38 |
| 2021 | 0.20 | 0.81 | 0.26 | 0.81 | 0.26 | 1.24 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -19% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.79% against 0.77%).
- Against the market: long side 0.85% a year (Sharpe 0.75), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share 110%. Raw: long 8.71%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.18% | 0.21 | 0.32 |
| mid | 26% | 0.20% | 0.24 | 0.34 |
| high | 50% | 0.39% | 0.46 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.054% | 7.0% | 882 |
| SRNE@2013-10-25 | SRNE | 0.048% | 6.3% | 800 |
| CEMP@2012-02-03 | CEMP | -0.046% | -5.9% | 329 |
| OSTK@2004-01-02 | OSTK | 0.043% | 5.6% | 1839 |
| PTCT@2013-06-20 | PTCT | -0.042% | -5.5% | 1631 |
| ZONA@2004-01-02 | RPRX | 0.040% | 5.2% | 595 |
| NLNK@2011-11-11 | NLNK | 0.038% | 5.0% | 669 |
| MGNX@2013-10-10 | MGNX | 0.038% | 4.9% | 1568 |
| EXAS@2004-01-02 | EXAS | -0.035% | -4.5% | 1767 |
| XONE@2013-02-07 |  | -0.033% | -4.3% | 996 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00270 | 130.4% | 0.3516% | 4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3347% | 4.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00174 | 170.8% | 0.2977% | 3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2220% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00116 | 168.1% | -0.1954% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1915% | -2.5% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00258 | -62.8% | 0.1621% | 2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00135 | 112.2% | -0.1515% | -2.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00232 | 64.9% | 0.1508% | 2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00120 | 120.1% | -0.1437% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.14 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **12,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
