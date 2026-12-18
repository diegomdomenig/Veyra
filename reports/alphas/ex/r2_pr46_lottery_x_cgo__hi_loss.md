# r2_pr46_lottery_x_cgo__hi_loss

Lot x min(xr(gain against the 252-session high), 0): far from the high.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 14% / -5% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 6.96 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 6.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.58 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.58 |
| residual Sharpe after momentum and reversal | 0.75 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.67 |
| rank IC x 100 | 0.51 | 0.67 |
| IC t-stat | 6.96 | 6.44 |
| P&L t-stat, gross, unsmoothed | 2.70 | 1.80 |
| Sharpe, gross, best-net half-life | 0.89 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.15 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.75** | -0.04 | 0.20 | 0.15 |
| unsmoothed (h0) | 0.90 | 0.64 | -0.03 | 0.25 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.33 | 0.06 | 0.01 | -0.04 | -0.22 | -0.21 | 0.01 | 0.12 | 0.17 | 0.18 | 0.36 | 0.19 | -0.12 | 0.27 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.90 | -0.98% | 2.58% | 20.4% |
| 2 | 0.14 | 0.95 | 0.29% | 1.37% | 10.9% |
| 5 | 0.30 | 0.94 | 0.57% | 0.97% | 7.7% |
| 10 | 0.36 | 0.89 | 0.67% | 0.74% | 5.9% |
| 20 | 0.34 | 0.79 | 0.62% | 0.57% | 4.5% |
| 40 | 0.25 | 0.63 | 0.46% | 0.45% | 3.5% |
| 60 | 0.20 | 0.55 | 0.36% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.49 | 0.47 | 0.48 | 0.46 | 0.42 | 0.36 | 0.37 | 0.37 | 0.34 | 0.38 | 0.33 | 0.33 | 0.33 | 0.32 | 0.34 | 0.31 | 0.30 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 1.89 | 0.71 | 1.66 | -0.36 | 1.90 | 1.17 |
| 2013 | 0.58 | -0.05 | -1.31 | 0.35 | -2.08 | -0.59 | -1.30 |
| 2014 | 0.73 | 1.45 | 0.28 | 1.62 | -0.51 | 0.70 | 0.02 |
| 2015 | 0.44 | 0.44 | -0.48 | 0.29 | -1.36 | 0.85 | 0.30 |
| 2016 | 0.78 | 3.17 | 2.20 | 2.81 | 1.15 | 3.18 | 2.58 |
| 2017 | 0.37 | -0.93 | -2.09 | -0.26 | -2.34 | -0.98 | -1.64 |
| 2018 | 0.05 | 0.26 | -0.76 | 0.28 | -1.58 | 0.26 | -0.30 |
| 2019 | 0.68 | 2.13 | 1.10 | 1.69 | -0.11 | 1.70 | 1.08 |
| 2020 | 0.43 | 1.06 | 0.65 | 1.01 | 0.38 | 1.30 | 0.96 |
| 2021 | 0.49 | 0.93 | 0.09 | 0.75 | -0.86 | 0.58 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: -10% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.03% against 1.91%).
- Against the market: long side 1.60% a year (Sharpe 0.59), short side 0.31% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 9.48%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.57% | 0.47 | 0.36 |
| mid | 48% | 0.91% | 0.85 | 0.33 |
| high | 23% | 0.44% | 0.41 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.051% | -2.7% | 1875 |
| MNK@2013-07-01 | MNK | -0.050% | -2.6% | 1122 |
| MTDR@2012-02-02 | MTDR | -0.042% | -2.2% | 1812 |
| BLUE@2013-06-19 | BLUE | 0.041% | 2.2% | 1690 |
| NFLX@2004-01-02 | NFLX | -0.040% | -2.1% | 2517 |
| RRC@2004-01-02 | RRC | 0.038% | 2.0% | 2330 |
| APA@2004-01-02 | APA | 0.036% | 1.9% | 2496 |
| VOCS@2005-12-07 |  | 0.036% | 1.9% | 611 |
| EQT@2004-01-02 | EQT | -0.035% | -1.9% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.035% | -1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00120 | 230.9% | -0.2776% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 130.4% | 0.2304% | 1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00226 | 88.3% | 0.1997% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00268 | 70.5% | 0.1888% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1801% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00101 | 168.1% | 0.1692% | 0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00207 | -81.4% | -0.1685% | -0.9% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00095 | 172.2% | -0.1644% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00143 | 114.4% | 0.1632% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1631% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.97% against 1.85%).
- Against the market: long side 1.68% a year (Sharpe 0.60), short side 0.18% (Sharpe 0.08; positive = its names lagged the market); long share 91%. Raw: long 9.56%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.32% | 0.27 | 0.36 |
| mid | 51% | 0.94% | 0.91 | 0.33 |
| high | 32% | 0.60% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.052% | -2.8% | 1122 |
| OAS@2010-06-17 | OAS | -0.050% | -2.7% | 1875 |
| EQT@2004-01-02 | EQT | -0.044% | -2.4% | 2517 |
| APA@2004-01-02 | APA | 0.043% | 2.3% | 2496 |
| MTDR@2012-02-02 | MTDR | -0.040% | -2.1% | 1812 |
| CLVS@2011-11-16 | CLVS | 0.039% | 2.1% | 1731 |
| UAUA@2006-02-02 | UAL | 0.038% | 2.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.036% | -2.0% | 2517 |
| RRC@2004-01-02 | RRC | 0.035% | 1.9% | 2330 |
| PLCE@2004-01-02 | PLCE | -0.033% | -1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2396% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00172 | 130.4% | 0.2245% | 1.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00203 | 88.3% | 0.1790% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1732% | 0.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00240 | 70.5% | 0.1693% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1657% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1654% | -0.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00199 | 83.0% | 0.1648% | 0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00177 | 92.4% | 0.1635% | 0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00188 | -81.4% | -0.1526% | -0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.61 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **28,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
