# r2_pa20_midspectrum_pc_flow__spec

Control for __xspec: minus the stock's residual on all 60 PCs over the last 2 sessions (return units), no factor leg.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.16** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.25 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 14% / 2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.87 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 21.4% |
| cost-model cost a year | 8.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.90% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.05 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.79 | 0.66 |
| residual Sharpe after momentum and reversal | 1.05 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.11 |
| rank IC x 100 | -0.09 | -0.09 |
| IC t-stat | -0.88 | -0.84 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.69 |
| Sharpe, gross, best-net half-life | 0.83 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.16 | **1.05** | -0.12 | 0.64 | 0.67 |
| unsmoothed (h0) | 0.79 | 0.34 | -0.02 | 0.46 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | -0.00 | -0.10 | 0.07 | 0.26 | -0.42 | -0.56 | -0.10 | -0.33 | 0.19 | 0.29 | 0.16 | 0.20 | -0.06 | 0.62 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.23 | 0.79 | -10.01% | 11.62% | 92.2% |
| 2 | -1.45 | 1.16 | -4.13% | 7.19% | 57.0% |
| 5 | -0.57 | 1.16 | -1.72% | 4.99% | 39.6% |
| 10 | -0.19 | 1.09 | -0.58% | 3.68% | 29.2% |
| 20 | -0.11 | 0.83 | -0.35% | 2.70% | 21.4% |
| 40 | -0.19 | 0.49 | -0.64% | 2.02% | 16.0% |
| 60 | -0.25 | 0.32 | -0.86% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | 0.00 | 0.03 | -0.19 | -0.07 | 0.06 | 0.03 | -0.12 | -0.20 | -0.03 | 0.15 | 0.09 | -0.04 | -0.07 | 0.03 | 0.05 | -0.04 | -0.08 | -0.07 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.54 | -0.56 | 3.91 | -5.20 | 2.48 | 1.14 |
| 2013 | -0.23 | 1.29 | -2.51 | 0.73 | -9.39 | 0.81 | -0.91 |
| 2014 | -0.09 | 1.59 | -1.20 | -0.12 | -7.72 | 0.95 | -0.47 |
| 2015 | -0.00 | 0.61 | -2.05 | 0.62 | -7.66 | -0.84 | -2.00 |
| 2016 | -0.52 | 0.57 | -2.23 | -0.02 | -7.91 | 1.23 | -0.07 |
| 2017 | 0.20 | 1.59 | -1.80 | 1.59 | -8.29 | 0.97 | -0.58 |
| 2018 | 0.24 | 1.09 | -1.78 | 2.21 | -6.11 | -0.52 | -1.78 |
| 2019 | -0.55 | 0.57 | -2.25 | -0.75 | -8.46 | 1.20 | -0.06 |
| 2020 | 0.12 | 1.76 | 1.04 | 1.68 | -0.42 | 1.32 | 0.88 |
| 2021 | -0.59 | 1.58 | 0.03 | -0.57 | -5.02 | 1.09 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.16

- Top 1% of name-days: 83% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.60% against 3.52%).
- Against the market: long side 1.89% a year (Sharpe 1.00), short side 1.64% (Sharpe 1.08; positive = its names lagged the market); long share 54%. Raw: long 9.76%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.73% | 0.59 | 0.35 |
| mid | 47% | 1.66% | 1.29 | 0.34 |
| high | 32% | 1.14% | 0.90 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.050% | 1.4% | 2034 |
| STRP@2013-08-01 |  | -0.041% | -1.2% | 563 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.0% | 2013 |
| AAVL@2014-07-31 | ADVM | 0.036% | 1.0% | 644 |
| SPPI@2004-01-02 | SPPI | 0.036% | 1.0% | 1590 |
| ECOM@2013-05-23 | ECOM | 0.035% | 1.0% | 670 |
| GTHX@2017-05-17 | GTHX | -0.032% | -0.9% | 858 |
| VECO@2004-01-02 | VECO | 0.032% | 0.9% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.031% | 0.9% | 2517 |
| RH@2012-11-02 | RH | -0.031% | -0.9% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00130 | 281.1% | -0.3640% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00145 | 170.8% | 0.2475% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00171 | 130.4% | 0.2227% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2129% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00138 | 146.0% | 0.2018% | 0.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00192 | 95.9% | 0.1843% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1802% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00131 | 134.8% | -0.1764% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00112 | 151.2% | -0.1692% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00128 | 119.6% | 0.1534% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.87% against 1.87%).
- Against the market: long side 0.86% a year (Sharpe 0.53), short side 1.01% (Sharpe 0.78; positive = its names lagged the market); long share 46%. Raw: long 8.74%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.66% | 0.66 | 0.35 |
| mid | 35% | 0.65% | 0.55 | 0.34 |
| high | 30% | 0.56% | 0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -3.4% | 2279 |
| PBYI@2012-10-19 | PBYI | 0.047% | 2.5% | 1950 |
| AVII@2004-01-02 | SRPT | -0.043% | -2.3% | 2302 |
| ICPT@2012-10-11 | ICPT | -0.041% | -2.2% | 2008 |
| SGMS@2004-01-02 | SGMS | -0.033% | -1.7% | 2517 |
| ZONA@2004-01-02 | RPRX | -0.032% | -1.7% | 671 |
| TWOU@2014-03-28 | TWOU | -0.032% | -1.7% | 1593 |
| BAS@2005-12-09 | BAS | 0.031% | 1.7% | 1381 |
| DNJR@2018-03-20 | BTBT | -0.031% | -1.6% | 186 |
| LCI@2004-01-02 | LCI | 0.030% | 1.6% | 1588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00127 | 281.1% | -0.3575% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00115 | 295.4% | 0.3406% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00110 | 193.5% | 0.2127% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00097 | 172.2% | -0.1668% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1553% | 0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1523% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00086 | 151.2% | -0.1297% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00054 | 230.9% | -0.1237% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00092 | 134.8% | -0.1234% | -0.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00139 | 88.3% | 0.1227% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.06 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **38,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
