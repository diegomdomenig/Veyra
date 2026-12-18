# r2_pr46_lottery_x_cgo__g21_loss

Lot x min(xr(CGO as of 21 sessions earlier), 0): losers only.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.01 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 14% / 3% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 5.25 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 5.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.47 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.44 |
| residual Sharpe after momentum and reversal | 0.78 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.57 |
| rank IC x 100 | 0.38 | 0.59 |
| IC t-stat | 5.25 | 6.00 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.33 |
| Sharpe, gross, best-net half-life | 0.91 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.91 | **0.78** | -0.06 | 0.15 | 0.13 |
| unsmoothed (h0) | 0.70 | 0.36 | -0.02 | 0.27 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.12 | -0.23 | 0.04 | -0.01 | 0.06 | -0.22 | -0.22 | -0.00 | 0.05 | 0.19 | 0.20 | 0.31 | 0.18 | -0.12 | 0.24 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.70 | -1.57% | 2.67% | 21.2% |
| 2 | -0.06 | 0.85 | -0.11% | 1.41% | 11.2% |
| 5 | 0.18 | 0.91 | 0.31% | 1.00% | 7.9% |
| 10 | 0.29 | 0.91 | 0.47% | 0.76% | 6.1% |
| 20 | 0.29 | 0.80 | 0.46% | 0.58% | 4.6% |
| 40 | 0.22 | 0.65 | 0.34% | 0.45% | 3.6% |
| 60 | 0.17 | 0.58 | 0.28% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.40 | 0.40 | 0.41 | 0.37 | 0.36 | 0.30 | 0.31 | 0.32 | 0.29 | 0.28 | 0.25 | 0.27 | 0.26 | 0.26 | 0.30 | 0.29 | 0.27 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.88 | 0.80 | 1.55 | -1.02 | 1.54 | 0.65 |
| 2013 | 0.14 | -1.13 | -2.15 | -1.39 | -3.89 | -1.14 | -1.97 |
| 2014 | 0.61 | 0.07 | -0.97 | 0.86 | -1.53 | -0.32 | -1.15 |
| 2015 | 0.41 | 0.49 | -0.28 | 0.06 | -1.81 | 0.82 | 0.18 |
| 2016 | 0.69 | 3.31 | 2.40 | 2.74 | 0.55 | 3.32 | 2.59 |
| 2017 | 0.32 | -0.40 | -1.32 | 0.27 | -1.92 | -0.43 | -1.17 |
| 2018 | 0.20 | 0.01 | -0.83 | 0.23 | -1.82 | 0.20 | -0.45 |
| 2019 | 0.56 | 2.27 | 1.42 | 1.80 | -0.31 | 1.81 | 1.13 |
| 2020 | 0.28 | 1.43 | 1.02 | 1.06 | 0.32 | 1.60 | 1.21 |
| 2021 | 0.36 | 0.82 | 0.16 | 0.30 | -1.27 | 0.83 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.91

- Top 1% of name-days: -23% of the gross P&L (14% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.66% against 1.56%).
- Against the market: long side 0.95% a year (Sharpe 0.45), short side 0.61% (Sharpe 0.34; positive = its names lagged the market); long share 61%. Raw: long 8.82%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.45% | 0.39 | 0.34 |
| mid | 52% | 0.81% | 0.86 | 0.32 |
| high | 19% | 0.30% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.043% | -2.7% | 1122 |
| OAS@2010-06-17 | OAS | -0.043% | -2.7% | 1875 |
| AVII@2004-01-02 | SRPT | 0.040% | 2.6% | 2150 |
| BLUE@2013-06-19 | BLUE | 0.037% | 2.4% | 1690 |
| LXU@2004-01-02 | LXU | -0.035% | -2.3% | 1592 |
| CLB@2004-01-02 | CLB | 0.033% | 2.1% | 2517 |
| AEOS@2004-01-02 | AEO | -0.031% | -2.0% | 2517 |
| KPTI@2013-11-06 | KPTI | 0.031% | 2.0% | 1520 |
| VOCS@2005-12-07 |  | 0.031% | 2.0% | 627 |
| UAUA@2006-02-02 | UAL | 0.031% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00133 | 230.9% | -0.3060% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2133% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00139 | 130.4% | 0.1816% | 1.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00190 | 78.7% | 0.1494% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1455% | -0.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00193 | 74.6% | 0.1442% | 0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00124 | 114.4% | 0.1420% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00114 | 121.7% | -0.1393% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1386% | -0.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00169 | -81.4% | -0.1375% | -0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -10% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.45% against 1.34%).
- Against the market: long side 0.87% a year (Sharpe 0.40), short side 0.47% (Sharpe 0.25; positive = its names lagged the market); long share 65%. Raw: long 8.74%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.26% | 0.23 | 0.34 |
| mid | 65% | 0.87% | 0.91 | 0.32 |
| high | 15% | 0.21% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.053% | -3.9% | 1875 |
| MNK@2013-07-01 | MNK | -0.049% | -3.6% | 1122 |
| AVII@2004-01-02 | SRPT | 0.044% | 3.3% | 2149 |
| CLVS@2011-11-16 | CLVS | 0.039% | 2.9% | 1731 |
| UAUA@2006-02-02 | UAL | 0.038% | 2.8% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.035% | -2.6% | 1853 |
| RETA@2016-05-26 | RETA | 0.035% | 2.6% | 660 |
| DDS@2004-01-02 | DDS | 0.033% | 2.4% | 2517 |
| LXU@2004-01-02 | LXU | -0.032% | -2.4% | 1592 |
| ITCI@2014-01-31 | ITCI | -0.032% | -2.4% | 1415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2456% | -1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 130.4% | 0.2258% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2034% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00110 | 168.1% | 0.1857% | 1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00175 | 83.0% | 0.1449% | 1.1% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00197 | -71.8% | -0.1415% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00122 | 114.4% | 0.1395% | 1.0% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00219 | -61.9% | -0.1359% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1332% | 1.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00157 | -81.4% | -0.1275% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.47 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **29,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
