# r2_in27_stake_depletion__ew

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score minus the equal-weighted mean of each counted owner's own ratio (variant b), W = 252 sessions, carried.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.03 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.33 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 12% / 13% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -1.42 |
| IC t-stat (Newey-West, 10 lags) | -4.38 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | 0.00 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.27 | 0.00 |
| residual Sharpe after momentum and reversal | 0.03 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.06 |
| rank IC x 100 | -0.55 | -0.67 |
| IC t-stat | -4.38 | -4.07 |
| P&L t-stat, gross, unsmoothed | -0.83 | 0.01 |
| Sharpe, gross, best-net half-life | -0.27 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.17 |
| best-net half-life | 5 | 2 |
| style R² | 0.76 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.27 | **0.03** | -0.40 | -0.01 | 0.53 |
| unsmoothed (h0) | -0.27 | 0.05 | -0.41 | -0.03 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.11 | -0.25 | -0.05 | 0.05 | -0.09 | -0.68 | 0.02 | -0.58 | -0.01 | 0.45 | 0.49 | 0.36 | 0.47 | -0.42 | 0.76 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.27 | -1.33% | 0.39% | 3.1% |
| 2 | -0.50 | -0.27 | -1.25% | 0.32% | 2.5% |
| 5 | -0.49 | -0.27 | -1.21% | 0.30% | 2.3% |
| 10 | -0.49 | -0.27 | -1.21% | 0.28% | 2.2% |
| 20 | -0.50 | -0.29 | -1.22% | 0.27% | 2.1% |
| 40 | -0.53 | -0.32 | -1.28% | 0.26% | 2.1% |
| 60 | -0.56 | -0.35 | -1.36% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.56 | -0.55 | -0.54 | -0.54 | -0.54 | -0.54 | -0.53 | -0.53 | -0.53 | -0.53 | -0.52 | -0.53 | -0.53 | -0.52 | -0.53 | -0.52 | -0.52 | -0.52 | -0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.98 | 0.66 | 1.01 | 0.63 | 0.98 | 0.66 |
| 2013 | -0.06 | 0.58 | 0.17 | 0.54 | 0.06 | 0.58 | 0.17 |
| 2014 | -0.76 | -1.06 | -1.39 | -1.08 | -1.46 | -1.06 | -1.39 |
| 2015 | -1.32 | -1.88 | -2.09 | -1.84 | -2.09 | -1.88 | -2.09 |
| 2016 | 0.43 | 2.30 | 2.08 | 2.26 | 2.00 | 2.30 | 2.08 |
| 2017 | -0.74 | -1.58 | -1.91 | -1.38 | -1.77 | -1.58 | -1.91 |
| 2018 | -0.62 | -0.57 | -0.81 | -0.58 | -0.87 | -0.57 | -0.81 |
| 2019 | -0.55 | 0.53 | 0.31 | 0.61 | 0.36 | 0.53 | 0.31 |
| 2020 | -1.23 | -1.43 | -1.59 | -1.47 | -1.65 | -1.43 | -1.59 |
| 2021 | -0.48 | -0.04 | -0.21 | -0.10 | -0.31 | -0.04 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.27

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.82% against -0.67%).
- Against the market: long side -0.30% a year (Sharpe -0.27), short side -0.36% (Sharpe -0.22; positive = its names lagged the market); long share 45%. Raw: long 7.56%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | 0.45% | 0.44 | 0.34 |
| mid | 134% | -0.90% | -0.70 | 0.34 |
| high | 32% | -0.22% | -0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.047% | 7.1% | 2475 |
| TSLA@2010-06-29 | TSLA | -0.040% | 6.0% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.040% | -6.0% | 1840 |
| NVAX@2004-01-02 | NVAX | -0.037% | 5.5% | 985 |
| BAS@2005-12-09 | BAS | 0.037% | -5.5% | 1383 |
| MHO@2004-01-02 | MHO | -0.036% | 5.3% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.034% | 5.2% | 1471 |
| NFLX@2004-01-02 | NFLX | -0.034% | 5.1% | 2517 |
| MXB@2007-11-15 | MSCI | 0.033% | -5.0% | 2517 |
| MELI@2007-08-10 | MELI | 0.033% | -4.9% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00159 | 295.4% | 0.4711% | -7.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2307% | 3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00145 | 146.0% | -0.2123% | 3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1718% | -2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1543% | -2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00169 | -87.3% | 0.1473% | -2.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00117 | 121.7% | 0.1428% | -2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00103 | 119.6% | -0.1228% | 1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00143 | -82.8% | 0.1184% | -1.8% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00116 | 99.8% | 0.1159% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: -102% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.83% against -0.69%).
- Against the market: long side -0.30% a year (Sharpe -0.27), short side -0.38% (Sharpe -0.23; positive = its names lagged the market); long share 45%. Raw: long 7.56%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | 0.48% | 0.47 | 0.34 |
| mid | 131% | -0.90% | -0.69 | 0.34 |
| high | 38% | -0.26% | -0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | -0.048% | 7.0% | 2475 |
| PBYI@2012-10-19 | PBYI | 0.044% | -6.4% | 1830 |
| TSLA@2010-06-29 | TSLA | -0.040% | 5.9% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.039% | 5.6% | 985 |
| BAS@2005-12-09 | BAS | 0.036% | -5.3% | 1383 |
| MHO@2004-01-02 | MHO | -0.036% | 5.2% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.035% | 5.0% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.033% | 4.9% | 1471 |
| MELI@2007-08-10 | MELI | 0.033% | -4.8% | 2481 |
| MXB@2007-11-15 | MSCI | 0.033% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00158 | 295.4% | 0.4675% | -6.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00156 | 146.0% | -0.2276% | 3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2261% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1685% | -2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1533% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00170 | -87.3% | 0.1484% | -2.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00119 | 121.7% | 0.1447% | -2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00103 | 119.6% | -0.1236% | 1.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00142 | -82.8% | 0.1177% | -1.7% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00134 | -84.5% | 0.1129% | -1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.62 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **63,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
