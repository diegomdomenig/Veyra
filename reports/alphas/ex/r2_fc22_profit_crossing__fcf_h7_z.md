# r2_fc22_profit_crossing__fcf_h7_z

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 7 sessions; other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.04 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 49% / -5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0422 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 5.9% |
| cost-model cost a year | 4.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 1.02 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 1.02 |
| residual Sharpe after momentum and reversal | 1.05 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 1.01 |
| rank IC x 100 | 0.24 | 0.15 |
| IC t-stat | 0.56 | 0.36 |
| P&L t-stat, gross, unsmoothed | 2.87 | 2.86 |
| Sharpe, gross, best-net half-life | 0.93 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.58 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **1.05** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 1.06 | 1.06 | 0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | 0.08 | -0.03 | -0.00 | -0.05 | 0.19 | -0.06 | 0.01 | 0.08 | -0.03 | -0.08 | -0.01 | -0.05 | 0.11 | 0.09 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.46 | 1.06 | 0.71% | 0.91% | 7.2% |
| 2 | 0.58 | 1.07 | 0.91% | 0.73% | 5.8% |
| 5 | 0.47 | 0.86 | 0.96% | 0.71% | 5.6% |
| 10 | 0.55 | 0.91 | 1.28% | 0.74% | 5.9% |
| 20 | 0.60 | 0.93 | 1.71% | 0.74% | 5.9% |
| 40 | 0.10 | 0.33 | 0.28% | 0.43% | 3.4% |
| 60 | 0.11 | 0.34 | 0.34% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.60 | 0.42 | 0.17 | 0.27 | -0.16 | -0.64 | -0.58 | -0.17 | -0.78 | -0.52 | -0.73 | -0.36 | -0.48 | -0.42 | -0.19 | -0.07 | 0.15 | -0.00 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.39 | 2.35 | 1.46 | 2.60 | 1.28 | 1.90 | 1.40 |
| 2013 | -1.00 | 2.00 | 1.26 | 1.35 | 0.47 | 3.45 | 3.03 |
| 2014 | -0.75 | 0.34 | -0.43 | 0.14 | -0.76 | -0.12 | -0.54 |
| 2015 | -0.24 | 2.26 | 1.74 | 2.72 | 2.09 | 1.28 | 0.94 |
| 2016 | 1.36 | 0.93 | 0.34 | 0.88 | 0.04 | 0.32 | -0.03 |
| 2017 | 0.83 | 4.61 | 4.09 | 4.03 | 3.33 | 2.49 | 2.11 |
| 2018 | 1.08 | 1.18 | 0.67 | 1.42 | 0.77 | 2.09 | 1.73 |
| 2019 | 2.98 | 2.08 | 1.40 | 3.31 | 2.67 | 0.79 | 0.46 |
| 2020 | -2.35 | -1.23 | -1.47 | -0.80 | -1.07 | -0.89 | -1.11 |
| 2021 | -1.20 | 1.25 | 0.77 | 0.05 | -0.61 | 0.99 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 67% of the gross P&L (49% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.61% against 1.70%).
- Against the market: long side 0.70% a year (Sharpe 0.59), short side 0.99% (Sharpe 0.71; positive = its names lagged the market); long share 42%. Raw: long 0.92%, short 0.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.50% | 1.28 | 0.08 |
| mid | -12% | -0.20% | -0.19 | 0.06 |
| high | 24% | 0.40% | 0.49 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.188% | -11.1% | 198 |
| GCA@2005-09-23 | EVRI | 0.132% | 7.8% | 199 |
| FTI@2004-01-02 | FTI | -0.123% | -7.3% | 499 |
| WYNN@2004-01-02 | WYNN | 0.117% | 6.9% | 499 |
| REGI@2012-01-19 | REGI | 0.115% | 6.8% | 410 |
| ELY@2004-01-02 | ELY | -0.112% | -6.6% | 499 |
| FOXF@2013-08-08 | FOXF | -0.103% | -6.0% | 215 |
| OII@2004-01-02 | OII | -0.095% | -5.6% | 417 |
| SSP@2004-01-02 | SSP | 0.085% | 5.0% | 410 |
| ZYME@2017-04-28 | ZYME | 0.083% | 4.9% | 99 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.01709 | -60.5% | 1.0346% | 6.1% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01265 | -44.5% | 0.5630% | 3.3% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.01288 | 39.3% | 0.5062% | 3.0% |  |
| 2020-11-09 | CHGO@2004-01-02 | BJRI | 0.02295 | 21.7% | 0.4978% | 2.9% |  |
| 2016-11-09 | CVI@2007-10-23 | CVI | -0.02029 | 24.1% | -0.4886% | -2.9% |  |
| 2020-03-13 | SSP@2004-01-02 | SSP | -0.01974 | 24.7% | -0.4867% | -2.9% |  |
| 2020-03-16 | WYNN@2004-01-02 | WYNN | -0.01928 | -24.4% | 0.4710% | 2.8% |  |
| 2018-11-12 | CNCE@2014-02-13 | CNCE | -0.01995 | -21.6% | 0.4310% | 2.5% |  |
| 2020-05-18 | EB@2018-09-20 | EB | -0.01696 | 24.6% | -0.4167% | -2.5% |  |
| 2020-03-16 | RUBI@2014-04-02 | RUBI | 0.02130 | -18.8% | -0.3998% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.06

- Top 1% of name-days: 74% of the gross P&L (52% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.64% against 1.66%).
- Against the market: long side 0.78% a year (Sharpe 0.69), short side 0.88% (Sharpe 0.65; positive = its names lagged the market); long share 47%. Raw: long 1.04%, short 0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.58% | 1.42 | 0.05 |
| mid | -1% | -0.02% | -0.02 | 0.04 |
| high | 6% | 0.10% | 0.14 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUBI@2014-04-02 | MGNI | -0.096% | -5.8% | 134 |
| REGI@2012-01-19 | REGI | 0.088% | 5.3% | 278 |
| FOXF@2013-08-08 | FOXF | -0.087% | -5.3% | 143 |
| CDLX@2018-02-09 | CDLX | -0.076% | -4.6% | 63 |
| MDCA@2004-01-02 | MDCA | 0.073% | 4.4% | 94 |
| TRGP@2010-12-07 | TRGP | 0.072% | 4.4% | 339 |
| PGNX@2004-01-02 | PGNX | 0.070% | 4.2% | 96 |
| FTI@2004-01-02 | FTI | -0.065% | -3.9% | 339 |
| X@2004-01-02 | X | -0.065% | -3.9% | 339 |
| RPD@2015-07-17 | RPD | 0.059% | 3.6% | 111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-18 | EB@2018-09-20 | EB | -0.02421 | 24.6% | -0.5948% | -3.6% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.01357 | 39.3% | 0.5334% | 3.2% |  |
| 2020-03-09 | FTI@2004-01-02 | FTI | 0.02012 | -26.3% | -0.5285% | -3.2% |  |
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01540 | 32.0% | 0.4919% | 3.0% |  |
| 2020-11-09 | CHGO@2004-01-02 | BJRI | 0.02257 | 21.7% | 0.4896% | 3.0% |  |
| 2020-05-18 | DK@2006-05-04 | DK | -0.02234 | 21.5% | -0.4808% | -2.9% |  |
| 2016-11-09 | CVI@2007-10-23 | CVI | -0.01944 | 24.1% | -0.4681% | -2.8% |  |
| 2020-03-10 | GKOS@2015-06-25 | GKOS | -0.02649 | 15.8% | -0.4195% | -2.5% |  |
| 2020-11-09 | IMAX@2004-01-02 | IMAX | -0.02079 | 18.6% | -0.3869% | -2.3% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01916 | -19.6% | -0.3751% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.47 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **69,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
