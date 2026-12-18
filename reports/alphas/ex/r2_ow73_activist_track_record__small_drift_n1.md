# r2_ow73_activist_track_record__small_drift_n1

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, drift record, n >= 1.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.40 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.47 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 57% / 103% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.12 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0484 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / 0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.46 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.36 | 0.38 |
| residual Sharpe after momentum and reversal | 0.40 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.50 |
| rank IC x 100 | -0.22 | -0.21 |
| IC t-stat | -1.12 | -1.25 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.13 |
| Sharpe, gross, best-net half-life | 0.44 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.40** | 0.07 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.36 | 0.31 | 0.09 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | 0.00 | 0.02 | 0.00 | -0.01 | 0.05 | -0.04 | -0.03 | 0.02 | -0.03 | 0.01 | 0.01 | 0.06 | -0.02 | 0.02 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.36 | 1.60% | 0.77% | 6.1% |
| 2 | 0.28 | 0.40 | 2.00% | 0.62% | 5.0% |
| 5 | 0.25 | 0.36 | 1.81% | 0.56% | 4.4% |
| 10 | 0.26 | 0.36 | 1.82% | 0.51% | 4.1% |
| 20 | 0.31 | 0.42 | 2.10% | 0.47% | 3.8% |
| 40 | 0.33 | 0.44 | 2.03% | 0.44% | 3.5% |
| 60 | 0.29 | 0.41 | 1.69% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.17 | -0.22 | -0.21 | -0.13 | -0.16 | -0.11 | -0.10 | -0.12 | -0.15 | -0.20 | -0.19 | -0.18 | -0.17 | -0.20 | -0.25 | -0.24 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.77 | 0.03 | -0.07 | -0.23 | -0.36 | 0.03 | -0.07 |
| 2013 | -0.39 | -1.08 | -1.20 | -0.03 | -0.20 | -1.08 | -1.20 |
| 2014 | -0.30 | 0.49 | 0.35 | -0.16 | -0.32 | 0.49 | 0.35 |
| 2015 | 0.14 | -0.19 | -0.30 | 0.58 | 0.42 | -0.19 | -0.30 |
| 2016 | -0.70 | 0.96 | 0.86 | 0.76 | 0.65 | 0.96 | 0.86 |
| 2017 | 0.32 | 0.80 | 0.70 | 1.38 | 1.25 | 0.80 | 0.70 |
| 2018 | -0.94 | 0.96 | 0.82 | 0.04 | -0.13 | 0.96 | 0.82 |
| 2019 | -0.31 | 1.27 | 1.17 | 0.26 | 0.11 | 1.27 | 1.17 |
| 2020 | -0.88 | 0.70 | 0.60 | 0.16 | 0.04 | 0.70 | 0.60 |
| 2021 | 0.10 | 0.04 | -0.09 | 0.67 | 0.48 | 0.04 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: 193% of the gross P&L (57% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.76% against 2.72%).
- Against the market: long side 2.09% a year (Sharpe 0.41), short side 0.65% (Sharpe 0.15; positive = its names lagged the market); long share 76%. Raw: long 9.87%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.13% | -0.02 | 0.47 |
| mid | 119% | 3.23% | 0.71 | 0.35 |
| high | -14% | -0.37% | -0.36 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSOD@2011-03-17 |  | 0.627% | 23.0% | 2392 |
| EVH@2015-06-05 | EVH | 0.483% | 17.7% | 1300 |
| FTK@2005-07-27 | FTK | 0.456% | 16.8% | 1447 |
| BLOX@2012-04-20 |  | 0.450% | 16.5% | 905 |
| BETR@2015-08-05 |  | 0.440% | 16.2% | 356 |
| BCRX@2004-01-02 | BCRX | -0.432% | -15.9% | 987 |
| AEGR@2010-10-22 | AEGR | -0.423% | -15.6% | 817 |
| TEN@2004-01-02 | TEN | 0.412% | 15.1% | 2181 |
| LOCK@2012-10-03 |  | 0.405% | 14.9% | 859 |
| REZI@2018-10-29 | REZI | 0.397% | 14.6% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.05549 | 71.6% | 3.9712% | 14.6% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.05419 | -71.0% | -3.8483% | -14.2% |  |
| 2020-09-24 | GLNG@2004-01-02 | GLNG | -0.07138 | -32.3% | 2.3088% | 8.5% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | -0.05169 | -42.4% | 2.1893% | 8.1% |  |
| 2016-03-16 | FTK@2005-07-27 | FTK | 0.13413 | 12.7% | 1.7054% | 6.3% |  |
| 2012-07-16 | PRX@2004-01-02 | PRX | 0.04463 | 36.7% | 1.6372% | 6.0% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.05695 | -28.2% | 1.6044% | 5.9% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.05164 | 30.9% | 1.5963% | 5.9% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.06995 | 22.8% | -1.5940% | -5.9% |  |
| 2016-09-19 | BLOX@2012-04-20 | BLOX | 0.10214 | 15.4% | 1.5749% | 5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 201% of the gross P&L (58% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.89% against 2.62%).
- Against the market: long side 2.28% a year (Sharpe 0.36), short side 0.28% (Sharpe 0.05; positive = its names lagged the market); long share 89%. Raw: long 10.13%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.33% | -0.05 | 0.44 |
| mid | 135% | 3.52% | 0.61 | 0.36 |
| high | -22% | -0.58% | -0.55 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSOD@2011-03-17 |  | 1.163% | 44.4% | 2392 |
| BLOX@2012-04-20 |  | 0.679% | 25.9% | 905 |
| GLNG@2004-01-02 | GLNG | -0.623% | -23.8% | 2517 |
| BCRX@2004-01-02 | BCRX | -0.621% | -23.7% | 987 |
| BETR@2015-08-05 |  | 0.473% | 18.1% | 356 |
| LOCK@2012-10-03 |  | 0.463% | 17.7% | 859 |
| EVH@2015-06-05 | EVH | 0.431% | 16.5% | 1300 |
| GDOT@2010-07-22 | GDOT | 0.423% | 16.2% | 2517 |
| GMS@2016-05-26 | GMS | -0.419% | -16.0% | 1090 |
| CSU@2004-01-02 | CSU | 0.400% | 15.3% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.07469 | -71.0% | -5.3035% | -20.3% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.19714 | 24.4% | 4.8029% | 18.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.06337 | 71.6% | 4.5353% | 17.3% |  |
| 2014-08-08 | MED@2004-01-02 | MED | -0.26671 | -9.8% | 2.6211% | 10.0% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.10642 | 22.8% | -2.4253% | -9.3% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.08687 | 26.5% | -2.3007% | -8.8% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.07909 | -28.2% | 2.2283% | 8.5% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.05507 | -38.1% | -2.0971% | -8.0% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.09740 | 20.7% | 2.0167% | 7.7% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.13941 | 14.4% | -2.0057% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.36 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **66,257**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
