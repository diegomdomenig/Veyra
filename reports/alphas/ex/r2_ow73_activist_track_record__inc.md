# r2_ow73_activist_track_record__inc

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; OW70-style 13D/A increases (+1 pct point) only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.03 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.02 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -400% / 59% / -576% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.68% / 1.85% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.16 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.01 | -0.17 |
| residual Sharpe after momentum and reversal | 0.03 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.21 |
| rank IC x 100 | 0.33 | 0.32 |
| IC t-stat | 1.74 | 2.07 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.55 |
| Sharpe, gross, best-net half-life | 0.03 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.27 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.03 | **0.03** | 0.08 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.01 | 0.02 | 0.08 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.03 | -0.00 | -0.01 | -0.01 | 0.06 | 0.06 | -0.01 | 0.04 | 0.01 | 0.00 | 0.03 | 0.00 | -0.00 | 0.01 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.01 | -0.88% | 0.71% | 5.7% |
| 2 | -0.11 | 0.03 | -0.64% | 0.57% | 4.6% |
| 5 | -0.12 | 0.02 | -0.67% | 0.52% | 4.1% |
| 10 | -0.12 | 0.01 | -0.67% | 0.48% | 3.8% |
| 20 | -0.14 | -0.01 | -0.73% | 0.45% | 3.5% |
| 40 | -0.21 | -0.08 | -1.08% | 0.42% | 3.3% |
| 60 | -0.24 | -0.11 | -1.18% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.30 | 0.31 | 0.28 | 0.28 | 0.23 | 0.21 | 0.18 | 0.17 | 0.19 | 0.20 | 0.21 | 0.25 | 0.29 | 0.31 | 0.29 | 0.28 | 0.29 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.18 | 1.97 | 2.05 | 1.81 | 2.18 | 1.97 |
| 2013 | 0.36 | -2.05 | -2.25 | -2.07 | -2.30 | -2.05 | -2.25 |
| 2014 | -0.27 | 1.28 | 1.08 | 1.46 | 1.23 | 1.28 | 1.08 |
| 2015 | 0.28 | 0.07 | -0.06 | -0.09 | -0.24 | 0.07 | -0.06 |
| 2016 | -0.58 | 0.82 | 0.68 | 0.85 | 0.68 | 0.82 | 0.68 |
| 2017 | -0.34 | 0.85 | 0.69 | 0.60 | 0.41 | 0.85 | 0.69 |
| 2018 | 0.89 | -1.40 | -1.55 | -1.41 | -1.58 | -1.40 | -1.55 |
| 2019 | 0.66 | -0.16 | -0.30 | -0.14 | -0.31 | -0.16 | -0.30 |
| 2020 | 1.21 | -0.81 | -0.93 | -0.79 | -0.92 | -0.81 | -0.93 |
| 2021 | 0.65 | 0.23 | 0.09 | 0.33 | 0.17 | 0.23 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.03

- Top 1% of name-days: -400% of the gross P&L (59% of the absolute contributions); top 10 names: -576%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.11% against 0.18%).
- Against the market: long side -1.68% a year (Sharpe -0.39), short side 1.85% (Sharpe 0.40; positive = its names lagged the market); long share -990%. Raw: long 6.14%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -974% | -1.77% | -0.46 | 0.32 |
| mid | 1142% | 2.08% | 0.54 | 0.36 |
| high | -68% | -0.12% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBD@2004-01-02 | DBD | 0.675% | 370.4% | 1932 |
| NNBR@2004-02-06 | NNBR | -0.651% | -357.7% | 1153 |
| PLAY@2014-10-10 | PLAY | -0.631% | -346.7% | 1574 |
| TEN@2004-01-02 | TEN | 0.478% | 262.4% | 2181 |
| AEGR@2010-10-22 | AEGR | -0.454% | -249.2% | 817 |
| STCK@2013-08-09 |  | -0.435% | -238.9% | 964 |
| AKAO@2014-03-12 | AKAO | -0.401% | -220.3% | 419 |
| NAV@2004-01-02 |  | 0.386% | 212.1% | 2411 |
| SPWRA@2008-09-30 | SPWR | -0.385% | -211.5% | 2331 |
| BLMN@2012-08-08 | BLMN | 0.371% | 203.6% | 2120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.04055 | 46.8% | 1.8973% | 104.3% |  |
| 2020-11-09 | PLAY@2014-10-10 | PLAY | -0.05391 | 33.3% | -1.7952% | -98.7% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | 0.04954 | -35.9% | -1.7769% | -97.7% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.04678 | -37.9% | 1.7723% | 97.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03437 | -51.5% | 1.7685% | 97.2% |  |
| 2015-06-30 | RCAP@2013-06-05 | RCAP | -0.06062 | 28.1% | -1.7031% | -93.6% |  |
| 2020-12-09 | CATM@2007-12-11 | CATM | -0.05160 | 31.9% | -1.6436% | -90.4% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.04184 | -37.6% | 1.5730% | 86.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03731 | -41.2% | 1.5372% | 84.5% |  |
| 2015-07-01 | BWC@2010-08-02 | BWXT | 0.06020 | -25.5% | -1.5325% | -84.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -973% of the gross P&L (60% of the absolute contributions); top 10 names: -2155%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.21% against 0.08%).
- Against the market: long side -1.70% a year (Sharpe -0.39), short side 1.77% (Sharpe 0.38; positive = its names lagged the market); long share -2385%. Raw: long 6.12%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2239% | -1.87% | -0.48 | 0.32 |
| mid | 2441% | 2.03% | 0.52 | 0.36 |
| high | -102% | -0.08% | -0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBD@2004-01-02 | DBD | 0.662% | 793.7% | 1932 |
| PLAY@2014-10-10 | PLAY | -0.633% | -759.7% | 1574 |
| NNBR@2004-02-06 | NNBR | -0.616% | -739.5% | 1153 |
| TEN@2004-01-02 | TEN | 0.448% | 537.4% | 2181 |
| AEGR@2010-10-22 | AEGR | -0.444% | -533.1% | 817 |
| STCK@2013-08-09 |  | -0.429% | -514.0% | 964 |
| AKAO@2014-03-12 | AKAO | -0.407% | -488.2% | 419 |
| NAV@2004-01-02 |  | 0.396% | 474.9% | 2411 |
| SPWRA@2008-09-30 | SPWR | -0.396% | -474.6% | 2331 |
| DGIT@2004-01-02 |  | -0.377% | -452.0% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.04303 | 46.8% | 2.0136% | 241.8% |  |
| 2020-11-09 | PLAY@2014-10-10 | PLAY | -0.05359 | 33.3% | -1.7846% | -214.3% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | 0.04955 | -35.9% | -1.7774% | -213.5% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.04679 | -37.9% | 1.7727% | 212.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.03435 | -51.5% | 1.7677% | 212.3% |  |
| 2020-12-09 | CATM@2007-12-11 | CATM | -0.05469 | 31.9% | -1.7420% | -209.2% |  |
| 2015-06-30 | RCAP@2013-06-05 | RCAP | -0.06011 | 28.1% | -1.6888% | -202.8% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | -0.03949 | -39.7% | 1.5685% | 188.4% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03720 | -41.2% | 1.5326% | 184.1% |  |
| 2015-07-01 | BWC@2010-08-02 | BWXT | 0.05984 | -25.5% | -1.5235% | -183.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.34 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **64,962**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
