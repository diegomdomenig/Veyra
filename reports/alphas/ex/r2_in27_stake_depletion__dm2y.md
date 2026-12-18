# r2_in27_stake_depletion__dm2y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -(DEP - its own mean over the trailing 2 years, sampled every 21 sessions at lags 0 .. 483, at least 16 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.84 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.20 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 261% / 12% / -3% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -3.09 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0023 / -3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.39 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | 0.33 |
| residual Sharpe after momentum and reversal | 0.84 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.35 |
| rank IC x 100 | -0.22 | -0.19 |
| IC t-stat | -3.09 | -2.23 |
| P&L t-stat, gross, unsmoothed | 0.60 | 1.12 |
| Sharpe, gross, best-net half-life | 0.24 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.13 |
| best-net half-life | 40 | 60 |
| style R² | 0.52 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.84** | -0.25 | -0.02 | 0.55 |
| unsmoothed (h0) | 0.17 | 0.79 | -0.26 | -0.03 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.03 | -0.21 | 0.02 | 0.04 | -0.03 | -0.69 | 0.07 | -0.33 | -0.04 | 0.27 | 0.27 | 0.23 | 0.25 | -0.27 | 0.52 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.17 | -0.45% | 0.46% | 3.7% |
| 2 | -0.20 | 0.19 | -0.31% | 0.35% | 2.8% |
| 5 | -0.16 | 0.21 | -0.25% | 0.32% | 2.5% |
| 10 | -0.13 | 0.22 | -0.20% | 0.30% | 2.4% |
| 20 | -0.10 | 0.25 | -0.15% | 0.28% | 2.3% |
| 40 | -0.10 | 0.24 | -0.15% | 0.27% | 2.2% |
| 60 | -0.11 | 0.22 | -0.17% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.22 | -0.22 | -0.21 | -0.21 | -0.21 | -0.20 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.19 | -0.20 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.53 | 0.07 | 0.82 | 0.21 | 0.62 | 0.16 |
| 2013 | -0.30 | -1.03 | -1.48 | -0.87 | -1.50 | -1.24 | -1.68 |
| 2014 | -0.20 | -0.91 | -1.40 | -0.95 | -1.62 | -0.95 | -1.42 |
| 2015 | -0.49 | 0.38 | 0.08 | 0.11 | -0.30 | 0.39 | 0.10 |
| 2016 | 0.11 | 1.64 | 1.28 | 1.58 | 1.05 | 1.66 | 1.33 |
| 2017 | -0.42 | -0.80 | -1.23 | -0.74 | -1.33 | -0.79 | -1.22 |
| 2018 | -0.27 | 0.40 | 0.03 | 0.35 | -0.14 | 0.33 | -0.02 |
| 2019 | -0.09 | 0.79 | 0.46 | 0.71 | 0.27 | 0.76 | 0.44 |
| 2020 | -0.40 | 0.07 | -0.19 | -0.01 | -0.33 | -0.01 | -0.29 |
| 2021 | 0.01 | 0.61 | 0.29 | 0.35 | -0.10 | 0.75 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 261% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.30% against 0.38%).
- Against the market: long side 0.71% a year (Sharpe 0.92), short side -0.32% (Sharpe -0.27; positive = its names lagged the market); long share 183%. Raw: long 8.57%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.33% | 0.49 | 0.31 |
| mid | -17% | -0.06% | -0.07 | 0.34 |
| high | 29% | 0.11% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.038% | -9.9% | 1824 |
| SOLR@2008-07-24 |  | 0.036% | 9.5% | 506 |
| OYOG@2004-01-02 | GEOS | -0.036% | -9.4% | 1298 |
| NVAX@2004-01-02 | NVAX | -0.035% | -9.1% | 985 |
| UNFI@2004-01-02 | UNFI | 0.032% | 8.3% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.031% | 8.1% | 1508 |
| GPAC@2015-10-29 | PRPL | -0.031% | -8.0% | 442 |
| VEEV@2013-10-16 | VEEV | 0.030% | 7.9% | 1752 |
| CDLX@2018-02-09 | CDLX | -0.030% | -7.9% | 588 |
| PTCT@2013-06-20 | PTCT | 0.028% | 7.4% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00129 | 146.0% | -0.1889% | -5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00140 | 120.1% | 0.1683% | 4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1621% | -4.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1604% | 4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1403% | 3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00126 | 96.0% | 0.1208% | 3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00104 | 114.4% | 0.1192% | 3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00077 | 140.1% | -0.1085% | -2.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00128 | 84.4% | 0.1082% | 2.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00108 | 97.6% | 0.1059% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 272% of the gross P&L (11% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.20% against 0.27%).
- Against the market: long side 0.58% a year (Sharpe 0.75), short side -0.32% (Sharpe -0.26; positive = its names lagged the market); long share 219%. Raw: long 8.45%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 0.35% | 0.52 | 0.31 |
| mid | -42% | -0.11% | -0.13 | 0.34 |
| high | 10% | 0.03% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OYOG@2004-01-02 | GEOS | -0.036% | -13.3% | 1298 |
| NVAX@2004-01-02 | NVAX | -0.035% | -12.9% | 985 |
| EHTH@2006-10-13 | EHTH | -0.034% | -12.8% | 1824 |
| UNFI@2004-01-02 | UNFI | 0.033% | 12.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.030% | 11.3% | 1826 |
| VEEV@2013-10-16 | VEEV | 0.029% | 11.0% | 1752 |
| GPAC@2015-10-29 | PRPL | -0.029% | -10.9% | 442 |
| CDLX@2018-02-09 | CDLX | -0.027% | -10.2% | 588 |
| CHGG@2013-11-13 | CHGG | -0.026% | -9.7% | 1133 |
| SOLR@2008-07-24 |  | 0.025% | 9.5% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1798% | -6.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00127 | 120.1% | 0.1520% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00094 | 145.0% | 0.1364% | 5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1281% | -4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1238% | 4.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00107 | 114.4% | 0.1222% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1141% | 4.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00114 | 96.0% | 0.1093% | 4.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00118 | -86.4% | 0.1015% | 3.8% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00072 | 140.1% | -0.1014% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.32 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **64,458**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
