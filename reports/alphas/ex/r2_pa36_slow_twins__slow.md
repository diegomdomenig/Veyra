# r2_pa36_slow_twins__slow

PA36 scoring only the leg with fewer trades (median daily trades over the 63 sessions to the rebuild).

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.14 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 15.1% |
| cost-model cost a year | 5.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.37% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.87 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.87 |
| residual Sharpe after momentum and reversal | 0.85 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.92 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 1.23 | 1.31 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.14 |
| Sharpe, gross, best-net half-life | 0.87 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.08 |
| best-net half-life | 20 | 40 |
| style R² | 0.44 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **0.85** | -0.10 | 0.46 | 0.50 |
| unsmoothed (h0) | 0.98 | 0.61 | -0.00 | 0.60 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.29 | -0.00 | -0.07 | 0.04 | 0.22 | -0.41 | -0.40 | -0.11 | -0.27 | 0.19 | 0.29 | 0.18 | 0.19 | -0.07 | 0.44 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 0.98 | -5.60% | 7.96% | 63.2% |
| 2 | -0.82 | 0.97 | -2.14% | 4.43% | 35.2% |
| 5 | -0.33 | 1.07 | -0.82% | 3.28% | 26.0% |
| 10 | -0.20 | 0.97 | -0.50% | 2.59% | 20.6% |
| 20 | -0.03 | 0.87 | -0.08% | 1.90% | 15.1% |
| 40 | -0.04 | 0.61 | -0.09% | 1.32% | 10.4% |
| 60 | -0.10 | 0.43 | -0.25% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.10 | 0.05 | 0.00 | 0.03 | 0.06 | 0.06 | 0.08 | 0.13 | 0.06 | 0.06 | -0.03 | -0.04 | -0.03 | -0.02 | -0.12 | -0.22 | -0.14 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.69 | -0.28 | 0.70 | -4.23 | 1.14 | 0.01 |
| 2013 | 0.33 | -0.04 | -2.20 | 1.57 | -4.35 | 0.04 | -1.19 |
| 2014 | -0.23 | -1.34 | -2.99 | -1.20 | -5.38 | -1.04 | -2.08 |
| 2015 | 0.29 | 0.25 | -1.14 | 0.63 | -2.83 | -1.21 | -2.11 |
| 2016 | -0.25 | 1.21 | -0.45 | -0.03 | -3.60 | 1.56 | 0.53 |
| 2017 | 0.49 | 3.04 | 0.56 | 2.32 | -3.28 | 2.51 | 1.28 |
| 2018 | 0.24 | 1.41 | -0.63 | 1.46 | -3.10 | 0.98 | -0.18 |
| 2019 | -0.41 | 2.13 | 0.07 | -0.32 | -5.34 | 2.94 | 1.68 |
| 2020 | 0.78 | 2.08 | 1.38 | 2.69 | 1.24 | 1.87 | 1.37 |
| 2021 | 0.01 | 0.91 | -0.41 | 0.87 | -2.09 | 0.34 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 2.81% against 2.70%).
- Against the market: long side 0.94% a year (Sharpe 0.42), short side 1.77% (Sharpe 0.88; positive = its names lagged the market); long share 35%. Raw: long 8.81%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.38% | 0.35 | 0.27 |
| mid | 38% | 1.03% | 0.76 | 0.34 |
| high | 48% | 1.29% | 0.99 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.070% | -2.6% | 893 |
| WLT@2004-01-02 | WLT | -0.060% | -2.2% | 635 |
| MTDR@2012-02-02 | MTDR | -0.053% | -2.0% | 1677 |
| CEMP@2012-02-03 | CEMP | 0.053% | 2.0% | 450 |
| PBF@2012-12-13 | PBF | 0.051% | 1.9% | 1622 |
| MTW@2004-01-02 | MTW | 0.051% | 1.9% | 1644 |
| HOC@2004-01-02 | HFC | -0.050% | -1.8% | 2417 |
| XEC@2004-01-02 |  | -0.049% | -1.8% | 2368 |
| ALNY@2004-05-28 | ALNY | 0.048% | 1.8% | 1448 |
| CWEI@2004-01-02 |  | -0.048% | -1.8% | 949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00373 | 112.4% | -0.4188% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00333 | 108.0% | -0.3598% | -1.3% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00503 | 61.9% | -0.3115% | -1.2% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00436 | 71.5% | 0.3114% | 1.2% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00496 | 55.9% | -0.2774% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00182 | 146.0% | 0.2658% | 1.0% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00517 | -48.7% | -0.2517% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00179 | 124.5% | 0.2233% | 0.8% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00282 | -78.8% | 0.2224% | 0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00344 | -64.1% | -0.2206% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 57% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.71% against 2.61%).
- Against the market: long side 0.54% a year (Sharpe 0.24), short side 2.08% (Sharpe 0.94; positive = its names lagged the market); long share 21%. Raw: long 8.41%, short -5.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.71% | 0.61 | 0.27 |
| mid | 35% | 0.90% | 0.63 | 0.34 |
| high | 38% | 0.99% | 0.78 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.090% | 3.4% | 1172 |
| CWEI@2004-01-02 |  | -0.079% | -3.0% | 897 |
| WLT@2004-01-02 | WLT | -0.072% | -2.7% | 625 |
| PDC@2004-01-05 | PES | 0.071% | 2.7% | 688 |
| BTE@2006-03-27 | BTE | -0.056% | -2.2% | 853 |
| CLF@2004-01-02 | CLF | -0.053% | -2.0% | 1479 |
| WNR@2006-01-19 |  | 0.053% | 2.0% | 1365 |
| ASBC@2004-01-02 | ASB | 0.053% | 2.0% | 1929 |
| CVI@2007-10-23 | CVI | -0.052% | -2.0% | 2211 |
| BBG@2004-12-10 | HPR | 0.051% | 2.0% | 1080 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00358 | 146.0% | 0.5222% | 2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00217 | 119.6% | 0.2596% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00206 | 108.0% | -0.2225% | -0.9% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00387 | 55.9% | -0.2166% | -0.8% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00420 | 51.2% | -0.2151% | -0.8% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00346 | 61.9% | -0.2143% | -0.8% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00424 | -48.7% | -0.2067% | -0.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00248 | -82.8% | -0.2055% | -0.8% | yes |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00302 | -65.9% | -0.1990% | -0.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00296 | 66.2% | -0.1957% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.08 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **77,863**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
