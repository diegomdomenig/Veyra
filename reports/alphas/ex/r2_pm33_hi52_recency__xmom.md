# r2_pm33_hi52_recency__xmom

Recency with plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 14% / -13% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | 0.10 |
| residual Sharpe after momentum and reversal | 0.29 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.39 |
| rank IC x 100 | 0.22 | 0.42 |
| IC t-stat | 2.42 | 3.20 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.29 |
| Sharpe, gross, best-net half-life | 0.38 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.29** | 0.10 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.13 | 0.07 | 0.07 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.00 | -0.20 | 0.05 | -0.00 | -0.27 | 0.16 | -0.01 | 0.08 | 0.26 | -0.14 | -0.03 | 0.01 | 0.10 | 0.04 | 0.22 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.13 | -1.17% | 1.11% | 8.8% |
| 2 | -0.44 | 0.17 | -0.65% | 0.65% | 5.2% |
| 5 | -0.29 | 0.23 | -0.43% | 0.52% | 4.2% |
| 10 | -0.18 | 0.29 | -0.27% | 0.45% | 3.6% |
| 20 | -0.11 | 0.31 | -0.17% | 0.40% | 3.1% |
| 40 | -0.06 | 0.32 | -0.10% | 0.36% | 2.8% |
| 60 | 0.01 | 0.38 | 0.01% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.24 | 0.23 | 0.24 | 0.24 | 0.25 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.31 | 0.31 | 0.32 | 0.33 | 0.33 | 0.33 | 0.32 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.15 | -0.44 | -0.48 | -2.02 | 0.15 | -0.44 |
| 2013 | 0.23 | 0.44 | -0.06 | -0.13 | -1.49 | 0.44 | -0.06 |
| 2014 | 0.10 | 0.70 | 0.22 | -0.62 | -1.77 | 0.70 | 0.22 |
| 2015 | 0.50 | 1.01 | 0.62 | 0.63 | -0.33 | 1.01 | 0.62 |
| 2016 | -0.18 | -1.21 | -1.64 | -0.15 | -1.27 | -1.21 | -1.64 |
| 2017 | 0.08 | 2.25 | 1.84 | 0.30 | -0.80 | 2.25 | 1.84 |
| 2018 | 0.22 | 0.26 | -0.16 | 0.26 | -0.78 | 0.26 | -0.16 |
| 2019 | 0.20 | -0.79 | -1.19 | 0.01 | -1.18 | -0.79 | -1.19 |
| 2020 | 0.02 | -0.64 | -0.98 | -0.51 | -1.19 | -0.64 | -0.98 |
| 2021 | 1.01 | 1.31 | 1.09 | 1.13 | 0.63 | 1.31 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 56% of the gross P&L (14% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.66% against 0.60%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side 0.62% (Sharpe 0.51; positive = its names lagged the market); long share -3%. Raw: long 7.85%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.42% | 0.45 | 0.35 |
| mid | 48% | 0.29% | 0.34 | 0.33 |
| high | -17% | -0.10% | -0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.047% | -7.8% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.039% | 6.5% | 1868 |
| BCEI@2011-12-15 |  | -0.039% | -6.5% | 1590 |
| OSTK@2004-01-02 | OSTK | 0.038% | 6.3% | 2181 |
| SDRL@2010-04-15 | SDRL | -0.037% | -6.1% | 1151 |
| SGY@2004-01-02 | SGY | -0.036% | -6.0% | 1027 |
| FOSL@2004-01-02 | FOSL | 0.036% | 5.9% | 2053 |
| CWEI@2004-01-02 |  | 0.035% | 5.9% | 1340 |
| WFR@2004-01-02 | SUNE | -0.034% | -5.7% | 671 |
| WLL@2004-01-02 | WLL | -0.033% | -5.4% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00182 | 145.0% | -0.2642% | -4.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00176 | 140.1% | -0.2467% | -4.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2314% | -3.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00156 | 109.7% | -0.1715% | -2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00085 | 199.7% | 0.1699% | 2.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00175 | 96.0% | 0.1678% | 2.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00176 | 91.1% | -0.1604% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00181 | 87.7% | 0.1583% | 2.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00211 | -74.4% | -0.1572% | -2.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00168 | 92.5% | 0.1553% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 77% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.28% against 0.19%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.20% (Sharpe 0.19; positive = its names lagged the market); long share -7%. Raw: long 7.86%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 248% | 0.46% | 0.53 | 0.35 |
| mid | -86% | -0.16% | -0.20 | 0.33 |
| high | -62% | -0.11% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.044% | -23.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.034% | 18.3% | 1951 |
| WFR@2004-01-02 | SUNE | -0.031% | -16.9% | 671 |
| HTI@2004-11-01 | HALO | 0.030% | 16.1% | 2517 |
| CDIS@2004-01-02 | HLX | -0.030% | -16.0% | 1968 |
| OSTK@2004-01-02 | OSTK | 0.030% | 15.9% | 2181 |
| ECYT@2011-02-04 |  | -0.028% | -15.1% | 985 |
| DERM@2014-10-03 |  | 0.028% | 14.9% | 754 |
| ENPH@2012-03-30 | ENPH | -0.028% | -14.8% | 989 |
| STRP@2013-08-01 |  | 0.025% | 13.6% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00149 | 140.1% | -0.2089% | -11.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1844% | 9.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00121 | 145.0% | -0.1758% | -9.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00108 | 146.0% | 0.1577% | 8.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1390% | -7.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00109 | 124.5% | 0.1352% | 7.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1344% | 7.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00136 | 92.5% | 0.1254% | 6.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00115 | 103.9% | -0.1199% | -6.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00141 | -82.8% | -0.1169% | -6.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.02 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **27,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
