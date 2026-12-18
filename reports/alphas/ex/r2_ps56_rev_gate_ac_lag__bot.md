# r2_ps56_rev_gate_ac_lag__bot

PS56 main within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.33 |
| Sharpe, net, traded one session later | -1.91 |
| Sharpe, net of the cost model ($100M) | -6.08 |
| annual return, net of 5 bps | -3.14% |
| daily turnover | 18.3% |
| cost-model cost a year | 10.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.17 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.17 |
| residual Sharpe after momentum and reversal | 0.39 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.24 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.66 | 1.58 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.57 |
| Sharpe, gross, best-net half-life | -0.33 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.78 | -1.78 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.29 | **0.39** | -0.03 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.38 | -0.01 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | -0.04 | 0.01 | 0.03 | 0.02 | -0.24 | -0.03 | -0.03 | -0.09 | 0.08 | 0.05 | 0.02 | 0.04 | -0.07 | 0.08 | -1.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.54 | 0.26 | -15.79% | 15.98% | 126.8% |
| 2 | -5.33 | 0.29 | -10.01% | 10.32% | 81.9% |
| 5 | -3.82 | 0.19 | -6.99% | 7.08% | 56.2% |
| 10 | -2.98 | 0.11 | -5.20% | 5.14% | 40.8% |
| 20 | -2.40 | -0.07 | -4.06% | 3.70% | 29.3% |
| 40 | -1.99 | -0.26 | -3.40% | 2.71% | 21.5% |
| 60 | -1.78 | -0.33 | -3.14% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.11 | -0.10 | -0.06 | -0.00 | 0.01 | 0.01 | 0.04 | -0.08 | 0.02 | 0.04 | 0.07 | 0.02 | -0.02 | -0.02 | -0.06 | 0.01 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 2.44 | -5.55 | 1.32 | -12.73 | 1.21 | -0.42 |
| 2013 | 0.17 | 1.20 | -7.62 | 1.73 | -13.25 | 0.16 | -1.62 |
| 2014 | 0.03 | 0.47 | -7.43 | 0.72 | -12.55 | 0.42 | -1.22 |
| 2015 | 0.02 | 2.07 | -4.83 | 1.27 | -10.49 | 1.26 | -0.24 |
| 2016 | 0.03 | -1.19 | -8.37 | -0.35 | -13.06 | -1.50 | -3.28 |
| 2017 | 0.08 | -1.01 | -8.37 | 0.23 | -10.93 | -2.07 | -3.67 |
| 2018 | 0.07 | 0.35 | -6.22 | 0.94 | -10.99 | -1.19 | -2.73 |
| 2019 | -0.04 | -0.58 | -6.74 | -0.55 | -11.80 | -1.36 | -2.70 |
| 2020 | 0.27 | 0.25 | -2.60 | -0.32 | -5.23 | -0.83 | -1.91 |
| 2021 | 0.03 | -0.08 | -5.25 | -0.54 | -10.31 | 0.66 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.29

- Top 1% of name-days: -25% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.74% against 0.55%).
- Against the market: long side 0.54% a year (Sharpe 0.28), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 95%. Raw: long 8.41%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 128% | 0.71% | 0.46 | 0.66 |
| mid | -28% | -0.15% | -0.14 | 0.34 |
| high | -1% | -0.00% | -0.24 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSTO@2015-02-10 | VSTO | 0.064% | 11.6% | 1490 |
| CWEI@2004-01-02 |  | 0.061% | 11.0% | 1340 |
| NLNK@2011-11-11 | NLNK | 0.053% | 9.6% | 1048 |
| CTRN@2005-05-18 | CTRN | -0.047% | -8.5% | 2517 |
| AIMT@2015-08-06 |  | -0.046% | -8.4% | 944 |
| GTLS@2006-07-26 | GTLS | -0.046% | -8.4% | 1896 |
| CMTL@2004-01-02 | CMTL | 0.046% | 8.2% | 2517 |
| DWRE@2012-03-15 |  | 0.045% | 8.2% | 860 |
| PVAC@2016-12-28 | PVAC | -0.044% | -8.0% | 439 |
| GEB@2004-01-02 | INO | -0.043% | -7.8% | 972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00283 | 171.6% | -0.4864% | -8.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00294 | 146.0% | -0.4295% | -7.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00367 | 84.4% | -0.3093% | -5.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00202 | 145.0% | 0.2922% | 5.3% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00503 | -55.6% | 0.2794% | 5.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00418 | -54.0% | 0.2256% | 4.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00231 | -91.8% | -0.2123% | -3.8% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00222 | 95.1% | 0.2113% | 3.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | -0.00358 | -58.4% | 0.2089% | 3.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00275 | 72.0% | -0.1982% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -67% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.51% against 0.44%).
- Against the market: long side 0.16% a year (Sharpe 0.09), short side 0.28% (Sharpe 0.14; positive = its names lagged the market); long share 36%. Raw: long 8.04%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 151% | 0.66% | 0.49 | 0.67 |
| mid | -51% | -0.22% | -0.23 | 0.33 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.056% | -12.8% | 1648 |
| CWEI@2004-01-02 | CWEI | 0.051% | 11.5% | 1187 |
| PRTA@2012-12-21 | PRTA | 0.049% | 11.1% | 1900 |
| HTI@2004-11-01 | HALO | -0.049% | -11.1% | 2231 |
| HOLI@2008-08-01 | HOLI | 0.046% | 10.6% | 2390 |
| DCPH@2017-09-28 | DCPH | -0.045% | -10.2% | 695 |
| DERM@2014-10-03 | DERM | -0.044% | -10.2% | 725 |
| ATRA@2014-10-16 | ATRA | -0.043% | -9.9% | 1547 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 9.7% | 794 |
| NLNK@2011-11-11 | NLNK | 0.041% | 9.3% | 896 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00178 | 193.5% | -0.3440% | -7.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00214 | 146.0% | -0.3125% | -7.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00181 | 171.6% | -0.3114% | -7.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 230.9% | -0.2938% | -6.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00098 | 281.1% | 0.2743% | 6.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00167 | 145.0% | 0.2423% | 5.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00163 | 130.0% | -0.2122% | -4.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00120 | 172.2% | 0.2068% | 4.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00147 | 121.7% | 0.1787% | 4.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00210 | 84.4% | -0.1773% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.02 | 3.85 |

## Trials

Trials in this window, every evaluation counted: **66,383**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
