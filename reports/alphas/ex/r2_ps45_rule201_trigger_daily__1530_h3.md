# r2_ps45_rule201_trigger_daily__1530_h3

__1530 held 3 sessions (events of day t at 15:30 and full days t-1 .. t-2): catalogue H.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -1.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / -1.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.24 / -1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -260% / 24% / -432% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0202 / -5.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -4.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 7.1% |
| cost-model cost a year | 4.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.36 | -1.30 |
| residual Sharpe after momentum and reversal | 0.04 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.18 |
| rank IC x 100 | -0.04 | -0.22 |
| IC t-stat | -0.21 | -1.63 |
| P&L t-stat, gross, unsmoothed | -4.30 | -4.19 |
| Sharpe, gross, best-net half-life | 0.05 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **0.04** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | -1.36 | -1.35 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | -0.28 | -0.01 | 0.07 | -0.12 | -0.03 | -0.01 | -0.04 | 0.15 | 0.06 | 0.01 | 0.19 | 0.09 | -0.08 | 0.13 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.18 | -1.36 | -17.77% | 9.94% | 78.9% |
| 2 | -2.58 | -1.28 | -10.33% | 4.98% | 39.5% |
| 5 | -1.75 | -0.80 | -5.84% | 2.92% | 23.2% |
| 10 | -1.13 | -0.44 | -3.52% | 1.90% | 15.1% |
| 20 | -0.67 | -0.16 | -2.03% | 1.30% | 10.3% |
| 40 | -0.39 | 0.00 | -1.23% | 0.99% | 7.8% |
| 60 | -0.30 | 0.05 | -0.98% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.15 | -0.11 | -0.24 | -0.37 | -0.44 | -0.55 | -0.38 | -0.24 | -0.25 | -0.30 | -0.40 | -0.36 | -0.43 | -0.55 | -0.66 | -0.29 | -0.43 | -0.31 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -0.79 | -1.04 | -0.51 | -1.97 | -0.79 | -1.04 |
| 2013 | -0.00 | 0.14 | -0.26 | -1.19 | -3.05 | 0.14 | -0.26 |
| 2014 | -0.11 | 0.59 | 0.27 | -0.44 | -2.45 | 0.59 | 0.27 |
| 2015 | -0.98 | -0.47 | -0.83 | -1.97 | -3.97 | -0.47 | -0.83 |
| 2016 | 0.58 | 1.00 | 0.59 | -0.76 | -2.58 | 1.00 | 0.59 |
| 2017 | -0.17 | -1.14 | -1.51 | -2.54 | -4.55 | -1.14 | -1.51 |
| 2018 | -0.08 | -0.24 | -0.67 | -2.48 | -4.42 | -0.24 | -0.67 |
| 2019 | 0.22 | -0.60 | -0.98 | -1.49 | -3.28 | -0.60 | -0.98 |
| 2020 | 0.12 | 0.49 | 0.04 | -1.44 | -3.48 | 0.49 | 0.04 |
| 2021 | 0.38 | 1.11 | 0.82 | -1.23 | -2.83 | 1.11 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: -260% of the gross P&L (24% of the absolute contributions); top 10 names: -432%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.71% against 0.16%).
- Against the market: long side 0.33% a year (Sharpe 0.11), short side -0.16% (Sharpe -0.04; positive = its names lagged the market); long share 199%. Raw: long 8.19%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -70% | -0.11% | -0.07 | 0.37 |
| mid | 92% | 0.15% | 0.07 | 0.35 |
| high | 78% | 0.12% | 0.08 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.341% | -215.0% | 2328 |
| ALLK@2018-07-19 | ALLK | -0.173% | -108.8% | 610 |
| MARA@2014-07-28 | MARA | 0.165% | 104.0% | 251 |
| PBYI@2012-10-19 | PBYI | -0.147% | -92.5% | 1951 |
| CWEI@2004-01-02 |  | 0.127% | 80.1% | 1340 |
| SPWRA@2008-09-30 | SPWR | -0.118% | -74.3% | 2331 |
| FUV@2017-09-21 | FUV | -0.113% | -71.4% | 232 |
| AMRS@2010-09-28 | AMRS | 0.110% | 69.3% | 296 |
| BVSN@2004-01-02 | BVSN | -0.103% | -64.7% | 231 |
| BLNK@2018-02-14 | BLNK | -0.094% | -59.2% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01616 | 199.7% | -3.2268% | -203.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00507 | 295.4% | -1.4985% | -94.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.01147 | 110.5% | -1.2681% | -80.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02395 | 47.2% | 1.1291% | 71.2% |  |
| 2014-03-05 | ARWR@2004-09-03 | ARWR | 0.02731 | 24.5% | 0.6679% | 42.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00785 | -81.2% | -0.6370% | -40.2% | yes |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01532 | 41.2% | -0.6309% | -39.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.01294 | 46.8% | 0.6054% | 38.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00332 | 168.1% | -0.5584% | -35.2% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | -0.02611 | 20.1% | -0.5238% | -33.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.36

- Top 1% of name-days: 117% of the gross P&L (45% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -1.49 (return a year -7.41% against -7.58%).
- Against the market: long side -6.90% a year (Sharpe -1.32), short side -0.69% (Sharpe -0.11; positive = its names lagged the market); long share 91%. Raw: long 0.98%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -4.48% | -1.32 | 0.36 |
| mid | 29% | -2.18% | -0.59 | 0.35 |
| high | 12% | -0.92% | -0.35 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZONA@2004-01-02 | RPRX | -0.332% | 4.4% | 674 |
| MWK@2019-06-12 | ATER | 0.239% | -3.2% | 169 |
| INHX@2004-06-04 |  | 0.218% | -2.9% | 31 |
| MJES@2005-01-26 | PTE | -0.204% | 2.7% | 272 |
| BAS@2005-12-09 | BAS | -0.202% | 2.7% | 1383 |
| MDXG@2013-04-25 | MDXG | -0.201% | 2.7% | 950 |
| OSTK@2004-01-02 | OSTK | -0.201% | 2.6% | 2181 |
| JCP@2004-01-02 | JCP | -0.192% | 2.5% | 1385 |
| I@2013-04-18 | I | -0.188% | 2.5% | 420 |
| DERM@2014-10-03 |  | -0.188% | 2.5% | 750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.02008 | 199.7% | -4.0106% | 5.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.03589 | 76.3% | -2.7399% | 3.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01390 | 140.1% | 1.9476% | -2.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02575 | 73.9% | 1.9014% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01402 | 130.4% | 1.8282% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.01213 | 145.0% | 1.7585% | -2.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.02274 | -72.0% | -1.6369% | 2.2% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02604 | -60.0% | 1.5623% | -2.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01693 | 84.4% | -1.4284% | 1.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.01107 | 109.7% | -1.2140% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **45,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
