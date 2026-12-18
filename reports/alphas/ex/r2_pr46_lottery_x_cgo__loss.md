# r2_pr46_lottery_x_cgo__loss

Lot x min(xr(CGO), 0): the lottery discount among losers only.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.47 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.66 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 4.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.30 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.30 |
| residual Sharpe after momentum and reversal | 0.47 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.38 |
| rank IC x 100 | 0.32 | 0.53 |
| IC t-stat | 4.63 | 5.41 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.95 |
| Sharpe, gross, best-net half-life | 0.52 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.31 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.59 | **0.47** | -0.10 | 0.15 | 0.16 |
| unsmoothed (h0) | 0.50 | 0.22 | -0.06 | 0.24 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.07 | -0.28 | 0.07 | -0.02 | 0.01 | -0.37 | -0.16 | -0.05 | 0.09 | 0.24 | 0.21 | 0.36 | 0.21 | -0.19 | 0.31 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.50 | -1.97% | 2.69% | 21.3% |
| 2 | -0.32 | 0.56 | -0.60% | 1.40% | 11.1% |
| 5 | -0.10 | 0.59 | -0.18% | 0.98% | 7.8% |
| 10 | 0.01 | 0.58 | 0.01% | 0.74% | 5.9% |
| 20 | 0.04 | 0.52 | 0.07% | 0.56% | 4.4% |
| 40 | 0.03 | 0.44 | 0.05% | 0.44% | 3.5% |
| 60 | 0.02 | 0.40 | 0.03% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.29 | 0.27 | 0.29 | 0.26 | 0.23 | 0.19 | 0.20 | 0.21 | 0.20 | 0.21 | 0.21 | 0.20 | 0.18 | 0.20 | 0.22 | 0.21 | 0.19 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.13 | 0.09 | 1.36 | -1.12 | 0.62 | -0.08 |
| 2013 | 0.31 | -0.69 | -1.64 | -0.40 | -2.83 | -0.93 | -1.57 |
| 2014 | 0.74 | 0.77 | -0.19 | 1.75 | -0.60 | 0.20 | -0.44 |
| 2015 | 0.12 | 0.04 | -0.73 | -0.40 | -2.35 | 0.82 | 0.32 |
| 2016 | 0.71 | 2.40 | 1.49 | 2.04 | -0.11 | 2.39 | 1.81 |
| 2017 | 0.27 | -0.88 | -1.79 | 0.13 | -2.14 | -0.53 | -1.10 |
| 2018 | -0.12 | 0.16 | -0.62 | -0.16 | -2.16 | 0.41 | -0.06 |
| 2019 | 0.42 | 1.80 | 0.96 | 1.46 | -0.65 | 1.05 | 0.52 |
| 2020 | 0.10 | 1.06 | 0.69 | 0.71 | -0.01 | 0.90 | 0.59 |
| 2021 | 0.21 | -0.00 | -0.66 | -0.53 | -2.27 | -0.06 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.59

- Top 1% of name-days: -69% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.14% against 1.05%).
- Against the market: long side 1.01% a year (Sharpe 0.42), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 8.88%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.32% | 0.26 | 0.34 |
| mid | 55% | 0.58% | 0.57 | 0.32 |
| high | 15% | 0.15% | 0.14 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.046% | -4.4% | 1875 |
| BLUE@2013-06-19 | BLUE | 0.041% | 3.9% | 1690 |
| CLVS@2011-11-16 | CLVS | 0.040% | 3.8% | 1731 |
| CLB@2004-01-02 | CLB | 0.038% | 3.6% | 2517 |
| MNK@2013-07-01 | MNK | -0.037% | -3.5% | 1122 |
| NFLX@2004-01-02 | NFLX | -0.035% | -3.4% | 2517 |
| RRC@2004-01-02 | RRC | 0.035% | 3.3% | 2330 |
| MTDR@2012-02-02 | MTDR | -0.035% | -3.3% | 1812 |
| DAR@2004-01-02 | DAR | 0.034% | 3.3% | 2517 |
| LXU@2004-01-02 | LXU | -0.033% | -3.1% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00132 | 230.9% | -0.3053% | -2.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00221 | 88.3% | 0.1952% | 1.9% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00269 | 70.5% | 0.1895% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1605% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1557% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00123 | 121.7% | -0.1499% | -1.4% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00179 | -81.4% | -0.1455% | -1.4% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00122 | 114.4% | 0.1400% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00147 | 95.1% | -0.1395% | -1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00130 | 106.0% | -0.1375% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -43% of the gross P&L (14% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.04% against 0.97%).
- Against the market: long side 1.16% a year (Sharpe 0.44), short side -0.19% (Sharpe -0.10; positive = its names lagged the market); long share 120%. Raw: long 9.04%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.09% | 0.08 | 0.34 |
| mid | 58% | 0.56% | 0.57 | 0.32 |
| high | 32% | 0.31% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.050% | -5.1% | 1875 |
| CLVS@2011-11-16 | CLVS | 0.045% | 4.7% | 1731 |
| MNK@2013-07-01 | MNK | -0.044% | -4.5% | 1122 |
| MTDR@2012-02-02 | MTDR | -0.034% | -3.5% | 1812 |
| NFLX@2004-01-02 | NFLX | -0.034% | -3.5% | 2517 |
| LXU@2004-01-02 | LXU | -0.033% | -3.5% | 1592 |
| AVII@2004-01-02 | SRPT | 0.033% | 3.4% | 2149 |
| ANGI@2011-11-17 | ANGI | -0.033% | -3.4% | 1853 |
| FANG@2012-10-12 | FANG | 0.033% | 3.4% | 1900 |
| RETA@2016-05-26 | RETA | 0.031% | 3.2% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 230.9% | -0.2381% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 130.4% | 0.1958% | 2.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00226 | 70.5% | 0.1590% | 1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00180 | 88.3% | 0.1589% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00188 | 83.0% | 0.1562% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00089 | 172.2% | -0.1532% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1530% | 1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00162 | 92.4% | 0.1501% | 1.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00130 | 114.4% | 0.1487% | 1.5% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00235 | -61.9% | -0.1452% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.37 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **26,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
