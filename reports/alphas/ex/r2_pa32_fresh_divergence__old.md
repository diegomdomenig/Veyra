# r2_pa32_fresh_divergence__old

The other side of the thesis: follow gaps open more than 15 sessions (plus the mean of z over them, zero for other pairs).

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.18 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.41 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 14% / 30% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.32 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.03 | -0.01 |
| residual Sharpe after momentum and reversal | 0.18 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.32 |
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 1.84 | 1.89 |
| P&L t-stat, gross, unsmoothed | 0.08 | -0.02 |
| Sharpe, gross, best-net half-life | 0.42 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.86 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.42 | **0.18** | 0.77 | -0.00 | 0.88 |
| unsmoothed (h0) | 0.03 | -0.16 | 0.25 | -0.04 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.15 | 0.01 | -0.03 | -0.03 | 0.89 | -0.02 | 0.41 | 0.17 | -0.36 | -0.38 | -0.26 | -0.29 | 0.29 | 0.86 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 0.03 | -2.09% | 2.01% | 15.9% |
| 2 | -0.59 | 0.08 | -1.46% | 1.46% | 11.6% |
| 5 | -0.20 | 0.28 | -0.54% | 1.08% | 8.5% |
| 10 | 0.09 | 0.35 | 0.28% | 0.61% | 4.8% |
| 20 | 0.13 | 0.34 | 0.48% | 0.46% | 3.6% |
| 40 | 0.24 | 0.42 | 0.89% | 0.40% | 3.2% |
| 60 | 0.23 | 0.39 | 0.85% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.44 | 0.37 | 0.38 | 0.39 | 0.33 | 0.36 | 0.30 | 0.29 | 0.43 | 0.45 | 0.38 | 0.42 | 0.48 | 0.49 | 0.49 | 0.44 | 0.46 | 0.48 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.07 | -0.28 | -0.34 | -1.78 | -0.07 | -0.28 |
| 2013 | 0.62 | 0.34 | 0.08 | 0.93 | -0.70 | 0.34 | 0.08 |
| 2014 | 0.25 | -0.14 | -0.42 | 0.14 | -1.48 | -0.14 | -0.42 |
| 2015 | 1.19 | 1.59 | 1.43 | 1.43 | 0.45 | 1.59 | 1.43 |
| 2016 | 0.42 | -1.07 | -1.24 | 0.24 | -1.14 | -1.07 | -1.24 |
| 2017 | -0.02 | 0.83 | 0.63 | -0.44 | -1.48 | 0.83 | 0.63 |
| 2018 | 0.57 | 0.62 | 0.43 | 0.44 | -0.57 | 0.62 | 0.43 |
| 2019 | -0.99 | -0.14 | -0.30 | -1.95 | -2.98 | -0.14 | -0.30 |
| 2020 | 0.38 | 0.72 | 0.58 | -0.24 | -0.86 | 0.72 | 0.58 |
| 2021 | 1.12 | 1.08 | 0.91 | 0.31 | -0.63 | 1.08 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.42

- Top 1% of name-days: -65% of the gross P&L (14% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.52% against 1.54%).
- Against the market: long side 1.17% a year (Sharpe 0.59), short side 0.39% (Sharpe 0.20; positive = its names lagged the market); long share 75%. Raw: long 8.86%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.08% | -0.06 | 0.32 |
| mid | 73% | 1.13% | 0.67 | 0.34 |
| high | 32% | 0.49% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.061% | 4.0% | 672 |
| ENPH@2012-03-30 | ENPH | 0.059% | 3.8% | 935 |
| OMI@2004-01-02 | OMI | 0.047% | 3.0% | 2349 |
| SCST@2004-01-02 | SAIA | 0.047% | 3.0% | 2515 |
| EHTH@2006-10-13 | EHTH | 0.046% | 3.0% | 1813 |
| TDW@2004-01-02 | TDW | 0.044% | 2.9% | 1456 |
| OCN@2004-01-02 | OCN | 0.042% | 2.7% | 1121 |
| WLT@2004-01-02 | WLT | 0.041% | 2.6% | 670 |
| ODFL@2004-01-02 | ODFL | 0.038% | 2.4% | 2515 |
| TWP@2004-01-02 | TREX | 0.037% | 2.4% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00176 | 145.0% | 0.2557% | 1.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00277 | 70.5% | 0.1958% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00228 | -81.2% | -0.1850% | -1.2% | yes |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00176 | 101.1% | 0.1782% | 1.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00176 | 87.3% | 0.1536% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00159 | 87.7% | -0.1394% | -0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00132 | 103.9% | 0.1375% | 0.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00212 | 64.4% | 0.1364% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00080 | 151.2% | 0.1213% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00162 | 74.6% | -0.1211% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -1494% of the gross P&L (12% of the absolute contributions); top 10 names: 222%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.05%).
- Against the market: long side 0.23% a year (Sharpe 0.22), short side -0.17% (Sharpe -0.16; positive = its names lagged the market); long share 414%. Raw: long 3.61%, short -3.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.00% | 0.00 | 0.18 |
| mid | 541% | 0.29% | 0.35 | 0.18 |
| high | -444% | -0.24% | -0.30 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | -0.025% | -46.6% | 403 |
| MHK@2004-01-02 | MHK | 0.023% | 41.7% | 1378 |
| DPII@2004-01-02 | INFI | 0.022% | 40.5% | 557 |
| TSLA@2010-06-29 | TSLA | 0.021% | 38.6% | 1398 |
| CDE@2004-01-02 | CDE | 0.021% | 38.2% | 1141 |
| TRGP@2010-12-07 | TRGP | 0.021% | 37.7% | 1406 |
| IFSIA@2004-01-02 | TILE | -0.020% | -37.3% | 1402 |
| UNFI@2004-01-02 | UNFI | 0.020% | 37.3% | 1384 |
| ALNY@2004-05-28 | ALNY | 0.020% | 36.8% | 1382 |
| WWE@2004-01-02 | WWE | 0.019% | 34.9% | 1410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1947% | -35.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00109 | 119.6% | -0.1309% | -24.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00134 | -81.2% | -0.1088% | -20.0% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00074 | 145.0% | 0.1079% | 19.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00119 | 87.3% | 0.1040% | 19.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00121 | -81.4% | 0.0989% | 18.2% | yes |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00138 | 70.0% | 0.0965% | 17.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00057 | 168.1% | -0.0963% | -17.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00129 | 70.5% | 0.0913% | 16.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00098 | -89.9% | 0.0880% | 16.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.48 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **73,971**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
