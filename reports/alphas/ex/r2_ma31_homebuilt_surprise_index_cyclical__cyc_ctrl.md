# r2_ma31_homebuilt_surprise_index_cyclical__cyc_ctrl

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: control: the cyclical exposure alone, always long.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.22 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 11% / 34% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.78 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.78% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.30 | 0.22 |
| residual Sharpe after momentum and reversal | -0.22 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | 0.20 |
| rank IC x 100 | -0.23 | -0.38 |
| IC t-stat | -1.78 | -1.71 |
| P&L t-stat, gross, unsmoothed | -0.92 | 0.69 |
| Sharpe, gross, best-net half-life | -0.31 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | 0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.32 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.30 | **-0.22** | -0.16 | 0.02 | 0.14 |
| unsmoothed (h0) | -0.30 | -0.22 | -0.16 | 0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.23 | -0.12 | 0.07 | -0.16 | 0.04 | -0.33 | -0.07 | -0.31 | 0.05 | 0.21 | 0.35 | 0.31 | 0.32 | -0.20 | 0.32 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.30 | -1.23% | 0.39% | 3.1% |
| 2 | -0.60 | -0.31 | -1.17% | 0.31% | 2.5% |
| 5 | -0.62 | -0.34 | -1.19% | 0.29% | 2.3% |
| 10 | -0.64 | -0.37 | -1.23% | 0.27% | 2.1% |
| 20 | -0.68 | -0.41 | -1.30% | 0.25% | 2.0% |
| 40 | -0.73 | -0.47 | -1.41% | 0.24% | 1.9% |
| 60 | -0.75 | -0.50 | -1.47% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.22 | -0.23 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.23 | -0.23 | -0.23 | -0.24 | -0.25 | -0.25 | -0.26 | -0.27 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.39 | -0.04 | 0.39 | -0.04 | 0.33 | -0.05 |
| 2013 | 0.01 | -0.65 | -1.15 | -0.65 | -1.15 | -0.59 | -1.03 |
| 2014 | -0.24 | -0.33 | -0.77 | -0.33 | -0.77 | -0.29 | -0.70 |
| 2015 | -1.39 | -2.16 | -2.42 | -2.16 | -2.42 | -2.17 | -2.41 |
| 2016 | 0.26 | 0.74 | 0.51 | 0.74 | 0.51 | 0.80 | 0.59 |
| 2017 | -0.37 | -1.07 | -1.44 | -1.07 | -1.44 | -1.06 | -1.38 |
| 2018 | -0.27 | -0.64 | -1.04 | -0.64 | -1.04 | -0.61 | -0.97 |
| 2019 | -0.23 | 0.13 | -0.14 | 0.13 | -0.14 | 0.09 | -0.14 |
| 2020 | -0.28 | 0.03 | -0.31 | 0.03 | -0.31 | -0.08 | -0.39 |
| 2021 | -0.01 | 0.14 | -0.23 | 0.14 | -0.23 | 0.13 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.30

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.57% against -0.59%).
- Against the market: long side 0.21% a year (Sharpe 0.17), short side -0.77% (Sharpe -0.68; positive = its names lagged the market); long share -37%. Raw: long 8.06%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | -0.60% | -0.59 | 0.31 |
| mid | -24% | 0.14% | 0.15 | 0.33 |
| high | 23% | -0.14% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | -0.040% | 6.8% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.037% | -6.2% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.036% | 6.1% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.035% | 5.9% | 2517 |
| PCR@2004-01-02 | TPC | 0.034% | -5.8% | 2517 |
| CRVL@2004-01-02 | CRVL | -0.034% | 5.7% | 2517 |
| MCFT@2015-07-17 | MCFT | -0.033% | 5.6% | 438 |
| BYD@2004-01-02 | BYD | -0.032% | 5.3% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.031% | 5.2% | 758 |
| EXAS@2004-01-02 | EXAS | -0.030% | 5.0% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -3.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | -2.7% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1412% | 2.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | -2.1% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | 2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00131 | 88.3% | -0.1155% | 1.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | 1.9% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | 1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00120 | 91.1% | -0.1096% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.06 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **70,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
