# r2_pr46_lottery_x_cgo__g21

Lot x xr(CGO as of 21 sessions earlier): the overhang without the last month.

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.73 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.96 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 5.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.90 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.51 |
| residual Sharpe after momentum and reversal | 0.73 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.99 |
| rank IC x 100 | 0.29 | 0.30 |
| IC t-stat | 5.16 | 4.96 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.63 |
| Sharpe, gross, best-net half-life | 0.85 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.85 | **0.73** | 0.18 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.54 | 0.32 | 0.13 | 0.04 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | -0.10 | 0.08 | -0.03 | -0.05 | 0.50 | -0.07 | 0.24 | 0.26 | -0.12 | -0.14 | 0.09 | -0.05 | 0.09 | 0.40 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 0.54 | -2.09% | 2.57% | 20.4% |
| 2 | -0.51 | 0.62 | -0.70% | 1.30% | 10.3% |
| 5 | -0.14 | 0.70 | -0.20% | 0.93% | 7.4% |
| 10 | 0.10 | 0.78 | 0.15% | 0.71% | 5.7% |
| 20 | 0.29 | 0.83 | 0.43% | 0.55% | 4.3% |
| 40 | 0.41 | 0.85 | 0.63% | 0.43% | 3.4% |
| 60 | 0.45 | 0.85 | 0.71% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.26 | 0.25 | 0.26 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.29 | 0.28 | 0.29 | 0.29 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.45 | -0.11 | 1.22 | -1.69 | 0.46 | -0.04 |
| 2013 | 0.14 | 0.52 | -0.10 | -0.77 | -3.84 | 0.57 | 0.02 |
| 2014 | 0.30 | -0.51 | -1.07 | 0.52 | -2.01 | -0.13 | -0.64 |
| 2015 | 0.36 | 1.81 | 1.31 | 0.55 | -1.72 | 1.81 | 1.36 |
| 2016 | 0.36 | 1.34 | 0.81 | 1.38 | -1.09 | 1.21 | 0.74 |
| 2017 | 0.18 | 1.18 | 0.69 | 0.53 | -1.88 | 1.16 | 0.72 |
| 2018 | 0.43 | 1.63 | 1.11 | 0.92 | -1.67 | 1.57 | 1.11 |
| 2019 | 0.30 | 0.85 | 0.39 | 1.73 | -0.81 | 0.73 | 0.31 |
| 2020 | 0.14 | 0.59 | 0.26 | -0.09 | -1.41 | 0.58 | 0.27 |
| 2021 | 0.41 | 0.92 | 0.61 | 0.33 | -1.19 | 0.87 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.85

- Top 1% of name-days: -80% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.42% against 1.31%).
- Against the market: long side 0.79% a year (Sharpe 0.84), short side 0.50% (Sharpe 0.53; positive = its names lagged the market); long share 61%. Raw: long 8.67%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.32% | 0.25 | 0.34 |
| mid | 53% | 0.70% | 0.77 | 0.32 |
| high | 22% | 0.29% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.046% | -3.5% | 1560 |
| RNG@2013-09-27 | RNG | 0.043% | 3.3% | 1435 |
| GME@2004-01-02 | GME | -0.043% | -3.3% | 2285 |
| GNRC@2010-02-11 | GNRC | 0.036% | 2.7% | 2400 |
| CONN@2004-01-02 | CONN | 0.036% | 2.7% | 1970 |
| ARWR@2004-09-03 | ARWR | 0.035% | 2.7% | 1250 |
| AMC@2013-12-18 | AMC | -0.035% | -2.6% | 1310 |
| ODFL@2004-01-02 | ODFL | -0.034% | -2.6% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.5% | 636 |
| PACB@2010-10-27 | PACB | 0.032% | 2.4% | 699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00141 | 230.9% | -0.3258% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2260% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00208 | 98.0% | 0.2034% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00118 | 145.0% | 0.1704% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1684% | -1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00169 | 95.1% | -0.1604% | -1.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00181 | 83.4% | 0.1512% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00139 | 95.2% | -0.1322% | -1.0% |  |
| 2018-04-19 | ACET@2004-01-02 | ACET | -0.00206 | -64.1% | 0.1320% | 1.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00151 | 86.9% | -0.1313% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -151% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.83% against 0.73%).
- Against the market: long side 0.60% a year (Sharpe 0.75), short side 0.12% (Sharpe 0.14; positive = its names lagged the market); long share 83%. Raw: long 8.48%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.12% | 0.11 | 0.34 |
| mid | 84% | 0.61% | 0.81 | 0.33 |
| high | -1% | -0.01% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.032% | -4.4% | 1415 |
| BKS@2004-01-02 | BKS | -0.030% | -4.1% | 1654 |
| ANGI@2011-11-17 | ANGI | -0.029% | -4.0% | 1853 |
| RETA@2016-05-26 | RETA | 0.029% | 4.0% | 660 |
| OKE@2004-01-02 | OKE | 0.029% | 4.0% | 2517 |
| RUBI@2014-04-02 | MGNI | 0.029% | 4.0% | 763 |
| VVUS@2004-01-02 | VVUS | 0.028% | 3.9% | 627 |
| OFG@2004-01-02 | OFG | 0.028% | 3.9% | 2517 |
| AXK@2004-01-02 | AXDX | -0.028% | -3.8% | 1121 |
| ACAD@2004-05-27 | ACAD | -0.028% | -3.8% | 2064 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00125 | 230.9% | -0.2883% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2232% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1656% | 2.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00128 | 112.4% | -0.1444% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00139 | 98.0% | 0.1365% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1312% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1301% | -1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00144 | 85.3% | 0.1232% | 1.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1180% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1155% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.43 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **28,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
