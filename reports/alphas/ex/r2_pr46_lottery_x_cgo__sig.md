# r2_pr46_lottery_x_cgo__sig

xr(sigma_252) x xr(CGO): total volatility in place of Lot.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -188% / 13% / 11% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.72 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.16 |
| residual Sharpe after momentum and reversal | 0.54 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.78 |
| rank IC x 100 | 0.37 | 0.46 |
| IC t-stat | 4.56 | 4.80 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.46 |
| Sharpe, gross, best-net half-life | 0.62 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.59 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.54** | 0.33 | -0.03 | 0.50 |
| unsmoothed (h0) | 0.09 | 0.25 | 0.22 | -0.21 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.21 | -0.13 | 0.08 | -0.02 | -0.14 | 0.65 | 0.02 | 0.25 | 0.34 | -0.21 | -0.24 | -0.02 | -0.13 | 0.09 | 0.59 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.09 | -1.59% | 1.53% | 12.1% |
| 2 | -0.31 | 0.17 | -0.63% | 0.74% | 5.8% |
| 5 | -0.12 | 0.26 | -0.26% | 0.54% | 4.3% |
| 10 | 0.01 | 0.34 | 0.03% | 0.44% | 3.5% |
| 20 | 0.16 | 0.46 | 0.35% | 0.37% | 3.0% |
| 40 | 0.30 | 0.57 | 0.64% | 0.33% | 2.6% |
| 60 | 0.35 | 0.62 | 0.76% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.35 | 0.35 | 0.36 | 0.35 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.35 | 0.36 | 0.36 | 0.35 | 0.35 | 0.36 | 0.36 | 0.36 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.09 | -0.25 | -0.92 | -2.12 | 0.09 | -0.25 |
| 2013 | 0.70 | 1.61 | 1.26 | 2.57 | 1.32 | 1.61 | 1.26 |
| 2014 | 0.62 | 1.23 | 0.93 | 1.62 | 0.73 | 1.23 | 0.93 |
| 2015 | 0.37 | 0.90 | 0.69 | 0.46 | -0.24 | 0.90 | 0.69 |
| 2016 | 0.39 | -0.95 | -1.23 | -0.49 | -1.45 | -0.95 | -1.23 |
| 2017 | 0.07 | 0.63 | 0.30 | -0.50 | -1.57 | 0.63 | 0.30 |
| 2018 | 0.10 | 1.49 | 1.15 | 0.10 | -1.10 | 1.49 | 1.15 |
| 2019 | 0.38 | 0.61 | 0.32 | 0.32 | -0.66 | 0.61 | 0.32 |
| 2020 | 0.02 | 0.26 | 0.05 | -1.45 | -2.11 | 0.26 | 0.05 |
| 2021 | 0.85 | 0.97 | 0.76 | 0.42 | -0.22 | 0.97 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -188% of the gross P&L (13% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.36% against 1.32%).
- Against the market: long side 0.81% a year (Sharpe 0.63), short side 0.53% (Sharpe 0.44; positive = its names lagged the market); long share 60%. Raw: long 8.66%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.33% | -0.18 | 0.35 |
| mid | 103% | 1.36% | 1.02 | 0.33 |
| high | 22% | 0.29% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.056% | -4.3% | 1742 |
| ICPT@2012-10-11 | ICPT | 0.048% | 3.7% | 2014 |
| MRTX@2013-07-15 | MRTX | 0.042% | 3.2% | 1112 |
| PCYC@2004-01-02 |  | 0.039% | 2.9% | 857 |
| AEGR@2010-10-22 | AEGR | 0.037% | 2.8% | 817 |
| ITCI@2014-01-31 | ITCI | -0.036% | -2.7% | 1595 |
| RNG@2013-09-27 | RNG | 0.035% | 2.6% | 1616 |
| SHOP@2015-05-21 | SHOP | 0.034% | 2.6% | 1407 |
| HTI@2004-11-01 | HALO | -0.034% | -2.5% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.033% | 2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00162 | 281.1% | 0.4560% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3695% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00122 | 199.7% | 0.2428% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1795% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1766% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00135 | 130.0% | -0.1757% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00147 | 98.0% | 0.1440% | 1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00169 | 85.3% | 0.1440% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1419% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00119 | 110.5% | -0.1317% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -1624% of the gross P&L (12% of the absolute contributions); top 10 names: -107%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.26% against 0.18%).
- Against the market: long side 0.14% a year (Sharpe 0.12), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 80%. Raw: long 8.03%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -171% | -0.31% | -0.19 | 0.34 |
| mid | 175% | 0.32% | 0.28 | 0.33 |
| high | 96% | 0.17% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.043% | 23.5% | 2013 |
| INSM@2004-01-02 | INSM | -0.041% | -22.5% | 2054 |
| MGNX@2013-10-10 | MGNX | -0.039% | -21.4% | 1742 |
| ASPS@2009-08-10 | ASPS | -0.035% | -19.6% | 2223 |
| TGI@2004-01-02 | TGI | -0.033% | -18.5% | 2517 |
| GLNG@2004-01-02 | GLNG | -0.033% | -18.2% | 2517 |
| MRTX@2013-07-15 | MRTX | 0.032% | 17.9% | 1112 |
| HTI@2004-11-01 | HALO | -0.030% | -16.3% | 2517 |
| OMER@2009-10-08 | OMER | -0.029% | -16.1% | 1742 |
| GES@2004-01-02 | GES | -0.029% | -16.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00122 | 281.1% | 0.3428% | 18.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2290% | -12.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1966% | 10.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00095 | 193.5% | 0.1845% | 10.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1746% | -9.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00087 | 170.8% | -0.1485% | -8.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00113 | 130.0% | -0.1470% | -8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1443% | -8.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00112 | 119.6% | -0.1342% | -7.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 130.4% | -0.1247% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.41 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **27,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
