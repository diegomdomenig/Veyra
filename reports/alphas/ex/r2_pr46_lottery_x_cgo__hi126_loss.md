# r2_pr46_lottery_x_cgo__hi126_loss

Lot x min(xr(gain against the 126-session high), 0) (plateau).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 6.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.44 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.44 |
| residual Sharpe after momentum and reversal | 0.57 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.53 |
| rank IC x 100 | 0.46 | 0.64 |
| IC t-stat | 6.45 | 6.47 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.38 |
| Sharpe, gross, best-net half-life | 0.62 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.31 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.74 | **0.57** | -0.08 | 0.20 | 0.17 |
| unsmoothed (h0) | 0.72 | 0.48 | -0.06 | 0.25 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.34 | 0.07 | 0.02 | -0.05 | -0.31 | -0.21 | -0.02 | 0.10 | 0.18 | 0.20 | 0.36 | 0.20 | -0.14 | 0.31 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.72 | -1.64% | 2.87% | 22.8% |
| 2 | -0.12 | 0.74 | -0.24% | 1.50% | 11.9% |
| 5 | 0.03 | 0.68 | 0.05% | 1.05% | 8.3% |
| 10 | 0.08 | 0.62 | 0.15% | 0.79% | 6.3% |
| 20 | 0.06 | 0.51 | 0.12% | 0.59% | 4.7% |
| 40 | 0.01 | 0.39 | 0.02% | 0.46% | 3.7% |
| 60 | -0.01 | 0.33 | -0.02% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.44 | 0.42 | 0.41 | 0.39 | 0.33 | 0.28 | 0.28 | 0.27 | 0.25 | 0.28 | 0.25 | 0.24 | 0.25 | 0.26 | 0.27 | 0.24 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 1.30 | 0.01 | 1.40 | -0.94 | 0.74 | -0.03 |
| 2013 | 0.59 | 0.06 | -1.29 | 0.42 | -2.28 | -0.31 | -1.04 |
| 2014 | 0.77 | 1.86 | 0.60 | 2.13 | -0.18 | 1.05 | 0.33 |
| 2015 | 0.39 | 0.32 | -0.66 | 0.18 | -1.60 | 0.66 | 0.09 |
| 2016 | 0.83 | 2.59 | 1.48 | 2.30 | 0.36 | 2.59 | 1.93 |
| 2017 | 0.35 | -1.06 | -2.31 | -0.36 | -2.64 | -1.23 | -1.92 |
| 2018 | -0.03 | 0.13 | -0.93 | 0.10 | -1.90 | 0.17 | -0.40 |
| 2019 | 0.43 | 1.22 | 0.14 | 0.83 | -1.14 | 0.97 | 0.34 |
| 2020 | 0.37 | 0.84 | 0.41 | 0.84 | 0.11 | 1.02 | 0.69 |
| 2021 | 0.43 | 0.90 | -0.02 | 0.51 | -1.32 | 0.39 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.74

- Top 1% of name-days: -29% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.65% against 1.51%).
- Against the market: long side 1.47% a year (Sharpe 0.55), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 9.35%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.57% | 0.48 | 0.35 |
| mid | 42% | 0.63% | 0.58 | 0.33 |
| high | 21% | 0.31% | 0.29 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.055% | -3.6% | 1875 |
| MTDR@2012-02-02 | MTDR | -0.046% | -3.1% | 1812 |
| MNK@2013-07-01 | MNK | -0.046% | -3.0% | 1122 |
| BLUE@2013-06-19 | BLUE | 0.042% | 2.8% | 1690 |
| LXU@2004-01-02 | LXU | -0.041% | -2.7% | 1592 |
| AVII@2004-01-02 | SRPT | 0.038% | 2.5% | 2150 |
| CLVS@2011-11-16 | CLVS | 0.038% | 2.5% | 1731 |
| DAR@2004-01-02 | DAR | 0.037% | 2.5% | 2517 |
| NAV@2004-01-02 |  | -0.036% | -2.4% | 2395 |
| RRC@2004-01-02 | RRC | 0.036% | 2.4% | 2330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 230.9% | -0.2549% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00171 | 130.4% | 0.2228% | 1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00220 | 88.3% | 0.1946% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1928% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00128 | 146.0% | -0.1870% | -1.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00257 | 70.5% | 0.1813% | 1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00158 | 114.4% | 0.1805% | 1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00102 | 172.2% | -0.1758% | -1.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00211 | -81.4% | -0.1713% | -1.1% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00100 | 168.1% | 0.1682% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -14% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.62% against 1.48%).
- Against the market: long side 1.52% a year (Sharpe 0.56), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 9.40%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.38% | 0.33 | 0.35 |
| mid | 42% | 0.62% | 0.59 | 0.33 |
| high | 33% | 0.48% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.053% | -3.6% | 1875 |
| MNK@2013-07-01 | MNK | -0.046% | -3.1% | 1122 |
| CLVS@2011-11-16 | CLVS | 0.043% | 2.9% | 1731 |
| MTDR@2012-02-02 | MTDR | -0.043% | -2.9% | 1812 |
| AVII@2004-01-02 | SRPT | 0.041% | 2.8% | 2149 |
| LXU@2004-01-02 | LXU | -0.039% | -2.6% | 1592 |
| APA@2004-01-02 | APA | 0.038% | 2.6% | 2496 |
| UAUA@2006-02-02 | UAL | 0.035% | 2.4% | 2517 |
| DAR@2004-01-02 | DAR | 0.035% | 2.3% | 2517 |
| EQT@2004-01-02 | EQT | -0.034% | -2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2184% | -1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00166 | 130.4% | 0.2165% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1863% | -1.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00192 | 88.3% | 0.1698% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1657% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00097 | 168.1% | 0.1637% | 1.1% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00230 | 70.5% | 0.1621% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00194 | 83.0% | 0.1608% | 1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00172 | 92.4% | 0.1589% | 1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00137 | 114.4% | 0.1564% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.53 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **28,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
