# r2_in27_stake_depletion__cls_dm3y

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; stake also counts convertible class shares reported as derivatives; score -(DEP - its own mean over the trailing 3 years, sampled every 21 sessions at lags 0 .. 693, at least 24 samples), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.17 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 240% / 11% / 1% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.87 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0022 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.43 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.22 | 0.42 |
| residual Sharpe after momentum and reversal | 0.83 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.39 |
| rank IC x 100 | -0.21 | -0.18 |
| IC t-stat | -2.87 | -2.13 |
| P&L t-stat, gross, unsmoothed | 0.75 | 1.41 |
| Sharpe, gross, best-net half-life | 0.23 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.16 |
| best-net half-life | 20 | 20 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.24 | **0.83** | -0.26 | -0.02 | 0.56 |
| unsmoothed (h0) | 0.22 | 0.83 | -0.26 | -0.02 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | -0.21 | 0.03 | 0.03 | -0.01 | -0.71 | 0.04 | -0.36 | -0.04 | 0.28 | 0.29 | 0.24 | 0.26 | -0.27 | 0.54 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.22 | -0.35% | 0.44% | 3.5% |
| 2 | -0.15 | 0.23 | -0.23% | 0.34% | 2.7% |
| 5 | -0.13 | 0.24 | -0.19% | 0.31% | 2.5% |
| 10 | -0.12 | 0.23 | -0.18% | 0.29% | 2.3% |
| 20 | -0.11 | 0.23 | -0.17% | 0.28% | 2.2% |
| 40 | -0.14 | 0.20 | -0.21% | 0.26% | 2.1% |
| 60 | -0.17 | 0.17 | -0.26% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.21 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.21 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.52 | 0.01 | 0.64 | 0.01 | 0.45 | -0.04 |
| 2013 | -0.24 | -0.66 | -1.16 | -0.68 | -1.31 | -0.90 | -1.37 |
| 2014 | -0.13 | -0.28 | -0.81 | -0.39 | -1.06 | -0.21 | -0.71 |
| 2015 | -0.57 | -0.26 | -0.57 | -0.31 | -0.70 | -0.18 | -0.48 |
| 2016 | 0.22 | 1.84 | 1.46 | 1.86 | 1.38 | 1.72 | 1.39 |
| 2017 | -0.42 | -0.77 | -1.21 | -0.74 | -1.29 | -0.84 | -1.25 |
| 2018 | -0.33 | 0.20 | -0.19 | 0.19 | -0.28 | 0.23 | -0.13 |
| 2019 | 0.02 | 1.06 | 0.71 | 1.09 | 0.67 | 1.05 | 0.72 |
| 2020 | -0.38 | 0.07 | -0.19 | 0.10 | -0.20 | 0.03 | -0.24 |
| 2021 | -0.11 | 0.31 | -0.03 | 0.15 | -0.28 | 0.48 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.24

- Top 1% of name-days: 240% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.26% against 0.36%).
- Against the market: long side 0.60% a year (Sharpe 0.76), short side -0.23% (Sharpe -0.21; positive = its names lagged the market); long share 164%. Raw: long 8.46%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.36% | 0.54 | 0.31 |
| mid | -6% | -0.02% | -0.02 | 0.33 |
| high | 6% | 0.02% | 0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.041% | -11.2% | 1824 |
| UNFI@2004-01-02 | UNFI | 0.038% | 10.5% | 2517 |
| SOLR@2008-07-24 |  | 0.034% | 9.4% | 506 |
| NVAX@2004-01-02 | NVAX | -0.034% | -9.3% | 985 |
| PTCT@2013-06-20 | PTCT | 0.030% | 8.3% | 1666 |
| AVM@2004-01-02 |  | 0.030% | 8.2% | 2244 |
| CVNA@2017-04-28 | CVNA | -0.028% | -7.6% | 695 |
| OYOG@2004-01-02 | GEOS | -0.026% | -7.2% | 1298 |
| CHGG@2013-11-13 | CHGG | -0.026% | -7.2% | 1133 |
| TTD@2016-09-21 | TTD | 0.026% | 7.1% | 846 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00125 | 146.0% | -0.1825% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1671% | -4.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00138 | 120.1% | 0.1660% | 4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1530% | 4.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1237% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1214% | 3.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00129 | -87.3% | 0.1128% | 3.1% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00117 | 96.0% | 0.1127% | 3.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00128 | -86.4% | 0.1109% | 3.0% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00091 | 119.6% | -0.1088% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 248% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.25% against 0.34%).
- Against the market: long side 0.54% a year (Sharpe 0.69), short side -0.21% (Sharpe -0.18; positive = its names lagged the market); long share 161%. Raw: long 8.41%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | 0.37% | 0.54 | 0.31 |
| mid | -11% | -0.04% | -0.05 | 0.33 |
| high | 3% | 0.01% | 0.01 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EHTH@2006-10-13 | EHTH | -0.044% | -12.9% | 1824 |
| UNFI@2004-01-02 | UNFI | 0.038% | 11.3% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.036% | -10.6% | 985 |
| PTCT@2013-06-20 | PTCT | 0.031% | 9.2% | 1666 |
| AVM@2004-01-02 |  | 0.030% | 8.9% | 2244 |
| SOLR@2008-07-24 |  | 0.029% | 8.5% | 506 |
| GPAC@2015-10-29 | PRPL | -0.027% | -7.9% | 442 |
| ETSY@2015-04-16 | ETSY | -0.026% | -7.8% | 1208 |
| MGNX@2013-10-10 | MGNX | 0.026% | 7.8% | 1588 |
| CVNA@2017-04-28 | CVNA | -0.026% | -7.7% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00125 | 146.0% | -0.1820% | -5.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00135 | 120.1% | 0.1616% | 4.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1572% | -4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1497% | 4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1248% | 3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00096 | 130.0% | 0.1244% | 3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00116 | 96.0% | 0.1115% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 130.4% | 0.1114% | 3.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00128 | -87.3% | 0.1114% | 3.3% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00128 | -86.4% | 0.1102% | 3.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.33 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **64,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
