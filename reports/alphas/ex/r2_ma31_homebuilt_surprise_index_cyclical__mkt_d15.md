# r2_ma31_homebuilt_surprise_index_cyclical__mkt_d15

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: ``__mkt`` with decay 15.

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.68 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.67 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 11.9% |
| cost-model cost a year | 4.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.58.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.28 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.68 | 0.07 |
| residual Sharpe after momentum and reversal | 0.68 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.27 |
| rank IC x 100 | 0.26 | 0.11 |
| IC t-stat | 1.44 | 0.33 |
| P&L t-stat, gross, unsmoothed | 2.03 | 0.20 |
| Sharpe, gross, best-net half-life | 0.70 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.04 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.70 | **0.68** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.68 | 0.67 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.01 | -0.00 | 0.01 | 0.06 | 0.03 | -0.01 | 0.03 | -0.02 | 0.01 | -0.00 | -0.01 | 0.01 | 0.01 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.68 | -0.70% | 2.21% | 17.5% |
| 2 | -0.18 | 0.59 | -0.50% | 1.84% | 14.6% |
| 5 | 0.04 | 0.70 | 0.12% | 1.51% | 11.9% |
| 10 | -0.09 | 0.51 | -0.25% | 1.31% | 10.4% |
| 20 | -0.42 | 0.09 | -1.10% | 1.09% | 8.7% |
| 40 | -0.28 | 0.13 | -0.72% | 0.81% | 6.5% |
| 60 | -0.14 | 0.23 | -0.36% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.17 | 0.19 | 0.30 | 0.24 | 0.07 | 0.01 | -0.03 | 0.03 | -0.03 | -0.14 | -0.07 | 0.00 | -0.02 | -0.05 | -0.18 | -0.07 | -0.06 | -0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.34 | 2.67 | 1.89 | 3.34 | 2.15 | 2.67 | 1.89 |
| 2013 | 0.20 | 0.58 | -0.58 | 0.44 | -0.90 | 0.58 | -0.58 |
| 2014 | 0.94 | 2.37 | 1.53 | 1.88 | 0.64 | 2.37 | 1.53 |
| 2015 | -0.11 | -0.45 | -1.13 | 0.42 | -0.67 | -0.45 | -1.13 |
| 2016 | 0.16 | 0.22 | -0.24 | 0.38 | -0.28 | 0.22 | -0.24 |
| 2017 | 0.28 | 0.82 | 0.30 | 0.85 | -0.18 | 0.82 | 0.30 |
| 2018 | 0.32 | -0.21 | -1.10 | 0.69 | -0.45 | -0.21 | -1.10 |
| 2019 | -0.29 | 1.39 | 0.69 | -0.20 | -0.92 | 1.39 | 0.69 |
| 2020 | -0.32 | 0.45 | 0.14 | 0.43 | -0.07 | 0.45 | 0.14 |
| 2021 | 0.05 | -0.37 | -1.23 | -0.32 | -1.57 | -0.37 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.70

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.78% against 1.87%).
- Against the market: long side 1.35% a year (Sharpe 0.90), short side 0.52% (Sharpe 0.35; positive = its names lagged the market); long share 72%. Raw: long 9.22%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.00% | 0.88 | 0.31 |
| mid | 26% | 0.49% | 0.42 | 0.33 |
| high | 21% | 0.39% | 0.30 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.068% | 3.6% | 1508 |
| PTCT@2013-06-20 | PTCT | 0.054% | 2.9% | 1509 |
| CLNE@2007-05-25 | CLNE | -0.040% | -2.1% | 1136 |
| TPX@2004-01-02 | TPX | 0.038% | 2.0% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.031% | -1.7% | 1718 |
| WWE@2004-01-02 | WWE | 0.031% | 1.7% | 2517 |
| HIIQ@2013-02-08 |  | -0.031% | -1.6% | 438 |
| SCSS@2004-01-02 | SNBR | 0.029% | 1.5% | 2517 |
| MRO@2004-01-02 | MRO | 0.029% | 1.5% | 2454 |
| XEC@2004-01-02 |  | 0.028% | 1.5% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | IMGN@2004-01-02 | IMGN | 0.04675 | 13.7% | 0.6388% | 3.4% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00798 | 37.8% | -0.3016% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2212% | 1.2% |  |
| 2016-05-05 | CLF@2004-01-02 | CLF | 0.01677 | -12.7% | -0.2136% | -1.1% |  |
| 2019-02-06 | CDE@2004-01-02 | CDE | -0.08430 | -2.5% | 0.2124% | 1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00200 | -84.5% | -0.1691% | -0.9% | yes |
| 2018-10-02 | VRAY@2016-03-31 | VRAY | 0.05733 | -2.9% | -0.1641% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00128 | 121.7% | -0.1557% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1433% | -0.8% |  |
| 2021-02-19 | PBF@2012-12-13 | PBF | -0.00982 | 14.6% | -0.1431% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.58% against 1.76%).
- Against the market: long side 1.30% a year (Sharpe 0.89), short side 0.46% (Sharpe 0.31; positive = its names lagged the market); long share 74%. Raw: long 9.16%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.69% | 0.62 | 0.31 |
| mid | 41% | 0.72% | 0.64 | 0.33 |
| high | 20% | 0.35% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.058% | 3.3% | 1677 |
| TPX@2004-01-02 | TPX | 0.057% | 3.3% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.056% | 3.2% | 1509 |
| CHEF@2011-07-28 | CHEF | 0.046% | 2.6% | 480 |
| XEC@2004-01-02 |  | 0.042% | 2.4% | 2475 |
| VRTV@2014-07-02 | VRTV | 0.040% | 2.3% | 624 |
| XON@2013-08-08 |  | 0.039% | 2.2% | 1026 |
| BWS@2004-01-02 | CAL | -0.039% | -2.2% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.039% | 2.2% | 1257 |
| CHGO@2004-01-02 | BJRI | 0.038% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | 1.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00197 | -84.5% | -0.1663% | -0.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | -0.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | 0.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00157 | -86.4% | 0.1356% | 0.8% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00117 | 112.4% | 0.1313% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1303% | 0.7% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | 0.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00187 | 65.2% | -0.1217% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1204% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.26 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **71,465**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
