# r2_pr46_lottery_x_cgo__hi252

Lot x xr(gain against the 252-session high) as the reference.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.93 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -150% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 6.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 6.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.80 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.76 | 0.70 |
| residual Sharpe after momentum and reversal | 0.65 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.94 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 6.15 | 5.92 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.22 |
| Sharpe, gross, best-net half-life | 0.75 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.65** | 0.16 | 0.01 | 0.19 |
| unsmoothed (h0) | 0.76 | 0.68 | 0.12 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.30 | 0.10 | 0.00 | -0.22 | 0.38 | -0.07 | 0.20 | 0.34 | -0.08 | -0.07 | 0.24 | 0.04 | 0.02 | 0.45 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.76 | -1.63% | 2.53% | 20.1% |
| 2 | -0.24 | 0.74 | -0.38% | 1.27% | 10.1% |
| 5 | -0.01 | 0.71 | -0.02% | 0.90% | 7.2% |
| 10 | 0.17 | 0.75 | 0.28% | 0.69% | 5.5% |
| 20 | 0.32 | 0.78 | 0.53% | 0.53% | 4.2% |
| 40 | 0.38 | 0.76 | 0.67% | 0.42% | 3.3% |
| 60 | 0.40 | 0.75 | 0.71% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | 0.37 | 0.36 | 0.35 | 0.35 | 0.33 | 0.31 | 0.31 | 0.30 | 0.32 | 0.30 | 0.29 | 0.30 | 0.31 | 0.34 | 0.32 | 0.33 | 0.34 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.52 | 0.95 | 1.78 | -0.30 | 1.57 | 1.13 |
| 2013 | 0.61 | 0.72 | 0.05 | 1.65 | -1.59 | 0.76 | 0.28 |
| 2014 | 0.60 | 0.77 | 0.18 | 2.00 | -0.37 | 0.83 | 0.41 |
| 2015 | 0.31 | 1.78 | 1.20 | 0.83 | -1.27 | 1.72 | 1.28 |
| 2016 | 0.44 | 1.45 | 0.96 | 1.32 | -0.49 | 1.24 | 0.87 |
| 2017 | 0.09 | -0.33 | -0.87 | -0.56 | -2.82 | 0.10 | -0.28 |
| 2018 | 0.10 | 0.90 | 0.35 | 0.51 | -1.89 | 1.05 | 0.66 |
| 2019 | 0.47 | 0.80 | 0.31 | 1.27 | -0.82 | 0.33 | -0.04 |
| 2020 | 0.18 | 0.29 | -0.04 | -0.42 | -1.50 | 0.24 | -0.06 |
| 2021 | 0.58 | 0.74 | 0.42 | 1.03 | -0.49 | 0.60 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: -150% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.51% against 1.31%).
- Against the market: long side 0.73% a year (Sharpe 0.90), short side 0.57% (Sharpe 0.49; positive = its names lagged the market); long share 56%. Raw: long 8.60%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.57% | 0.48 | 0.32 |
| mid | 34% | 0.44% | 0.51 | 0.33 |
| high | 23% | 0.30% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.040% | -3.1% | 1560 |
| BLUE@2013-06-19 | BLUE | 0.038% | 2.9% | 1690 |
| STRP@2013-08-01 |  | -0.037% | -2.8% | 383 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.6% | 636 |
| X@2004-01-02 | X | -0.034% | -2.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.031% | -2.3% | 1310 |
| ABMD@2004-01-02 | ABMD | 0.030% | 2.3% | 2516 |
| RNG@2013-09-27 | RNG | 0.030% | 2.3% | 1435 |
| NAV@2004-01-02 |  | -0.029% | -2.2% | 2411 |
| OAS@2010-06-17 | OAS | -0.028% | -2.2% | 1875 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3187% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00127 | 151.2% | -0.1916% | -1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00179 | 98.0% | 0.1750% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00119 | 145.0% | -0.1721% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1561% | -1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1546% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00122 | 120.1% | -0.1468% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1459% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00146 | 97.6% | -0.1425% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00148 | 95.9% | -0.1418% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -136% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.30% against 1.15%).
- Against the market: long side 0.82% a year (Sharpe 0.98), short side 0.33% (Sharpe 0.33; positive = its names lagged the market); long share 72%. Raw: long 8.71%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.22% | 0.20 | 0.32 |
| mid | 45% | 0.51% | 0.64 | 0.33 |
| high | 37% | 0.42% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | -0.039% | -3.4% | 2517 |
| RAD@2004-01-02 | RAD | -0.038% | -3.3% | 1308 |
| OMER@2009-10-08 | OMER | -0.031% | -2.7% | 1560 |
| BKS@2004-01-02 | BKS | -0.030% | -2.6% | 1654 |
| KRA@2009-12-17 | KRA | -0.030% | -2.6% | 2517 |
| WLL@2004-01-02 | WLL | 0.030% | 2.6% | 2077 |
| OAS@2010-06-17 | OAS | -0.029% | -2.5% | 1875 |
| SWB@2004-01-02 |  | -0.029% | -2.5% | 2034 |
| LEAF@2013-10-16 | OMF | -0.028% | -2.4% | 1605 |
| IMMU@2004-01-02 |  | 0.028% | 2.4% | 742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2767% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00106 | 170.8% | -0.1817% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00105 | 172.2% | -0.1808% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1546% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00097 | 145.0% | -0.1407% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1312% | 1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00133 | 98.0% | 0.1304% | 1.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00196 | 65.2% | -0.1278% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00130 | 95.1% | -0.1234% | -1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00143 | 85.3% | 0.1223% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.53 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **27,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
