# r2_pr46_lottery_x_cgo__ltail

xr(minus the mean worst 5% of 252 log returns) x xr(CGO): left tail.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -186% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.71 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | 0.11 |
| residual Sharpe after momentum and reversal | 0.49 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.76 |
| rank IC x 100 | 0.31 | 0.43 |
| IC t-stat | 3.94 | 4.52 |
| P&L t-stat, gross, unsmoothed | -0.02 | 0.30 |
| Sharpe, gross, best-net half-life | 0.57 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.49** | 0.33 | -0.03 | 0.51 |
| unsmoothed (h0) | -0.01 | 0.14 | 0.22 | -0.21 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.20 | -0.10 | 0.08 | -0.02 | -0.11 | 0.67 | 0.03 | 0.23 | 0.32 | -0.23 | -0.25 | -0.06 | -0.15 | 0.10 | 0.58 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.01 | -1.82% | 1.55% | 12.3% |
| 2 | -0.41 | 0.09 | -0.82% | 0.75% | 6.0% |
| 5 | -0.21 | 0.19 | -0.42% | 0.55% | 4.4% |
| 10 | -0.07 | 0.28 | -0.13% | 0.45% | 3.6% |
| 20 | 0.10 | 0.40 | 0.19% | 0.38% | 3.0% |
| 40 | 0.24 | 0.52 | 0.50% | 0.33% | 2.6% |
| 60 | 0.30 | 0.57 | 0.63% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.30 | 0.29 | 0.30 | 0.30 | 0.30 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.30 | 0.31 | 0.32 | 0.30 | 0.30 | 0.32 | 0.33 | 0.32 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.14 | -0.49 | -1.09 | -2.40 | -0.14 | -0.49 |
| 2013 | 0.56 | 1.31 | 0.96 | 2.29 | 1.02 | 1.31 | 0.96 |
| 2014 | 0.60 | 1.30 | 0.99 | 1.55 | 0.62 | 1.30 | 0.99 |
| 2015 | 0.33 | 0.83 | 0.62 | 0.30 | -0.41 | 0.83 | 0.62 |
| 2016 | 0.35 | -1.13 | -1.41 | -0.62 | -1.58 | -1.13 | -1.41 |
| 2017 | -0.05 | 0.57 | 0.24 | -0.61 | -1.73 | 0.57 | 0.24 |
| 2018 | -0.02 | 1.06 | 0.72 | -0.36 | -1.63 | 1.06 | 0.72 |
| 2019 | 0.34 | 0.64 | 0.34 | 0.10 | -0.93 | 0.64 | 0.34 |
| 2020 | 0.04 | 0.32 | 0.10 | -1.38 | -2.08 | 0.32 | 0.10 |
| 2021 | 0.85 | 1.27 | 1.04 | 0.50 | -0.20 | 1.27 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -186% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.19% against 1.20%).
- Against the market: long side 0.82% a year (Sharpe 0.66), short side 0.40% (Sharpe 0.35; positive = its names lagged the market); long share 67%. Raw: long 8.67%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.47% | -0.26 | 0.35 |
| mid | 109% | 1.30% | 1.01 | 0.33 |
| high | 30% | 0.36% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.057% | -4.8% | 1742 |
| ICPT@2012-10-11 | ICPT | 0.048% | 4.0% | 2014 |
| MRTX@2013-07-15 | MRTX | 0.042% | 3.5% | 1112 |
| PCYC@2004-01-02 |  | 0.041% | 3.4% | 857 |
| SDRL@2010-04-15 | SDRL | 0.040% | 3.4% | 1151 |
| AEGR@2010-10-22 | AEGR | 0.037% | 3.1% | 817 |
| HTI@2004-11-01 | HALO | -0.035% | -2.9% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.034% | 2.8% | 903 |
| SHOP@2015-05-21 | SHOP | 0.033% | 2.8% | 1407 |
| REGN@2004-01-02 | REGN | 0.031% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00165 | 281.1% | 0.4624% | 3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00159 | 230.9% | -0.3664% | -3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00141 | 199.7% | 0.2816% | 2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1714% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1707% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1603% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1588% | 1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00164 | 85.3% | 0.1400% | 1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00137 | 98.0% | 0.1343% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00121 | 110.5% | -0.1339% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 15743% of the gross P&L (12% of the absolute contributions); top 10 names: 463%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against -0.02%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share -206%. Raw: long 7.92%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2935% | -0.51% | -0.32 | 0.34 |
| mid | -1508% | 0.26% | 0.24 | 0.33 |
| high | -1327% | 0.23% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.042% | -246.5% | 2013 |
| INSM@2004-01-02 | INSM | -0.041% | 240.2% | 2054 |
| MGNX@2013-10-10 | MGNX | -0.039% | 227.9% | 1742 |
| TGI@2004-01-02 | TGI | -0.036% | 210.8% | 2517 |
| GLNG@2004-01-02 | GLNG | -0.034% | 198.7% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.034% | 194.5% | 2223 |
| SDRL@2010-04-15 | SDRL | 0.033% | -188.8% | 1151 |
| PCYC@2004-01-02 |  | 0.030% | -176.4% | 854 |
| GES@2004-01-02 | GES | -0.030% | 174.3% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.030% | -172.1% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00123 | 281.1% | 0.3450% | -200.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2199% | 127.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00109 | 199.7% | 0.2186% | -127.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00099 | 193.5% | 0.1921% | -111.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00060 | 295.4% | -0.1779% | 103.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1471% | 85.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1462% | 85.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00110 | 119.6% | -0.1314% | 76.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1291% | 75.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1282% | 74.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.38 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **27,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
