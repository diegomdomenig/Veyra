# r2_ma31_homebuilt_surprise_index_cyclical__cycmom_ctrl

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: control: the exposure signed by the purged CYC factor's return over the 63 sessions through t-1 (factor momentum in place of the index).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.59 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.53 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 12% / -9% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.53 |
| best-gross half-life | 20 | 5 |
| Sharpe, gross, unsmoothed | -0.02 | 0.21 |
| residual Sharpe after momentum and reversal | 0.59 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.53 |
| rank IC x 100 | -0.00 | 0.16 |
| IC t-stat | -0.03 | 0.69 |
| P&L t-stat, gross, unsmoothed | -0.06 | 0.59 |
| Sharpe, gross, best-net half-life | 0.55 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.25 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.55 | **0.59** | 0.08 | -0.06 | 0.05 |
| unsmoothed (h0) | -0.02 | -0.02 | 0.06 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.16 | 0.10 | 0.03 | 0.01 | -0.00 | 0.15 | 0.13 | 0.10 | 0.04 | -0.15 | -0.18 | -0.22 | -0.14 | 0.07 | 0.11 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.02 | -1.96% | 1.67% | 13.3% |
| 2 | -0.59 | 0.15 | -1.16% | 1.19% | 9.5% |
| 5 | -0.23 | 0.38 | -0.45% | 0.94% | 7.5% |
| 10 | -0.14 | 0.35 | -0.27% | 0.70% | 5.5% |
| 20 | 0.12 | 0.55 | 0.22% | 0.59% | 4.7% |
| 40 | 0.06 | 0.45 | 0.12% | 0.50% | 4.0% |
| 60 | 0.04 | 0.39 | 0.07% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.04 | 0.14 | 0.14 | 0.21 | 0.16 | 0.20 | 0.14 | 0.23 | 0.22 | 0.14 | 0.18 | 0.18 | 0.29 | 0.25 | 0.19 | 0.27 | 0.25 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.33 | 0.49 | -0.27 | -1.91 | 1.33 | 0.49 |
| 2013 | 0.57 | 1.43 | 0.83 | 1.77 | 0.09 | 1.43 | 0.83 |
| 2014 | -0.10 | -0.38 | -0.90 | -0.95 | -2.43 | -0.38 | -0.90 |
| 2015 | -0.17 | 0.03 | -0.44 | -0.65 | -1.92 | 0.03 | -0.44 |
| 2016 | -0.43 | 0.03 | -0.36 | 0.01 | -0.57 | 0.03 | -0.36 |
| 2017 | 0.42 | 0.54 | 0.11 | 0.80 | -0.15 | 0.54 | 0.11 |
| 2018 | -0.05 | -0.13 | -0.52 | -0.06 | -0.64 | -0.13 | -0.52 |
| 2019 | -0.51 | -0.11 | -0.48 | -1.65 | -2.61 | -0.11 | -0.48 |
| 2020 | 0.65 | 2.58 | 2.29 | 1.99 | 1.25 | 2.58 | 2.29 |
| 2021 | -0.37 | 0.12 | -0.32 | -0.88 | -1.72 | 0.12 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.55

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.02% against 1.06%).
- Against the market: long side 0.98% a year (Sharpe 0.86), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 8.85%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.21% | 0.21 | 0.31 |
| mid | 16% | 0.17% | 0.16 | 0.33 |
| high | 65% | 0.69% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.037% | 3.4% | 2181 |
| SM@2004-01-02 | SM | -0.036% | -3.4% | 2307 |
| OMI@2004-01-02 | OMI | -0.030% | -2.9% | 2367 |
| STRP@2013-08-01 |  | 0.029% | 2.7% | 248 |
| CLR@2007-05-15 | CLR | 0.027% | 2.5% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.026% | -2.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.026% | -2.4% | 985 |
| ANF@2004-01-02 | ANF | -0.025% | -2.4% | 2517 |
| CRK@2004-01-02 | CRK | -0.024% | -2.2% | 839 |
| YELL@2004-01-02 | YRCW | -0.024% | -2.2% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00130 | 171.6% | 0.2234% | 2.1% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | -0.00355 | 53.7% | -0.1907% | -1.8% |  |
| 2016-01-12 | BURL@2013-10-02 | BURL | 0.01300 | 14.4% | 0.1873% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1785% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1672% | 1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00127 | 121.7% | -0.1551% | -1.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00181 | -84.5% | -0.1531% | -1.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00115 | 124.5% | 0.1433% | 1.4% |  |
| 2016-05-09 | OVAS@2013-04-30 | OVAS | -0.00920 | 15.5% | -0.1428% | -1.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00199 | 71.6% | -0.1425% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -154% of the gross P&L (11% of the absolute contributions); top 10 names: 250%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.06% against -0.04%).
- Against the market: long side 0.47% a year (Sharpe 0.40), short side -0.51% (Sharpe -0.42; positive = its names lagged the market); long share -981%. Raw: long 8.34%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 819% | -0.32% | -0.32 | 0.31 |
| mid | 67% | -0.03% | -0.03 | 0.33 |
| high | -785% | 0.31% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.031% | -77.7% | 2475 |
| CRC@2014-12-01 | CRC | -0.029% | 74.9% | 626 |
| CTRN@2005-05-18 | CTRN | -0.027% | 68.8% | 2517 |
| BAS@2005-12-09 | BAS | -0.027% | 68.1% | 1383 |
| NVAX@2004-01-02 | NVAX | 0.027% | -68.1% | 985 |
| MW@2004-01-02 | TLRD | -0.025% | 64.3% | 1948 |
| INCY@2004-01-02 | INCY | -0.025% | 62.4% | 2517 |
| ASF@2004-01-02 | NSP | -0.023% | 59.4% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.023% | -59.0% | 2517 |
| ATI@2004-01-02 | ATI | -0.023% | 57.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -55.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | -41.3% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | 38.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -35.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | -31.7% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | -31.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00131 | 88.3% | -0.1155% | 29.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | -29.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | -28.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -27.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.01 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **70,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
