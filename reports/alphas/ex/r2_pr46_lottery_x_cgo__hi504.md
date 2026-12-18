# r2_pr46_lottery_x_cgo__hi504

Lot x xr(gain against the 504-session high) (plateau).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.76 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.05 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -128% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 6.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 6.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.87 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.77 | 0.70 |
| residual Sharpe after momentum and reversal | 0.76 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.00 |
| rank IC x 100 | 0.38 | 0.38 |
| IC t-stat | 6.10 | 5.95 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.27 |
| Sharpe, gross, best-net half-life | 0.79 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.44 |
| best-net half-life | 40 | 60 |
| style R² | 0.44 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.90 | **0.76** | 0.15 | 0.03 | 0.18 |
| unsmoothed (h0) | 0.77 | 0.63 | 0.13 | 0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.27 | 0.10 | 0.00 | -0.19 | 0.39 | -0.08 | 0.29 | 0.29 | -0.11 | -0.10 | 0.20 | -0.01 | 0.05 | 0.44 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.77 | -1.41% | 2.31% | 18.3% |
| 2 | -0.09 | 0.85 | -0.13% | 1.18% | 9.4% |
| 5 | 0.17 | 0.87 | 0.26% | 0.84% | 6.7% |
| 10 | 0.33 | 0.90 | 0.53% | 0.65% | 5.1% |
| 20 | 0.41 | 0.86 | 0.68% | 0.49% | 3.9% |
| 40 | 0.41 | 0.79 | 0.70% | 0.39% | 3.1% |
| 60 | 0.40 | 0.75 | 0.70% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.40 | 0.41 | 0.41 | 0.39 | 0.41 | 0.38 | 0.37 | 0.37 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.38 | 0.41 | 0.40 | 0.40 | 0.42 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 1.50 | 0.82 | 1.78 | -0.18 | 1.03 | 0.56 |
| 2013 | 0.46 | 0.46 | -0.35 | 0.41 | -2.33 | 0.63 | 0.12 |
| 2014 | 0.53 | 0.99 | 0.25 | 1.81 | -0.46 | 0.63 | 0.15 |
| 2015 | 0.23 | 1.63 | 0.95 | 0.92 | -1.04 | 1.87 | 1.42 |
| 2016 | 0.35 | 1.98 | 1.37 | 1.47 | -0.21 | 1.57 | 1.17 |
| 2017 | 0.21 | -0.40 | -1.05 | -0.43 | -2.49 | -0.11 | -0.51 |
| 2018 | 0.08 | 0.81 | 0.13 | 0.15 | -2.08 | 0.97 | 0.54 |
| 2019 | 0.49 | 1.33 | 0.72 | 1.48 | -0.43 | 0.70 | 0.31 |
| 2020 | 0.31 | 0.56 | 0.17 | 0.11 | -0.92 | 0.38 | 0.06 |
| 2021 | 0.55 | 0.78 | 0.39 | 0.93 | -0.47 | 0.82 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.90

- Top 1% of name-days: -128% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.62% against 1.43%).
- Against the market: long side 0.82% a year (Sharpe 0.98), short side 0.61% (Sharpe 0.57; positive = its names lagged the market); long share 57%. Raw: long 8.68%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.64% | 0.55 | 0.32 |
| mid | 39% | 0.55% | 0.62 | 0.33 |
| high | 17% | 0.24% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.041% | 2.9% | 1690 |
| NVAX@2004-01-02 | NVAX | -0.037% | -2.6% | 985 |
| OAS@2010-06-17 | OAS | -0.036% | -2.5% | 1875 |
| X@2004-01-02 | X | -0.036% | -2.5% | 2517 |
| OMI@2004-01-02 | OMI | -0.034% | -2.3% | 2367 |
| MGNX@2013-10-10 | MGNX | -0.033% | -2.3% | 1560 |
| RNG@2013-09-27 | RNG | 0.031% | 2.2% | 1435 |
| ABMD@2004-01-02 | ABMD | 0.031% | 2.1% | 2516 |
| AEGR@2010-10-22 | AEGR | 0.030% | 2.1% | 636 |
| KRA@2009-12-17 | KRA | -0.029% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2711% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00114 | 172.2% | -0.1967% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1825% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00164 | 98.0% | 0.1608% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1447% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00092 | 151.2% | -0.1396% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00113 | 121.7% | -0.1380% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00133 | 97.6% | -0.1296% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00073 | 170.8% | -0.1241% | -0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00128 | 95.9% | -0.1232% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: -122% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.31% against 1.15%).
- Against the market: long side 0.78% a year (Sharpe 0.93), short side 0.38% (Sharpe 0.38; positive = its names lagged the market); long share 67%. Raw: long 8.66%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.18% | 0.17 | 0.33 |
| mid | 48% | 0.55% | 0.68 | 0.33 |
| high | 36% | 0.42% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | -0.034% | -2.9% | 2517 |
| KRA@2009-12-17 | KRA | -0.033% | -2.8% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.031% | -2.7% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 2.6% | 742 |
| OAS@2010-06-17 | OAS | -0.028% | -2.5% | 1875 |
| RRC@2004-01-02 | RRC | 0.027% | 2.3% | 2330 |
| BKS@2004-01-02 | BKS | -0.027% | -2.3% | 1654 |
| MTDR@2012-02-02 | MTDR | -0.025% | -2.2% | 1812 |
| CLVS@2011-11-16 | CLVS | 0.025% | 2.2% | 1731 |
| LNG@2004-01-02 | LNG | 0.025% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2718% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2060% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00104 | 170.8% | -0.1769% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00135 | 112.4% | -0.1517% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00085 | 172.2% | -0.1471% | -1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00135 | 98.0% | 0.1326% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1301% | 1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00128 | 95.1% | -0.1218% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00084 | 145.0% | -0.1214% | -1.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00141 | 85.3% | 0.1206% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.54 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **28,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
