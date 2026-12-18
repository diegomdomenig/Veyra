# r2_ps56_rev_gate_ac_lag__rho2

PS56 main with rho_2 alone (the lag the unsmoothed book earns).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.42 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / 49% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.37 |
| Sharpe, net, traded one session later | -1.81 |
| Sharpe, net of the cost model ($100M) | -5.25 |
| annual return, net of 5 bps | -2.62% |
| daily turnover | 18.7% |
| cost-model cost a year | 7.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.10 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.08 | 0.04 |
| residual Sharpe after momentum and reversal | 0.42 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.13 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.92 | 0.66 |
| P&L t-stat, gross, unsmoothed | 0.26 | 0.15 |
| Sharpe, gross, best-net half-life | -0.01 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.94 | -1.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.20 | **0.42** | -0.02 | -0.08 | 0.06 |
| unsmoothed (h0) | 0.08 | 0.25 | -0.00 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.08 | -0.07 | 0.04 | 0.02 | 0.02 | -0.18 | 0.05 | -0.01 | -0.04 | 0.03 | 0.01 | 0.02 | 0.00 | -0.02 | 0.06 | -1.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.17 | 0.08 | -15.99% | 15.84% | 125.7% |
| 2 | -7.37 | 0.20 | -10.34% | 10.38% | 82.4% |
| 5 | -5.38 | 0.13 | -7.24% | 7.16% | 56.9% |
| 10 | -4.11 | 0.19 | -5.23% | 5.23% | 41.5% |
| 20 | -3.07 | 0.17 | -3.82% | 3.78% | 30.0% |
| 40 | -2.31 | 0.03 | -2.98% | 2.77% | 22.0% |
| 60 | -1.94 | -0.01 | -2.62% | 2.36% | 18.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.06 | -0.03 | -0.07 | -0.05 | -0.01 | -0.02 | -0.02 | -0.05 | 0.04 | 0.00 | 0.04 | 0.01 | -0.03 | 0.02 | -0.03 | 0.03 | 0.12 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.53 | -9.99 | 0.63 | -20.43 | 2.49 | 0.23 |
| 2013 | 0.19 | 2.62 | -9.53 | 1.96 | -18.84 | 1.48 | -0.95 |
| 2014 | 0.19 | 1.53 | -8.31 | 1.36 | -17.01 | -0.26 | -2.23 |
| 2015 | -0.24 | 0.11 | -9.91 | -0.98 | -18.60 | -0.48 | -2.37 |
| 2016 | -0.01 | -0.52 | -9.97 | -0.34 | -16.11 | -0.43 | -2.83 |
| 2017 | -0.17 | -1.39 | -12.21 | -0.23 | -18.34 | -1.61 | -3.97 |
| 2018 | 0.37 | 2.12 | -9.32 | 2.82 | -14.39 | -0.68 | -2.96 |
| 2019 | 0.09 | 1.03 | -9.40 | 0.38 | -17.09 | 1.61 | -0.31 |
| 2020 | 0.02 | -0.89 | -4.45 | -0.96 | -7.23 | -1.37 | -2.89 |
| 2021 | -0.11 | -0.59 | -7.27 | -0.88 | -13.05 | -0.18 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.20

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.34% against 0.29%).
- Against the market: long side 0.15% a year (Sharpe 0.19), short side 0.15% (Sharpe 0.17; positive = its names lagged the market); long share 49%. Raw: long 8.01%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 0.34% | 0.43 | 0.34 |
| mid | 15% | 0.04% | 0.05 | 0.33 |
| high | -34% | -0.10% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.039% | 13.6% | 1340 |
| ARIA@2004-01-02 |  | 0.038% | 13.2% | 1255 |
| VSTO@2015-02-10 | VSTO | 0.033% | 11.6% | 1491 |
| ACHC@2011-11-01 | ACHC | 0.030% | 10.7% | 2266 |
| OMI@2004-01-02 | OMI | -0.029% | -10.1% | 2367 |
| CVNA@2017-04-28 | CVNA | 0.029% | 10.0% | 903 |
| ZONA@2004-01-02 | RPRX | 0.026% | 8.9% | 674 |
| ICPT@2012-10-11 | ICPT | -0.025% | -8.9% | 2014 |
| CARA@2014-01-31 | CARA | -0.025% | -8.8% | 1382 |
| BWS@2004-01-02 | CAL | 0.025% | 8.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00155 | 146.0% | -0.2268% | -7.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00194 | 84.4% | -0.1640% | -5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1415% | 5.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00193 | 67.9% | 0.1309% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1298% | -4.5% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00229 | -55.6% | 0.1274% | 4.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00212 | -60.0% | -0.1272% | -4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00132 | 95.2% | 0.1255% | 4.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00154 | 81.1% | 0.1252% | 4.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | -0.00214 | -58.4% | 0.1251% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -141% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.20% against 0.10%).
- Against the market: long side -0.07% a year (Sharpe -0.11), short side 0.18% (Sharpe 0.25; positive = its names lagged the market); long share -67%. Raw: long 7.81%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.08% | 0.12 | 0.34 |
| mid | 21% | 0.02% | 0.03 | 0.33 |
| high | -2% | -0.00% | -0.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.034% | 32.8% | 1251 |
| ICPT@2012-10-11 | ICPT | -0.031% | -30.1% | 2013 |
| RAD@2004-01-02 | RAD | 0.026% | 25.8% | 1488 |
| HOLI@2008-08-01 | HOLI | 0.026% | 25.6% | 2390 |
| MGNX@2013-10-10 | MGNX | -0.026% | -25.5% | 1742 |
| SEDG@2015-03-26 | SEDG | -0.025% | -24.5% | 1449 |
| ACHC@2011-11-01 | ACHC | 0.025% | 24.0% | 2266 |
| PLCE@2004-01-02 | PLCE | -0.025% | -24.0% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.024% | -23.9% | 1951 |
| TALO@2018-05-10 | TALO | 0.024% | 23.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1752% | -17.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00108 | 146.0% | -0.1580% | -15.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00089 | 172.2% | 0.1530% | 15.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00088 | 168.1% | 0.1472% | 14.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1278% | 12.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00052 | 230.9% | -0.1203% | -11.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00163 | 67.9% | 0.1104% | 10.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00038 | 281.1% | -0.1070% | -10.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00071 | 130.0% | -0.0922% | -9.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00108 | 83.4% | -0.0899% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **65,837**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
