# r2_ps18_lowvol_move_rev__avperp

PS18 main with av net of the day's move size (cross-sectional OLS of av on |z| each day): thin for its move, not just quiet because nothing happened.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.14 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 17.2% |
| cost-model cost a year | 5.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.79% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.73 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.91 | 0.72 |
| residual Sharpe after momentum and reversal | 0.47 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.75 |
| rank IC x 100 | 0.07 | 0.20 |
| IC t-stat | 0.44 | 1.01 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.12 |
| Sharpe, gross, best-net half-life | 0.55 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.47** | -0.01 | 0.73 | 0.72 |
| unsmoothed (h0) | 0.91 | 0.47 | -0.01 | 0.73 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.03 | -0.12 | 0.07 | 0.25 | -0.44 | -0.54 | -0.15 | -0.31 | 0.22 | 0.32 | 0.22 | 0.22 | -0.09 | 0.63 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.14 | 0.91 | -6.86% | 9.54% | 75.7% |
| 2 | -0.82 | 0.88 | -2.87% | 5.73% | 45.5% |
| 5 | -0.36 | 0.81 | -1.30% | 4.02% | 31.9% |
| 10 | -0.12 | 0.74 | -0.44% | 2.97% | 23.6% |
| 20 | -0.07 | 0.55 | -0.28% | 2.17% | 17.2% |
| 40 | -0.16 | 0.29 | -0.65% | 1.60% | 12.7% |
| 60 | -0.23 | 0.15 | -0.97% | 1.36% | 10.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.01 | -0.09 | -0.17 | -0.10 | 0.01 | -0.17 | -0.22 | -0.17 | 0.02 | 0.17 | 0.04 | -0.13 | -0.16 | -0.07 | 0.01 | 0.01 | 0.05 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 3.56 | -2.89 | 3.56 | -2.89 | 1.99 | 1.00 |
| 2013 | 0.20 | 2.12 | -5.67 | 2.12 | -5.67 | 0.43 | -0.79 |
| 2014 | -0.14 | -0.34 | -5.16 | -0.34 | -5.16 | -0.71 | -1.47 |
| 2015 | 0.25 | 0.93 | -3.23 | 0.93 | -3.23 | -1.11 | -1.72 |
| 2016 | -0.48 | 0.05 | -4.25 | 0.05 | -4.25 | 1.24 | 0.35 |
| 2017 | 0.20 | 1.06 | -4.38 | 1.06 | -4.38 | 0.54 | -0.46 |
| 2018 | 0.15 | 1.17 | -3.73 | 1.17 | -3.73 | -0.07 | -0.94 |
| 2019 | -0.64 | -0.87 | -5.45 | -0.87 | -5.45 | 2.02 | 1.15 |
| 2020 | 0.78 | 2.20 | 0.86 | 2.20 | 0.86 | 0.84 | 0.55 |
| 2021 | -0.32 | 0.19 | -2.21 | 0.19 | -2.21 | 1.13 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.86% against 2.92%).
- Against the market: long side 1.61% a year (Sharpe 0.89), short side 1.32% (Sharpe 0.87; positive = its names lagged the market); long share 55%. Raw: long 9.49%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.89% | 0.70 | 0.34 |
| mid | 39% | 1.14% | 0.84 | 0.33 |
| high | 31% | 0.89% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.031% | -1.1% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.0% | 1740 |
| GCO@2004-01-02 | GCO | 0.027% | 0.9% | 2517 |
| AEOS@2004-01-02 | AEO | 0.027% | 0.9% | 2517 |
| XONE@2013-02-07 |  | -0.026% | -0.9% | 1185 |
| PTEN@2004-01-02 | PTEN | 0.026% | 0.9% | 2096 |
| INSM@2004-01-02 | INSM | 0.025% | 0.9% | 2054 |
| CLVS@2011-11-16 | CLVS | 0.025% | 0.9% | 1913 |
| BAS@2005-12-09 | BAS | 0.024% | 0.8% | 1383 |
| QSII@2004-01-02 | NXGN | 0.024% | 0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2484% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1500% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1291% | 0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00092 | 121.7% | 0.1120% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00074 | 145.0% | 0.1067% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00073 | 146.0% | 0.1065% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00060 | 168.1% | 0.1014% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1010% | 0.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00058 | 172.2% | 0.1007% | 0.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00188 | -51.9% | 0.0976% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.07 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **17,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
