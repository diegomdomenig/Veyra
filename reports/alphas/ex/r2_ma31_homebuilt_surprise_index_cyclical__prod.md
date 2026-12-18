# r2_ma31_homebuilt_surprise_index_cyclical__prod

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: production releases only (industrial production, capital-goods orders, the Philadelphia and Empire surveys).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.09 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.06 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2858% / 11% / 44268% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.17 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.44 |
| residual Sharpe after momentum and reversal | -0.09 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.15 |
| rank IC x 100 | 0.02 | -0.05 |
| IC t-stat | 0.16 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.25 | -1.30 |
| Sharpe, gross, best-net half-life | -0.06 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.00 | **-0.09** | 0.04 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.08 | -0.16 | 0.04 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.01 | -0.02 | 0.01 | -0.00 | -0.01 | -0.09 | -0.02 | -0.01 | 0.01 | -0.01 | 0.05 | -0.03 | -0.05 | 0.02 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.08 | -1.57% | 1.16% | 9.2% |
| 2 | -0.70 | 0.00 | -1.37% | 1.12% | 8.9% |
| 5 | -0.92 | -0.28 | -1.80% | 1.01% | 8.0% |
| 10 | -1.11 | -0.53 | -2.16% | 0.89% | 7.1% |
| 20 | -0.96 | -0.43 | -1.89% | 0.80% | 6.4% |
| 40 | -0.64 | -0.20 | -1.25% | 0.61% | 4.8% |
| 60 | -0.45 | -0.06 | -0.88% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | 0.01 | -0.08 | -0.12 | -0.12 | -0.10 | -0.09 | -0.13 | -0.14 | -0.10 | -0.11 | -0.00 | 0.03 | -0.05 | -0.04 | -0.06 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.95 | 0.88 | 1.79 | 0.69 | 1.05 | 0.38 |
| 2013 | 0.58 | 1.92 | 0.55 | 1.73 | 0.37 | -0.60 | -1.25 |
| 2014 | 0.33 | -0.06 | -1.36 | 0.73 | -0.63 | 0.52 | -0.05 |
| 2015 | -0.65 | -0.91 | -1.66 | -1.11 | -1.82 | 1.41 | 1.04 |
| 2016 | 0.48 | 0.40 | -0.03 | 0.42 | 0.02 | -0.18 | -0.41 |
| 2017 | -0.23 | -0.65 | -1.17 | -0.83 | -1.59 | -1.57 | -1.95 |
| 2018 | 0.07 | -0.45 | -1.42 | -0.16 | -1.18 | 0.42 | -0.06 |
| 2019 | 0.07 | 0.51 | -0.05 | 0.60 | 0.12 | 0.82 | 0.41 |
| 2020 | -0.96 | -0.95 | -1.43 | -1.49 | -1.94 | -1.47 | -1.78 |
| 2021 | -0.11 | -0.46 | -1.04 | -0.99 | -1.65 | -0.26 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.00

- Top 1% of name-days: -2858% of the gross P&L (11% of the absolute contributions); top 10 names: 44268%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.12% against 0.00%).
- Against the market: long side 0.53% a year (Sharpe 0.46), short side -0.54% (Sharpe -0.44; positive = its names lagged the market); long share -11232%. Raw: long 8.40%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 218336% | 0.87% | 0.84 | 0.31 |
| mid | -41908% | -0.17% | -0.17 | 0.33 |
| high | -176328% | -0.70% | -0.61 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | 0.050% | 12526.6% | 1658 |
| XEC@2004-01-02 |  | 0.049% | 12344.1% | 2475 |
| ANGI@2011-11-17 | ANGI | -0.048% | -12012.7% | 1718 |
| CHEF@2011-07-28 | CHEF | 0.045% | 11299.8% | 480 |
| DVN@2004-01-02 | DVN | 0.043% | 10920.7% | 2517 |
| SM@2004-01-02 | SM | 0.037% | 9396.6% | 2307 |
| HAL@2004-01-02 | HAL | -0.035% | -8869.9% | 2517 |
| ATRO@2004-01-02 | ATRO | 0.035% | 8699.9% | 1572 |
| KSS@2004-01-02 | KSS | -0.035% | -8690.3% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.034% | 8653.3% | 2097 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2208% | 5552.2% |  |
| 2015-03-02 | LL@2007-11-09 | LL | -0.00855 | -25.1% | 0.2148% | 5402.2% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.00458 | 45.6% | 0.2091% | 5259.9% |  |
| 2014-04-21 | AVII@2004-01-02 | SRPT | -0.00453 | 39.3% | -0.1780% | -4476.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00194 | -84.5% | 0.1642% | 4128.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00130 | 121.7% | 0.1576% | 3963.7% |  |
| 2019-07-22 | CADE@2017-04-13 | CADE | -0.00752 | -19.1% | 0.1438% | 3617.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1427% | 3588.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00108 | 124.5% | -0.1344% | -3381.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00140 | -86.4% | -0.1205% | -3030.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: -149%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.28% against -0.16%).
- Against the market: long side 0.41% a year (Sharpe 0.35), short side -0.57% (Sharpe -0.47; positive = its names lagged the market); long share -247%. Raw: long 8.28%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -448% | 0.72% | 0.71 | 0.31 |
| mid | 106% | -0.17% | -0.18 | 0.33 |
| high | 442% | -0.71% | -0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBF@2012-12-13 | PBF | 0.056% | -34.6% | 1658 |
| ANGI@2011-11-17 | ANGI | -0.046% | 28.2% | 1718 |
| DVN@2004-01-02 | DVN | 0.044% | -27.5% | 2517 |
| CHEF@2011-07-28 | CHEF | 0.044% | -26.9% | 480 |
| XEC@2004-01-02 |  | 0.043% | -26.7% | 2475 |
| KSS@2004-01-02 | KSS | -0.036% | 22.2% | 2517 |
| HOC@2004-01-02 | HFC | 0.035% | -21.4% | 2517 |
| ALGT@2006-12-08 | ALGT | 0.034% | -20.8% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.033% | -20.7% | 2097 |
| ERI@2014-09-22 | CZR | 0.033% | -20.6% | 858 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -13.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | -10.0% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1528% | -9.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -8.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | 7.7% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | 7.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | -7.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | -7.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | 6.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.12 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **70,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
