# r2_pa3_voltime_resid_s

Minus the 60-session OU s-score of the PCA residual (15 frozen eigenportfolios, rebuilt every 21 sessions) of returns in trading time, x min(Vbar10 / dv, 3); bars to t-1.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.08 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.37 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.13 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.15 | 1.02 |
| residual Sharpe after momentum and reversal | 1.08 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.17 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.02 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.79 |
| Sharpe, gross, best-net half-life | 1.20 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.25 |
| best-net half-life | 5 | 10 |
| style R² | 0.28 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.31 | **1.08** | -0.02 | 0.23 | 0.30 |
| unsmoothed (h0) | 1.15 | 0.85 | -0.00 | 0.28 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.28 | -0.01 | -0.09 | 0.06 | 0.16 | -0.08 | -0.45 | 0.03 | -0.17 | 0.07 | 0.15 | 0.12 | 0.12 | 0.01 | 0.28 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 1.15 | -2.62% | 4.35% | 34.5% |
| 2 | -0.09 | 1.31 | -0.14% | 1.97% | 15.6% |
| 5 | 0.14 | 1.20 | 0.22% | 1.40% | 11.1% |
| 10 | 0.11 | 0.98 | 0.18% | 1.14% | 9.1% |
| 20 | 0.03 | 0.75 | 0.05% | 0.98% | 7.8% |
| 40 | -0.02 | 0.58 | -0.03% | 0.85% | 6.8% |
| 60 | -0.03 | 0.51 | -0.05% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.13 | 0.16 | 0.16 | 0.15 | 0.13 | 0.11 | 0.11 | 0.09 | 0.12 | 0.12 | 0.07 | 0.06 | 0.01 | 0.02 | 0.02 | 0.01 | -0.04 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.66 | -1.35 | 0.58 | -3.61 | 1.05 | -0.39 |
| 2013 | 0.23 | 1.57 | -0.86 | 1.72 | -3.15 | 1.01 | -0.80 |
| 2014 | 0.20 | 0.84 | -1.00 | 0.78 | -2.94 | 0.49 | -0.86 |
| 2015 | 0.20 | 1.86 | -0.05 | 1.82 | -2.07 | 1.32 | -0.06 |
| 2016 | -0.18 | 0.69 | -1.02 | 0.36 | -3.16 | 1.15 | -0.13 |
| 2017 | 0.40 | 2.40 | 0.16 | 2.26 | -2.55 | 2.56 | 0.96 |
| 2018 | 0.29 | 1.75 | 0.03 | 2.49 | -1.10 | 1.18 | -0.11 |
| 2019 | -0.34 | 0.46 | -1.39 | -0.43 | -4.30 | 0.74 | -0.59 |
| 2020 | 0.11 | 1.28 | 0.61 | 1.30 | 0.11 | 1.01 | 0.49 |
| 2021 | 0.01 | 2.92 | 1.62 | 2.16 | -0.33 | 2.81 | 1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.31

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.09% against 2.08%).
- Against the market: long side 0.97% a year (Sharpe 1.14), short side 1.11% (Sharpe 1.29; positive = its names lagged the market); long share 46%. Raw: long 8.85%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.52% | 0.55 | 0.34 |
| mid | 43% | 0.90% | 1.12 | 0.33 |
| high | 32% | 0.67% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.030% | 1.4% | 1319 |
| WRLD@2004-01-02 | WRLD | 0.030% | 1.4% | 2517 |
| TGI@2004-01-02 | TGI | 0.028% | 1.3% | 2509 |
| WATT@2014-03-28 | WATT | 0.027% | 1.3% | 669 |
| INSM@2004-01-02 | INSM | 0.026% | 1.3% | 2054 |
| SNCR@2006-06-15 | SNCR | -0.025% | -1.2% | 1606 |
| OMER@2009-10-08 | OMER | -0.025% | -1.2% | 1742 |
| PTCT@2013-06-20 | PTCT | 0.025% | 1.2% | 1825 |
| GEB@2004-01-02 | INO | -0.024% | -1.1% | 1305 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2859% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00090 | 168.1% | 0.1515% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1453% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1354% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1343% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00096 | 140.1% | 0.1339% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 130.4% | 0.1315% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1187% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00059 | 199.7% | -0.1179% | -0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00114 | 92.6% | -0.1058% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.15

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.01% against 1.98%).
- Against the market: long side 0.98% a year (Sharpe 1.07), short side 1.00% (Sharpe 1.08; positive = its names lagged the market); long share 49%. Raw: long 8.86%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.47% | 0.49 | 0.34 |
| mid | 40% | 0.80% | 0.99 | 0.33 |
| high | 36% | 0.71% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.035% | 1.7% | 1312 |
| SNCR@2006-06-15 | SNCR | -0.032% | -1.6% | 1600 |
| WATT@2014-03-28 | WATT | 0.026% | 1.3% | 666 |
| GEB@2004-01-02 | INO | -0.026% | -1.3% | 1305 |
| TEX@2004-01-02 | TEX | 0.026% | 1.3% | 2474 |
| TGI@2004-01-02 | TGI | 0.025% | 1.3% | 2465 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.2% | 1632 |
| OMER@2009-10-08 | OMER | -0.024% | -1.2% | 1735 |
| CLVS@2011-11-16 | CLVS | 0.023% | 1.2% | 1904 |
| TRUP@2014-07-18 | TRUP | -0.023% | -1.1% | 935 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2702% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1621% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00063 | 199.7% | -0.1261% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00083 | 151.2% | -0.1253% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1244% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1234% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1179% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00081 | 134.8% | -0.1096% | -0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00111 | 96.0% | -0.1069% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1062% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.06 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **9,340**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
