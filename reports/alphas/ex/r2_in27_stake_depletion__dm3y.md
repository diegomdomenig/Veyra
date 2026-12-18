# r2_in27_stake_depletion__dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples) (variant e), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.79 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.17 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 291% / 12% / -16% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -2.99 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0023 / -3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.43 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.21 | 0.42 |
| residual Sharpe after momentum and reversal | 0.79 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.38 |
| rank IC x 100 | -0.22 | -0.19 |
| IC t-stat | -2.99 | -2.22 |
| P&L t-stat, gross, unsmoothed | 0.71 | 1.40 |
| Sharpe, gross, best-net half-life | 0.24 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.24 | **0.79** | -0.24 | -0.02 | 0.52 |
| unsmoothed (h0) | 0.21 | 0.82 | -0.26 | -0.02 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.05 | -0.21 | 0.03 | 0.02 | -0.01 | -0.71 | 0.04 | -0.36 | -0.04 | 0.27 | 0.28 | 0.23 | 0.26 | -0.27 | 0.54 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.21 | -0.37% | 0.44% | 3.5% |
| 2 | -0.17 | 0.22 | -0.25% | 0.34% | 2.7% |
| 5 | -0.14 | 0.23 | -0.21% | 0.31% | 2.5% |
| 10 | -0.12 | 0.23 | -0.18% | 0.29% | 2.3% |
| 20 | -0.10 | 0.24 | -0.16% | 0.28% | 2.2% |
| 40 | -0.12 | 0.22 | -0.19% | 0.27% | 2.1% |
| 60 | -0.15 | 0.19 | -0.23% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.22 | -0.22 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.25 | -0.24 | 0.43 | -0.20 | 0.25 | -0.24 |
| 2013 | -0.25 | -0.88 | -1.34 | -0.68 | -1.31 | -0.88 | -1.34 |
| 2014 | -0.12 | -0.22 | -0.72 | -0.38 | -1.05 | -0.22 | -0.72 |
| 2015 | -0.56 | -0.11 | -0.41 | -0.26 | -0.65 | -0.11 | -0.41 |
| 2016 | 0.20 | 1.78 | 1.43 | 1.88 | 1.37 | 1.78 | 1.43 |
| 2017 | -0.40 | -0.76 | -1.18 | -0.64 | -1.21 | -0.76 | -1.18 |
| 2018 | -0.35 | 0.21 | -0.16 | 0.16 | -0.31 | 0.21 | -0.16 |
| 2019 | 0.01 | 1.11 | 0.77 | 1.12 | 0.70 | 1.11 | 0.77 |
| 2020 | -0.38 | 0.07 | -0.20 | 0.08 | -0.22 | 0.07 | -0.20 |
| 2021 | -0.14 | 0.45 | 0.13 | 0.12 | -0.30 | 0.45 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.24

- Top 1% of name-days: 291% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.25% against 0.37%).
- Against the market: long side 0.68% a year (Sharpe 0.88), short side -0.30% (Sharpe -0.27; positive = its names lagged the market); long share 181%. Raw: long 8.53%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.34% | 0.50 | 0.31 |
| mid | -16% | -0.06% | -0.07 | 0.33 |
| high | 25% | 0.09% | 0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.041% | -11.2% | 1824 |
| SOLR@2008-07-24 |  | 0.037% | 10.1% | 506 |
| UNFI@2004-01-02 | UNFI | 0.035% | 9.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.035% | -9.5% | 985 |
| PTCT@2013-06-20 | PTCT | 0.031% | 8.3% | 1666 |
| CHGG@2013-11-13 | CHGG | -0.029% | -7.8% | 1133 |
| VRX@2004-01-02 | BHC | 0.029% | 7.8% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.028% | -7.7% | 695 |
| OAS@2010-06-17 | OAS | -0.028% | -7.6% | 1814 |
| GPAC@2015-10-29 | PRPL | -0.027% | -7.4% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00127 | 146.0% | -0.1849% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00108 | 168.1% | -0.1811% | -4.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00145 | 120.1% | 0.1743% | 4.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1567% | 4.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00144 | -87.3% | 0.1259% | 3.4% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00125 | 96.0% | 0.1202% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1184% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1159% | 3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00086 | 130.0% | 0.1115% | 3.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00128 | -86.4% | 0.1109% | 3.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 267% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.22% against 0.32%).
- Against the market: long side 0.57% a year (Sharpe 0.74), short side -0.25% (Sharpe -0.22; positive = its names lagged the market); long share 179%. Raw: long 8.44%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.36% | 0.53 | 0.31 |
| mid | -14% | -0.04% | -0.05 | 0.33 |
| high | 2% | 0.01% | 0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.044% | -13.6% | 1824 |
| UNFI@2004-01-02 | UNFI | 0.038% | 11.8% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -11.2% | 985 |
| PTCT@2013-06-20 | PTCT | 0.031% | 9.7% | 1666 |
| AVM@2004-01-02 |  | 0.030% | 9.3% | 2244 |
| SOLR@2008-07-24 |  | 0.029% | 8.9% | 506 |
| GPAC@2015-10-29 | PRPL | -0.028% | -8.8% | 442 |
| CHGG@2013-11-13 | CHGG | -0.027% | -8.4% | 1133 |
| ETSY@2015-04-16 | ETSY | -0.027% | -8.3% | 1208 |
| OYOG@2004-01-02 | GEOS | -0.026% | -8.3% | 1298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00124 | 146.0% | -0.1817% | -5.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00135 | 120.1% | 0.1620% | 5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1581% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1477% | 4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00094 | 130.0% | 0.1219% | 3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1216% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1111% | 3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00115 | 96.0% | 0.1108% | 3.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00126 | -87.3% | 0.1105% | 3.4% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00126 | -86.4% | 0.1084% | 3.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.34 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **64,255**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
