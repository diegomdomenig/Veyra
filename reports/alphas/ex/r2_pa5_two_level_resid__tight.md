# r2_pa5_two_level_resid__tight

PA5 only for stocks whose residual correlates with their cluster's above the day's median (PA94 tightness); flat otherwise.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.20 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 17% / -4% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 7.1% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.42% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.99 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.76 | 0.69 |
| residual Sharpe after momentum and reversal | 1.05 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 1.00 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.86 | -1.12 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.68 |
| Sharpe, gross, best-net half-life | 0.68 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **1.05** | -0.10 | 0.30 | 0.37 |
| unsmoothed (h0) | 0.76 | 0.33 | -0.02 | 0.37 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.27 | -0.04 | -0.08 | 0.04 | 0.15 | -0.63 | -0.20 | -0.20 | -0.25 | 0.27 | 0.33 | 0.19 | 0.22 | -0.12 | 0.53 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.26 | 0.76 | -6.55% | 7.82% | 62.1% |
| 2 | -1.21 | 1.04 | -2.43% | 4.26% | 33.8% |
| 5 | -0.44 | 1.20 | -0.87% | 2.99% | 23.7% |
| 10 | -0.10 | 1.15 | -0.20% | 2.18% | 17.3% |
| 20 | 0.02 | 0.94 | 0.03% | 1.56% | 12.3% |
| 40 | 0.05 | 0.73 | 0.11% | 1.10% | 8.7% |
| 60 | 0.11 | 0.68 | 0.21% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.02 | -0.03 | 0.00 | 0.01 | -0.02 | 0.01 | 0.04 | 0.00 | 0.08 | 0.04 | 0.07 | 0.07 | 0.07 | 0.01 | -0.03 | -0.09 | -0.13 | -0.15 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.34 | -0.94 | 1.52 | -4.91 | 1.77 | 1.11 |
| 2013 | 0.01 | 1.73 | -0.94 | 0.90 | -6.73 | 0.71 | -0.09 |
| 2014 | -0.03 | 0.80 | -1.34 | -0.04 | -5.55 | -0.57 | -1.41 |
| 2015 | -0.10 | -0.56 | -2.51 | 0.24 | -5.36 | -1.24 | -1.76 |
| 2016 | -0.35 | 2.39 | 0.51 | -0.27 | -5.42 | 2.84 | 2.25 |
| 2017 | -0.01 | 0.20 | -2.37 | -0.44 | -6.77 | -0.54 | -1.32 |
| 2018 | -0.02 | -0.12 | -2.12 | 0.93 | -4.33 | -0.54 | -1.12 |
| 2019 | -0.23 | 2.04 | -0.01 | 0.05 | -5.42 | 1.97 | 1.36 |
| 2020 | 0.06 | 2.08 | 1.28 | 2.00 | 0.19 | 1.73 | 1.37 |
| 2021 | -0.11 | 1.73 | 0.09 | 1.23 | -2.92 | -0.18 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 98% of the gross P&L (17% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.27% against 2.37%).
- Against the market: long side 1.34% a year (Sharpe 0.79), short side 1.03% (Sharpe 0.72; positive = its names lagged the market); long share 57%. Raw: long 9.22%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.54% | 0.59 | 0.25 |
| mid | 25% | 0.59% | 0.54 | 0.33 |
| high | 52% | 1.24% | 1.10 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.058% | -2.4% | 943 |
| UAUA@2006-02-02 | UAL | 0.053% | 2.2% | 2517 |
| X@2004-01-02 | X | -0.045% | -1.9% | 2517 |
| TDSC@2004-01-02 | DDD | -0.044% | -1.9% | 2328 |
| HA@2004-01-02 | HA | -0.043% | -1.8% | 2247 |
| PCR@2004-01-02 | TPC | 0.041% | 1.7% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.040% | 1.7% | 1638 |
| CRR@2004-01-02 | CRR | -0.040% | -1.7% | 1721 |
| TSLA@2010-06-29 | TSLA | -0.040% | -1.7% | 2486 |
| GLNG@2004-01-02 | GLNG | 0.040% | 1.7% | 2489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00185 | 170.8% | 0.3165% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 230.9% | 0.2788% | 1.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00364 | 74.6% | 0.2716% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00232 | 112.4% | -0.2608% | -1.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00401 | 53.0% | 0.2123% | 0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00236 | 83.0% | 0.1958% | 0.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00244 | 78.7% | -0.1917% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00150 | 124.5% | 0.1868% | 0.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00275 | 59.8% | 0.1646% | 0.7% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00250 | 64.9% | 0.1625% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 104% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.43% against 1.53%).
- Against the market: long side 0.81% a year (Sharpe 0.49), short side 0.72% (Sharpe 0.47; positive = its names lagged the market); long share 53%. Raw: long 8.69%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.33% | 0.36 | 0.24 |
| mid | 17% | 0.26% | 0.25 | 0.33 |
| high | 61% | 0.93% | 0.82 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.052% | 3.4% | 1330 |
| BTE@2006-03-27 | BTE | -0.046% | -3.0% | 885 |
| CLF@2004-01-02 | CLF | -0.044% | -2.9% | 2029 |
| MGNX@2013-10-10 | MGNX | 0.042% | 2.8% | 343 |
| URBN@2004-01-02 | URBN | -0.042% | -2.7% | 1766 |
| WLT@2004-01-02 | WLT | -0.041% | -2.7% | 626 |
| CCL@2004-01-02 | CCL | 0.041% | 2.7% | 2344 |
| BZH@2004-01-02 | BZH | 0.040% | 2.6% | 1977 |
| RUTH@2005-08-09 | RUTH | 0.040% | 2.6% | 649 |
| BAS@2005-12-09 | BAS | 0.039% | 2.5% | 1137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00164 | 230.9% | 0.3783% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00207 | 170.8% | 0.3537% | 2.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00235 | 108.3% | -0.2546% | -1.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00225 | 78.7% | -0.1771% | -1.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00198 | 84.4% | 0.1673% | 1.1% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00186 | -78.8% | 0.1466% | 1.0% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00232 | 59.8% | 0.1384% | 0.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00161 | 84.2% | 0.1352% | 0.9% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00203 | 66.0% | 0.1338% | 0.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00195 | 68.1% | -0.1330% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **5,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
