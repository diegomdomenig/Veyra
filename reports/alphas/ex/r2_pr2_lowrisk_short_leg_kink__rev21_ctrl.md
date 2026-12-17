# r2_pr2_lowrisk_short_leg_kink__rev21_ctrl

Control: minus the 21-session return through t-1 (1-month reversal).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 1.26% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.53 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.53 |
| residual Sharpe after momentum and reversal | 0.60 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.55 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 0.45 | 0.42 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.76 |
| Sharpe, gross, best-net half-life | 0.75 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.21 |
| best-net half-life | 5 | 5 |
| style R² | 0.46 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.80 | **0.60** | -0.22 | 0.59 | 0.45 |
| unsmoothed (h0) | 0.79 | 0.47 | -0.15 | 0.77 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.02 | -0.13 | 0.05 | 0.23 | -0.35 | -0.42 | -0.09 | -0.31 | 0.17 | 0.28 | 0.19 | 0.07 | -0.07 | 0.46 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.79 | -0.82% | 3.62% | 28.7% |
| 2 | 0.25 | 0.80 | 0.92% | 1.73% | 13.7% |
| 5 | 0.32 | 0.75 | 1.16% | 1.28% | 10.1% |
| 10 | 0.24 | 0.59 | 0.90% | 1.03% | 8.2% |
| 20 | 0.06 | 0.32 | 0.23% | 0.82% | 6.5% |
| 40 | -0.15 | 0.06 | -0.66% | 0.67% | 5.3% |
| 60 | -0.25 | -0.07 | -1.21% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.05 | 0.06 | 0.03 | 0.04 | 0.01 | -0.02 | 0.02 | 0.03 | -0.01 | -0.00 | -0.08 | -0.15 | -0.18 | -0.15 | -0.16 | -0.20 | -0.25 | -0.30 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.08 | 1.13 | 2.30 | 0.37 | 2.15 | 1.47 |
| 2013 | -0.04 | -0.77 | -1.84 | -0.46 | -2.64 | -0.82 | -1.60 |
| 2014 | -0.12 | -0.62 | -1.33 | -0.57 | -1.99 | -0.76 | -1.30 |
| 2015 | -0.50 | 0.13 | -0.50 | 0.08 | -1.20 | -0.10 | -0.57 |
| 2016 | 0.85 | 2.20 | 1.45 | 2.12 | 0.62 | 2.07 | 1.51 |
| 2017 | 0.36 | 1.12 | 0.20 | 1.04 | -0.79 | 0.98 | 0.31 |
| 2018 | -0.42 | -0.07 | -0.92 | 0.29 | -1.42 | -0.12 | -0.73 |
| 2019 | 0.55 | 1.62 | 0.93 | 1.24 | -0.13 | 1.53 | 1.00 |
| 2020 | 0.04 | 1.20 | 0.93 | 1.43 | 0.95 | 1.10 | 0.88 |
| 2021 | -0.20 | 1.18 | 0.71 | 0.74 | -0.13 | 1.37 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.80

- Top 1% of name-days: 68% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.04% against 2.90%).
- Against the market: long side 1.43% a year (Sharpe 0.70), short side 1.47% (Sharpe 0.77; positive = its names lagged the market); long share 49%. Raw: long 9.27%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.87% | 0.67 | 0.35 |
| mid | 35% | 1.02% | 0.73 | 0.34 |
| high | 35% | 1.01% | 0.61 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.051% | 1.7% | 2055 |
| TGI@2004-01-02 | TGI | 0.043% | 1.5% | 2517 |
| INGN@2014-02-14 | INGN | -0.037% | -1.3% | 1616 |
| AMC@2013-12-18 | AMC | -0.037% | -1.3% | 1491 |
| PTCT@2013-06-20 | PTCT | 0.035% | 1.2% | 1826 |
| BOOT@2014-10-30 | BOOT | -0.035% | -1.2% | 1471 |
| IDIX@2004-07-22 |  | -0.033% | -1.1% | 308 |
| MRTX@2013-07-15 | MRTX | -0.033% | -1.1% | 1091 |
| GBX@2004-01-02 | GBX | 0.033% | 1.1% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.032% | -1.1% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00126 | 281.1% | -0.3552% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2887% | -1.0% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00124 | 229.0% | -0.2845% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00122 | 170.8% | 0.2082% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1908% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1899% | -0.7% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00232 | 78.6% | -0.1823% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1670% | -0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1632% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00127 | 119.6% | 0.1514% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.17% against 3.05%).
- Against the market: long side 1.45% a year (Sharpe 0.67), short side 1.59% (Sharpe 0.79; positive = its names lagged the market); long share 48%. Raw: long 9.30%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.86% | 0.64 | 0.35 |
| mid | 38% | 1.15% | 0.77 | 0.34 |
| high | 34% | 1.03% | 0.61 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.046% | 1.5% | 2055 |
| TGI@2004-01-02 | TGI | 0.043% | 1.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.040% | 1.3% | 1826 |
| PCR@2004-01-02 | TPC | 0.037% | 1.2% | 2517 |
| AMC@2013-12-18 | AMC | -0.036% | -1.2% | 1491 |
| CYTK@2004-04-29 | CYTK | 0.035% | 1.1% | 1321 |
| BOOT@2014-10-30 | BOOT | -0.034% | -1.1% | 1471 |
| GBX@2004-01-02 | GBX | 0.034% | 1.1% | 2517 |
| INGN@2014-02-14 | INGN | -0.032% | -1.1% | 1616 |
| VECO@2004-01-02 | VECO | 0.031% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00115 | 281.1% | -0.3220% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2406% | -0.8% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00094 | 229.0% | -0.2151% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00120 | 170.8% | 0.2049% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1839% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00141 | 130.4% | 0.1837% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00138 | 119.6% | 0.1646% | 0.5% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00200 | 78.6% | -0.1570% | -0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00279 | 55.7% | -0.1554% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00073 | 199.7% | -0.1456% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.08 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **2,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
