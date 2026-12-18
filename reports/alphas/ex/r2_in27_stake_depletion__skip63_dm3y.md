# r2_in27_stake_depletion__skip63_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: sales with K in (t - 252, t - 63] only (doubt clause); score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.68 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.19 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 264% / 12% / 31% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -3.20 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0022 / -3.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.44 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.12 | 0.30 |
| residual Sharpe after momentum and reversal | 0.68 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.37 |
| rank IC x 100 | -0.21 | -0.19 |
| IC t-stat | -3.20 | -2.42 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.95 |
| Sharpe, gross, best-net half-life | 0.28 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.41 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **0.68** | -0.18 | -0.02 | 0.35 |
| unsmoothed (h0) | 0.12 | 0.54 | -0.19 | -0.03 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | -0.19 | 0.01 | 0.01 | -0.01 | -0.56 | 0.03 | -0.44 | 0.05 | 0.25 | 0.28 | 0.24 | 0.27 | -0.26 | 0.41 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.12 | -0.57% | 0.48% | 3.8% |
| 2 | -0.29 | 0.17 | -0.39% | 0.37% | 2.9% |
| 5 | -0.23 | 0.20 | -0.31% | 0.33% | 2.6% |
| 10 | -0.18 | 0.23 | -0.24% | 0.31% | 2.5% |
| 20 | -0.11 | 0.29 | -0.15% | 0.29% | 2.3% |
| 40 | -0.10 | 0.28 | -0.14% | 0.28% | 2.2% |
| 60 | -0.13 | 0.25 | -0.18% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.19 | -0.18 | -0.17 | -0.18 | -0.16 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.16 | -0.17 | -0.16 | -0.16 | -0.15 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.12 | -0.70 | -0.33 | -1.09 | 0.21 | -0.34 |
| 2013 | -0.19 | -1.07 | -1.61 | -0.87 | -1.64 | -1.15 | -1.67 |
| 2014 | -0.24 | -0.40 | -0.93 | -1.07 | -1.82 | -0.11 | -0.61 |
| 2015 | -0.43 | -0.20 | -0.53 | -0.25 | -0.71 | -0.31 | -0.63 |
| 2016 | 0.16 | 1.60 | 1.24 | 1.60 | 1.07 | 1.72 | 1.39 |
| 2017 | -0.36 | -0.90 | -1.35 | -0.95 | -1.57 | -0.94 | -1.39 |
| 2018 | -0.16 | 0.82 | 0.41 | 0.69 | 0.13 | 0.54 | 0.15 |
| 2019 | -0.12 | 0.95 | 0.59 | 0.70 | 0.23 | 0.96 | 0.61 |
| 2020 | -0.36 | 0.24 | -0.12 | 0.19 | -0.22 | -0.02 | -0.39 |
| 2021 | -0.14 | 0.90 | 0.53 | 0.44 | -0.08 | 0.93 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: 264% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.24% against 0.39%).
- Against the market: long side 0.69% a year (Sharpe 0.94), short side -0.30% (Sharpe -0.30; positive = its names lagged the market); long share 176%. Raw: long 8.55%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.28% | 0.42 | 0.31 |
| mid | -33% | -0.13% | -0.16 | 0.33 |
| high | 61% | 0.24% | 0.35 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.043% | -10.9% | 1824 |
| MSTR@2004-01-02 | MSTR | 0.037% | 9.5% | 2467 |
| SOLR@2008-07-24 |  | 0.036% | 9.0% | 506 |
| NVAX@2004-01-02 | NVAX | -0.034% | -8.6% | 985 |
| EVH@2015-06-05 | EVH | 0.032% | 8.1% | 1172 |
| UNFI@2004-01-02 | UNFI | 0.032% | 8.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.032% | 8.0% | 1666 |
| OYOG@2004-01-02 | GEOS | -0.031% | -7.8% | 1298 |
| ITMN@2004-01-02 |  | 0.030% | 7.7% | 691 |
| IRTC@2016-10-20 | IRTC | 0.030% | 7.6% | 826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00142 | 170.8% | 0.2420% | 6.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00145 | 120.1% | 0.1739% | 4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00118 | 146.0% | -0.1720% | -4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1666% | 4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1641% | -4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1503% | 3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1257% | 3.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00129 | 96.0% | 0.1238% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00041 | 295.4% | 0.1226% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00102 | 119.6% | -0.1218% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 585% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against 0.16%).
- Against the market: long side 0.51% a year (Sharpe 0.69), short side -0.35% (Sharpe -0.33; positive = its names lagged the market); long share 321%. Raw: long 8.37%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 146% | 0.23% | 0.34 | 0.31 |
| mid | -133% | -0.21% | -0.27 | 0.33 |
| high | 87% | 0.14% | 0.19 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.046% | -29.0% | 1824 |
| UNFI@2004-01-02 | UNFI | 0.036% | 22.8% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.035% | 22.3% | 2427 |
| EVH@2015-06-05 | EVH | 0.033% | 21.2% | 1172 |
| NVAX@2004-01-02 | NVAX | -0.033% | -21.0% | 985 |
| SOLR@2008-07-24 |  | 0.032% | 20.3% | 506 |
| VRX@2004-01-02 | BHC | 0.032% | 20.1% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.032% | 20.1% | 1666 |
| OYOG@2004-01-02 | GEOS | -0.030% | -19.1% | 1298 |
| GPAC@2015-10-29 | PRPL | -0.030% | -19.1% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2064% | 13.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1796% | -11.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00103 | 168.1% | -0.1728% | -11.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00133 | 120.1% | 0.1596% | 10.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00079 | 199.7% | 0.1587% | 10.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1404% | 9.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1300% | 8.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00091 | 130.0% | 0.1185% | 7.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1157% | 7.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00096 | 119.6% | -0.1148% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.36 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **65,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
