# r2_pa57_ll_big_small_ind__ewm2_mkt

PA57 (ON-t) with the leaders' past residuals as an exponentially weighted mean, half-life 2 sessions, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 15% / -31% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 8.2% |
| cost-model cost a year | 3.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.02 |
| residual Sharpe after momentum and reversal | 0.13 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.26 |
| rank IC x 100 | -0.01 | 0.02 |
| IC t-stat | -0.09 | 0.13 |
| P&L t-stat, gross, unsmoothed | -0.10 | 0.07 |
| Sharpe, gross, best-net half-life | 0.22 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.13** | 0.15 | -0.06 | 0.16 |
| unsmoothed (h0) | -0.03 | 0.15 | -0.01 | -0.12 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.11 | 0.04 | -0.03 | -0.03 | 0.31 | 0.11 | 0.15 | 0.13 | -0.21 | -0.17 | -0.14 | -0.12 | 0.18 | 0.16 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.41 | -0.03 | -10.14% | 9.83% | 78.0% |
| 2 | -2.56 | -0.34 | -6.27% | 5.18% | 41.1% |
| 5 | -1.76 | -0.29 | -4.37% | 3.39% | 26.9% |
| 10 | -1.30 | -0.22 | -3.22% | 2.43% | 19.3% |
| 20 | -0.90 | -0.08 | -2.17% | 1.73% | 13.7% |
| 40 | -0.57 | 0.08 | -1.31% | 1.23% | 9.8% |
| 60 | -0.35 | 0.22 | -0.78% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.08 | -0.12 | -0.05 | -0.16 | -0.09 | -0.00 | 0.05 | 0.11 | 0.13 | 0.09 | -0.00 | -0.00 | -0.10 | -0.11 | -0.12 | -0.13 | -0.34 | -0.20 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 1.90 | 1.10 | -0.79 | -6.96 | 1.90 | 1.10 |
| 2013 | -0.06 | -0.32 | -1.34 | 0.30 | -8.89 | -0.32 | -1.34 |
| 2014 | 0.24 | -0.19 | -0.71 | 0.62 | -5.09 | -0.19 | -0.71 |
| 2015 | 0.08 | 0.04 | -0.65 | 0.03 | -5.40 | 0.04 | -0.65 |
| 2016 | -0.29 | 0.53 | -0.21 | -1.10 | -6.06 | 0.53 | -0.21 |
| 2017 | -0.20 | 1.09 | 0.40 | -1.04 | -6.24 | 1.09 | 0.40 |
| 2018 | -0.16 | 0.05 | -0.54 | -0.67 | -5.93 | 0.05 | -0.54 |
| 2019 | 0.25 | 0.02 | -0.46 | 0.66 | -4.59 | 0.02 | -0.46 |
| 2020 | 0.09 | 0.22 | -0.07 | 0.04 | -2.12 | 0.22 | -0.07 |
| 2021 | 0.22 | -0.84 | -1.54 | 1.56 | -3.49 | -0.84 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -33% of the gross P&L (15% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.68% against 0.49%).
- Against the market: long side 0.63% a year (Sharpe 0.40), short side -0.15% (Sharpe -0.09; positive = its names lagged the market); long share 130%. Raw: long 8.50%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.47% | 0.36 | 0.41 |
| mid | -54% | -0.27% | -0.20 | 0.42 |
| high | 58% | 0.29% | 0.40 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.124% | -25.1% | 1714 |
| AAOI@2013-09-26 | AAOI | 0.076% | 15.4% | 1351 |
| EXEL@2004-01-02 | EXEL | 0.058% | 11.8% | 772 |
| WAL@2005-06-30 | WAL | -0.056% | -11.4% | 2155 |
| XON@2013-08-08 |  | -0.054% | -10.9% | 885 |
| SPWRA@2008-09-30 | SPWR | -0.052% | -10.5% | 1559 |
| FD@2004-01-02 | M | -0.050% | -10.0% | 1742 |
| ITMN@2004-01-02 | ITMN | 0.049% | 9.9% | 678 |
| RARX@2016-10-26 |  | -0.046% | -9.4% | 147 |
| EXAS@2004-01-02 | EXAS | 0.046% | 9.3% | 1324 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00531 | 295.4% | -1.5701% | -31.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00440 | 101.1% | -0.4446% | -9.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00200 | 170.8% | 0.3424% | 6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00173 | 193.5% | 0.3348% | 6.8% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00849 | 37.6% | -0.3195% | -6.5% |  |
| 2018-04-10 | SPPI@2004-01-02 | SPPI | -0.00758 | 41.9% | -0.3174% | -6.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00250 | 103.9% | -0.2599% | -5.3% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | -0.00792 | -31.9% | 0.2523% | 5.1% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | -0.01086 | -19.3% | 0.2098% | 4.3% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.00762 | -27.3% | 0.2076% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -50% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against -0.07%).
- Against the market: long side 0.59% a year (Sharpe 0.35), short side -0.66% (Sharpe -0.38; positive = its names lagged the market); long share -883%. Raw: long 8.47%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | 0.05% | 0.03 | 0.48 |
| mid | 442% | -0.30% | -0.24 | 0.43 |
| high | -271% | 0.18% | 0.36 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.079% | 117.2% | 1387 |
| RRGB@2004-01-02 | RRGB | 0.052% | -77.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.049% | -72.5% | 1347 |
| EBIX@2004-01-02 | EBIX | 0.046% | -68.2% | 2517 |
| MYGN@2004-01-02 | MYGN | -0.042% | 62.2% | 2469 |
| VECO@2004-01-02 | VECO | -0.040% | 58.9% | 2517 |
| NTGR@2004-01-02 | NTGR | 0.039% | -57.1% | 2517 |
| PETD@2004-01-02 | PDCE | 0.037% | -54.5% | 2517 |
| LOCK@2012-10-03 | LOCK | -0.036% | 53.1% | 678 |
| MGNX@2013-10-10 | MGNX | -0.036% | 52.4% | 1365 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00165 | 295.4% | -0.4867% | 71.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00149 | 193.5% | 0.2885% | -42.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00167 | 170.8% | 0.2852% | -42.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00158 | 168.1% | -0.2659% | 39.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00155 | 151.2% | -0.2337% | 34.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00136 | 130.0% | 0.1763% | -26.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00119 | 146.0% | 0.1743% | -25.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00135 | 119.6% | -0.1611% | 23.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00123 | 130.4% | -0.1607% | 23.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00166 | 96.0% | -0.1595% | 23.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.25 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **85,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
