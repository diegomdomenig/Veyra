# r2_ow38_cost_basis_overhang__xlt_loss

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, loss side only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.94 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 17% / 6% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 56% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 1.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.44 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.69 | 0.33 |
| residual Sharpe after momentum and reversal | 0.94 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.53 |
| rank IC x 100 | -0.14 | 0.24 |
| IC t-stat | -1.39 | 2.71 |
| P&L t-stat, gross, unsmoothed | 2.02 | 0.94 |
| Sharpe, gross, best-net half-life | 0.99 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.99 | **0.94** | 0.14 | -0.02 | 0.11 |
| unsmoothed (h0) | 0.69 | 0.56 | 0.14 | 0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | -0.21 | 0.09 | -0.02 | -0.33 | 0.30 | 0.01 | 0.13 | 0.22 | -0.26 | -0.14 | 0.03 | -0.06 | 0.03 | 0.32 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.69 | -0.09% | 1.22% | 9.7% |
| 2 | 0.28 | 0.71 | 0.55% | 0.62% | 5.0% |
| 5 | 0.40 | 0.77 | 0.81% | 0.47% | 3.8% |
| 10 | 0.51 | 0.84 | 1.01% | 0.40% | 3.2% |
| 20 | 0.60 | 0.91 | 1.18% | 0.36% | 2.8% |
| 40 | 0.67 | 0.97 | 1.27% | 0.33% | 2.6% |
| 60 | 0.68 | 0.99 | 1.27% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.11 | -0.11 | -0.09 | -0.10 | -0.08 | -0.09 | -0.07 | -0.08 | -0.08 | -0.09 | -0.08 | -0.08 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.44 | 0.10 | -0.30 | -1.12 | 0.44 | 0.10 |
| 2013 | -0.11 | 1.08 | 0.71 | 0.37 | -0.65 | 1.08 | 0.71 |
| 2014 | -0.07 | 2.38 | 2.02 | 3.10 | 2.13 | 2.38 | 2.02 |
| 2015 | -0.67 | 0.46 | 0.11 | -0.31 | -1.19 | 0.46 | 0.11 |
| 2016 | 0.15 | 1.67 | 1.35 | 2.11 | 1.30 | 1.67 | 1.35 |
| 2017 | -0.55 | 0.40 | 0.06 | -0.33 | -1.12 | 0.40 | 0.06 |
| 2018 | -0.03 | -0.17 | -0.51 | -0.04 | -0.84 | -0.17 | -0.51 |
| 2019 | -0.01 | 1.63 | 1.32 | 1.20 | 0.38 | 1.63 | 1.32 |
| 2020 | 0.25 | 0.39 | 0.12 | 0.87 | 0.25 | 0.39 | 0.12 |
| 2021 | -0.05 | 1.74 | 1.51 | 0.46 | 0.02 | 1.74 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.99

- Top 1% of name-days: -58% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.86% against 1.84%).
- Against the market: long side 0.42% a year (Sharpe 0.33), short side 1.42% (Sharpe 0.66; positive = its names lagged the market); long share 23%. Raw: long 8.29%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.85% | 0.72 | 0.39 |
| mid | 30% | 0.56% | 0.54 | 0.33 |
| high | 24% | 0.44% | 0.43 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | -0.090% | -4.9% | 862 |
| ENDP@2004-01-02 | ENDP | 0.077% | 4.2% | 1948 |
| KERX@2004-01-02 | KERX | 0.073% | 4.0% | 991 |
| GME@2004-01-02 | GME | 0.065% | 3.5% | 2285 |
| BLUE@2013-06-19 | BLUE | -0.063% | -3.4% | 1394 |
| STRP@2013-08-01 |  | -0.060% | -3.2% | 397 |
| WFR@2004-01-02 | SUNE | 0.060% | 3.2% | 671 |
| CLVS@2011-11-16 | CLVS | 0.059% | 3.2% | 1562 |
| AMD@2004-01-02 | AMD | -0.057% | -3.1% | 1532 |
| OLG@2004-01-02 | BRS | 0.053% | 2.9% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00193 | 199.7% | 0.3848% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00162 | 193.5% | -0.3133% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00167 | 151.2% | -0.2518% | -1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00208 | 112.4% | -0.2334% | -1.3% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00368 | 62.4% | -0.2293% | -1.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00307 | 72.5% | -0.2226% | -1.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00234 | 91.1% | -0.2132% | -1.2% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00289 | 68.1% | -0.1964% | -1.1% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00376 | 51.2% | -0.1925% | -1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00248 | 74.1% | -0.1839% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -113% of the gross P&L (18% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.42% against 1.38%).
- Against the market: long side 0.39% a year (Sharpe 0.24), short side 0.99% (Sharpe 0.38; positive = its names lagged the market); long share 28%. Raw: long 8.27%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.89% | 0.74 | 0.38 |
| mid | 29% | 0.40% | 0.33 | 0.33 |
| high | 6% | 0.09% | 0.07 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.086% | 6.2% | 1948 |
| ENPH@2012-03-30 | ENPH | -0.085% | -6.1% | 862 |
| WATT@2014-03-28 | WATT | -0.074% | -5.4% | 547 |
| AA@2004-01-02 | HWM | -0.061% | -4.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.056% | -4.1% | 2324 |
| KERX@2004-01-02 | KERX | 0.056% | 4.1% | 991 |
| BLUE@2013-06-19 | BLUE | -0.054% | -3.9% | 1394 |
| SIG@2004-11-16 | SIG | 0.054% | 3.9% | 2517 |
| ESV@2004-01-02 |  | 0.053% | 3.9% | 1658 |
| BKD@2005-11-22 | BKD | 0.052% | 3.8% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00262 | 168.1% | -0.4402% | -3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00210 | 145.0% | -0.3041% | -2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00150 | 199.7% | 0.2990% | 2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00303 | 96.0% | -0.2904% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00236 | 103.9% | -0.2448% | -1.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00258 | 84.4% | -0.2176% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00158 | 130.4% | -0.2066% | -1.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00292 | 68.1% | -0.1990% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1987% | 1.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00265 | 72.5% | -0.1921% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.17 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **37,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
