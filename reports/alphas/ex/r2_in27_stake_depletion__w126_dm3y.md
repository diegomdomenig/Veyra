# r2_in27_stake_depletion__w126_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 126 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 335% / 12% / 27% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0022 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.35 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.16 | 0.34 |
| residual Sharpe after momentum and reversal | 0.68 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.34 |
| rank IC x 100 | -0.19 | -0.18 |
| IC t-stat | -2.66 | -2.18 |
| P&L t-stat, gross, unsmoothed | 0.56 | 1.19 |
| Sharpe, gross, best-net half-life | 0.17 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.08 |
| best-net half-life | 40 | 60 |
| style R² | 0.54 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.17 | **0.68** | -0.26 | -0.00 | 0.55 |
| unsmoothed (h0) | 0.16 | 0.61 | -0.25 | 0.02 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.04 | -0.19 | 0.06 | 0.02 | 0.03 | -0.72 | 0.01 | -0.24 | -0.10 | 0.22 | 0.23 | 0.20 | 0.20 | -0.21 | 0.54 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.16 | -0.52% | 0.51% | 4.1% |
| 2 | -0.28 | 0.14 | -0.42% | 0.39% | 3.1% |
| 5 | -0.24 | 0.15 | -0.37% | 0.35% | 2.8% |
| 10 | -0.21 | 0.16 | -0.33% | 0.33% | 2.6% |
| 20 | -0.19 | 0.17 | -0.30% | 0.31% | 2.4% |
| 40 | -0.17 | 0.17 | -0.27% | 0.29% | 2.3% |
| 60 | -0.17 | 0.16 | -0.28% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.20 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.20 | -0.20 | -0.19 | -0.18 | -0.19 | -0.19 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.28 | -0.14 | 1.09 | 0.48 | 0.28 | -0.14 |
| 2013 | -0.34 | -0.75 | -1.19 | -0.39 | -1.05 | -0.75 | -1.19 |
| 2014 | 0.10 | 0.16 | -0.32 | 0.43 | -0.35 | 0.16 | -0.32 |
| 2015 | -0.49 | 0.09 | -0.24 | 0.04 | -0.46 | 0.09 | -0.24 |
| 2016 | 0.25 | 1.48 | 1.08 | 2.21 | 1.56 | 1.48 | 1.08 |
| 2017 | -0.39 | -0.31 | -0.69 | -0.34 | -0.94 | -0.31 | -0.69 |
| 2018 | -0.54 | 0.22 | -0.14 | -0.63 | -1.16 | 0.22 | -0.14 |
| 2019 | 0.00 | 0.80 | 0.45 | 0.79 | 0.28 | 0.80 | 0.45 |
| 2020 | -0.39 | -0.03 | -0.27 | -0.23 | -0.54 | -0.03 | -0.27 |
| 2021 | -0.14 | -0.02 | -0.34 | -0.44 | -0.94 | -0.02 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.17

- Top 1% of name-days: 335% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.25% against 0.27%).
- Against the market: long side 0.70% a year (Sharpe 0.84), short side -0.41% (Sharpe -0.36; positive = its names lagged the market); long share 241%. Raw: long 8.55%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 0.25% | 0.35 | 0.31 |
| mid | -13% | -0.03% | -0.04 | 0.33 |
| high | 21% | 0.06% | 0.07 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.041% | -15.1% | 985 |
| SOLR@2008-07-24 |  | 0.041% | 15.1% | 506 |
| EHTH@2006-10-13 | EHTH | -0.038% | -13.7% | 1824 |
| FSLR@2006-11-17 | FSLR | 0.038% | 13.7% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.037% | 13.6% | 1584 |
| VRX@2004-01-02 | BHC | 0.037% | 13.4% | 2517 |
| COUP@2016-10-06 | COUP | -0.031% | -11.2% | 835 |
| AVM@2004-01-02 |  | 0.030% | 11.1% | 2244 |
| FPRX@2013-09-18 | FPRX | -0.029% | -10.8% | 1036 |
| EVH@2015-06-05 | EVH | 0.029% | 10.5% | 1172 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00113 | 199.7% | -0.2264% | -8.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00158 | 140.1% | -0.2209% | -8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00126 | 168.1% | -0.2120% | -7.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00150 | 120.1% | 0.1796% | 6.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1671% | 6.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00105 | 146.0% | -0.1529% | -5.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00138 | 96.0% | 0.1321% | 4.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00146 | -86.4% | 0.1261% | 4.6% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1228% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1199% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 262% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.24% against 0.24%).
- Against the market: long side 0.62% a year (Sharpe 0.76), short side -0.37% (Sharpe -0.31; positive = its names lagged the market); long share 249%. Raw: long 8.48%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.26% | 0.40 | 0.30 |
| mid | -4% | -0.01% | -0.01 | 0.33 |
| high | -4% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.044% | -18.2% | 985 |
| VEEV@2013-10-16 | VEEV | 0.032% | 13.4% | 1584 |
| VRX@2004-01-02 | BHC | 0.031% | 13.0% | 2517 |
| AVM@2004-01-02 |  | 0.030% | 12.6% | 2244 |
| AEGR@2010-10-22 | AEGR | -0.030% | -12.3% | 817 |
| ENPH@2012-03-30 | ENPH | -0.028% | -11.6% | 989 |
| LEA@2009-11-20 | LEA | 0.026% | 10.8% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.026% | -10.7% | 1300 |
| EHTH@2006-10-13 | EHTH | -0.026% | -10.6% | 1824 |
| FARO@2004-01-02 | FARO | 0.025% | 10.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2017% | -8.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1856% | -7.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00117 | 140.1% | -0.1633% | -6.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00119 | 120.1% | 0.1431% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1414% | 5.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00071 | 170.8% | -0.1212% | -5.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00102 | 114.4% | 0.1170% | 4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00086 | 134.8% | -0.1154% | -4.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00132 | -84.5% | 0.1118% | 4.6% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00083 | 130.0% | 0.1078% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.28 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **64,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
