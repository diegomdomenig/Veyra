# r2_pr46_lottery_x_cgo__xrev

Lot x xr(CGO), after removing the 5- and 21-session returns.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.84 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -129% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.85 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.02 |
| residual Sharpe after momentum and reversal | 0.53 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.95 |
| rank IC x 100 | 0.17 | 0.14 |
| IC t-stat | 2.85 | 2.23 |
| P&L t-stat, gross, unsmoothed | 0.19 | 0.06 |
| Sharpe, gross, best-net half-life | 0.70 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.70 | **0.53** | 0.13 | 0.04 | 0.15 |
| unsmoothed (h0) | 0.07 | -0.13 | 0.09 | 0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.19 | 0.10 | -0.02 | -0.08 | 0.35 | -0.10 | 0.20 | 0.30 | -0.07 | -0.08 | 0.16 | 0.01 | 0.03 | 0.32 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | 0.07 | -2.86% | 2.70% | 21.4% |
| 2 | -0.96 | 0.19 | -1.32% | 1.33% | 10.5% |
| 5 | -0.53 | 0.31 | -0.75% | 0.94% | 7.4% |
| 10 | -0.21 | 0.46 | -0.30% | 0.71% | 5.7% |
| 20 | 0.05 | 0.60 | 0.08% | 0.54% | 4.3% |
| 40 | 0.22 | 0.68 | 0.34% | 0.43% | 3.4% |
| 60 | 0.30 | 0.70 | 0.46% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.16 | 0.17 | 0.15 | 0.16 | 0.15 | 0.15 | 0.17 | 0.18 | 0.22 | 0.22 | 0.20 | 0.17 | 0.20 | 0.23 | 0.22 | 0.22 | 0.23 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.95 | 0.43 | 1.20 | -1.57 | 0.95 | 0.43 |
| 2013 | 0.30 | 1.13 | 0.57 | 0.73 | -2.26 | 1.13 | 0.57 |
| 2014 | 0.40 | 0.39 | -0.10 | 1.17 | -1.60 | 0.39 | -0.10 |
| 2015 | 0.04 | 1.45 | 0.96 | -0.57 | -3.20 | 1.45 | 0.96 |
| 2016 | 0.24 | 0.52 | 0.06 | 0.70 | -1.69 | 0.52 | 0.06 |
| 2017 | 0.10 | 0.94 | 0.48 | 0.34 | -2.23 | 0.94 | 0.48 |
| 2018 | 0.03 | 1.33 | 0.85 | 0.24 | -2.44 | 1.33 | 0.85 |
| 2019 | 0.16 | 0.81 | 0.38 | 0.70 | -1.88 | 0.81 | 0.38 |
| 2020 | -0.20 | 0.17 | -0.16 | -1.37 | -2.80 | 0.17 | -0.16 |
| 2021 | 0.21 | 0.42 | 0.14 | -0.44 | -2.16 | 0.42 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.70

- Top 1% of name-days: -129% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.25% against 1.10%).
- Against the market: long side 0.72% a year (Sharpe 0.83), short side 0.37% (Sharpe 0.34; positive = its names lagged the market); long share 66%. Raw: long 8.59%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.27% | 0.19 | 0.34 |
| mid | 61% | 0.66% | 0.70 | 0.32 |
| high | 15% | 0.16% | 0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -4.5% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.049% | -4.4% | 1560 |
| GNRC@2010-02-11 | GNRC | 0.041% | 3.7% | 2400 |
| RNG@2013-09-27 | RNG | 0.041% | 3.7% | 1435 |
| AEGR@2010-10-22 | AEGR | 0.040% | 3.7% | 636 |
| ODFL@2004-01-02 | ODFL | -0.039% | -3.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.037% | -3.4% | 1310 |
| PACB@2010-10-27 | PACB | 0.036% | 3.3% | 699 |
| TGTX@2013-05-30 | TGTX | 0.035% | 3.2% | 1397 |
| ARWR@2004-09-03 | ARWR | 0.034% | 3.1% | 1250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00146 | 230.9% | -0.3380% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00132 | 168.1% | -0.2224% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2214% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00207 | 98.0% | 0.2032% | 1.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00204 | 95.1% | -0.1941% | -1.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00197 | 95.9% | -0.1888% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00226 | 76.3% | -0.1726% | -1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00189 | 86.9% | -0.1641% | -1.5% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00225 | 70.5% | 0.1589% | 1.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00189 | 83.4% | 0.1579% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1664% of the gross P&L (12% of the absolute contributions); top 10 names: -246%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.20% against 0.09%).
- Against the market: long side 0.25% a year (Sharpe 0.32), short side -0.16% (Sharpe -0.17; positive = its names lagged the market); long share 283%. Raw: long 8.13%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | -0.09% | -0.08 | 0.34 |
| mid | 125% | 0.11% | 0.14 | 0.32 |
| high | 75% | 0.07% | 0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -52.3% | 2285 |
| NVAX@2004-01-02 | NVAX | -0.038% | -42.4% | 985 |
| LXU@2004-01-02 | LXU | -0.038% | -42.3% | 1592 |
| NAV@2004-01-02 |  | -0.034% | -38.3% | 2391 |
| ANGI@2011-11-17 | ANGI | -0.034% | -37.5% | 1853 |
| CLVS@2011-11-16 | CLVS | 0.032% | 36.0% | 1731 |
| LEAF@2013-10-16 | OMF | -0.031% | -34.9% | 1605 |
| PCR@2004-01-02 | TPC | -0.031% | -34.2% | 2517 |
| DXPE@2004-01-02 | DXPE | -0.030% | -33.8% | 2161 |
| IMMU@2004-01-02 |  | 0.030% | 33.3% | 742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2713% | -30.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00110 | 193.5% | 0.2121% | 23.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1797% | -20.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00225 | 65.2% | -0.1467% | -16.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00097 | 145.0% | -0.1412% | -15.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00132 | 98.0% | 0.1298% | 14.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00132 | 95.9% | -0.1265% | -14.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00117 | 106.0% | -0.1237% | -13.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00127 | 95.1% | -0.1209% | -13.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1206% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.21 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **28,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
