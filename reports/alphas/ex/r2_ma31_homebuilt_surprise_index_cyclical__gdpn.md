# r2_ma31_homebuilt_surprise_index_cyclical__gdpn

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: GDPNow revisions only (from 2014-08).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.07 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.00 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 12% / 140% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.31.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.29 | 0.14 |
| residual Sharpe after momentum and reversal | 0.07 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.23 |
| rank IC x 100 | -0.06 | 0.17 |
| IC t-stat | -0.35 | 0.60 |
| P&L t-stat, gross, unsmoothed | -0.90 | 0.44 |
| Sharpe, gross, best-net half-life | -0.01 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.03 |
| best-net half-life | 60 | 5 |
| style R² | 0.06 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.02 | **0.07** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.29 | -0.28 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.04 | -0.05 | 0.03 | -0.07 | -0.06 | 0.10 | 0.12 | -0.08 | 0.04 | -0.04 | -0.02 | -0.06 | 0.03 | 0.06 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.29 | -2.01% | 1.29% | 10.2% |
| 2 | -0.82 | -0.10 | -1.53% | 1.16% | 9.2% |
| 5 | -0.55 | 0.02 | -1.02% | 0.88% | 7.0% |
| 10 | -0.55 | -0.03 | -1.01% | 0.77% | 6.1% |
| 20 | -0.59 | -0.19 | -1.08% | 0.56% | 4.4% |
| 40 | -0.40 | -0.08 | -0.73% | 0.41% | 3.2% |
| 60 | -0.32 | -0.01 | -0.57% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.09 | -0.03 | 0.02 | 0.04 | -0.09 | -0.05 | -0.07 | 0.00 | -0.01 | -0.10 | 0.01 | -0.06 | -0.15 | -0.23 | -0.34 | -0.31 | -0.20 | -0.19 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.15 | -0.09 | -1.19 | -0.27 | -1.79 | 0.24 | -0.22 |
| 2015 | -0.38 | -0.49 | -1.01 | -0.60 | -1.22 | 0.22 | -0.18 |
| 2016 | -0.39 | 0.27 | -0.17 | -1.25 | -1.86 | -0.52 | -0.84 |
| 2017 | 0.38 | 0.91 | 0.21 | 1.13 | 0.12 | 0.52 | 0.15 |
| 2018 | -0.27 | -0.56 | -1.77 | -0.38 | -2.15 | -1.40 | -1.77 |
| 2019 | -0.39 | -0.46 | -1.05 | -1.01 | -2.03 | 0.30 | -0.01 |
| 2020 | 0.20 | 0.53 | 0.03 | -0.03 | -0.61 | 0.30 | -0.11 |
| 2021 | 0.40 | 0.07 | -0.81 | 0.43 | -0.53 | 0.23 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.02

- Top 1% of name-days: 89% of the gross P&L (12% of the absolute contributions); top 10 names: 140%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.04%).
- Against the market: long side 0.40% a year (Sharpe 0.36), short side -0.36% (Sharpe -0.32; positive = its names lagged the market); long share 870%. Raw: long 5.48%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -204% | -0.09% | -0.10 | 0.23 |
| mid | 322% | 0.14% | 0.15 | 0.24 |
| high | -18% | -0.01% | -0.01 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAME@2006-05-09 | HK | -0.054% | -121.2% | 313 |
| PTCT@2013-06-20 | PTCT | 0.047% | 105.6% | 1509 |
| PBF@2012-12-13 | PBF | 0.042% | 94.8% | 1658 |
| MCFT@2015-07-17 | MCFT | 0.036% | 81.6% | 438 |
| DK@2006-05-04 | DK | -0.035% | -79.8% | 1845 |
| TNDM@2013-11-14 | TNDM | -0.032% | -71.6% | 585 |
| BCEI@2011-12-15 |  | 0.031% | 69.4% | 1149 |
| HL@2004-01-02 | HL | 0.030% | 67.9% | 652 |
| ANGI@2011-11-17 | ANGI | -0.029% | -66.0% | 1613 |
| AIMT@2015-08-06 |  | 0.026% | 59.2% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-04 | RAME@2006-05-09 | HK | -0.08311 | 7.1% | -0.5897% | -132.9% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | 0.01249 | 26.8% | 0.3344% | 75.4% |  |
| 2020-08-04 | HL@2004-01-02 | HL | 0.03264 | 8.2% | 0.2686% | 60.5% |  |
| 2019-09-09 | TNDM@2013-11-14 | TNDM | 0.02854 | -9.4% | -0.2672% | -60.2% |  |
| 2020-04-03 | AGYS@2004-01-02 | AGYS | 0.02409 | -10.6% | -0.2560% | -57.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2216% | 49.9% |  |
| 2015-11-03 | CZN@2004-01-02 | FTR | 0.03226 | -6.8% | -0.2188% | -49.3% |  |
| 2020-04-03 | CPF@2004-01-02 | CPF | 0.02048 | -9.5% | -0.1948% | -43.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00196 | -84.5% | -0.1659% | -37.4% | yes |
| 2020-04-06 | AGYS@2004-01-02 | AGYS | 0.01019 | 15.7% | 0.1600% | 36.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 90% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.59% against -0.54%).
- Against the market: long side 0.12% a year (Sharpe 0.11), short side -0.65% (Sharpe -0.58; positive = its names lagged the market); long share -23%. Raw: long 5.20%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.15% | -0.16 | 0.23 |
| mid | 56% | -0.30% | -0.33 | 0.24 |
| high | 16% | -0.09% | -0.08 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.043% | -8.0% | 1509 |
| AMCXV@2011-06-16 | AMCX | 0.032% | -6.0% | 1845 |
| CLNE@2007-05-25 | CLNE | -0.029% | 5.5% | 464 |
| DXCM@2005-04-14 | DXCM | -0.025% | 4.7% | 1845 |
| NVAX@2004-01-02 | NVAX | -0.025% | 4.6% | 924 |
| REGI@2012-01-19 | REGI | -0.025% | 4.6% | 1782 |
| DK@2006-05-04 | DK | -0.024% | 4.5% | 1845 |
| TRIP@2011-12-21 | TRIP | 0.023% | -4.2% | 1845 |
| SIG@2004-11-16 | SIG | -0.023% | 4.2% | 1845 |
| PCLN@2004-01-02 | BKNG | 0.022% | -4.1% | 1845 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -4.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | 3.0% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00126 | 121.7% | 0.1528% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -2.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | 2.3% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | 2.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | -2.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | -2.1% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -2.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00168 | -64.1% | -0.1078% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.24 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **70,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
