# r2_ps14_liq_matched_horizon_rev__z10

Control: fixed -Z_10 to t-1 for every name.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.41 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / -3% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / 1.13% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.42 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.61 | 0.40 |
| residual Sharpe after momentum and reversal | 0.41 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.45 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.10 | -0.09 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.17 |
| Sharpe, gross, best-net half-life | 0.67 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.50 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.71 | **0.41** | -0.18 | 0.59 | 0.47 |
| unsmoothed (h0) | 0.61 | -0.09 | -0.06 | 0.85 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.01 | -0.12 | 0.06 | 0.25 | -0.34 | -0.47 | -0.08 | -0.31 | 0.19 | 0.29 | 0.21 | 0.22 | -0.06 | 0.50 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.61 | -3.17% | 5.14% | 40.8% |
| 2 | -0.19 | 0.66 | -0.64% | 2.66% | 21.1% |
| 5 | 0.06 | 0.71 | 0.22% | 1.98% | 15.7% |
| 10 | 0.17 | 0.67 | 0.61% | 1.54% | 12.2% |
| 20 | 0.09 | 0.46 | 0.36% | 1.18% | 9.4% |
| 40 | -0.07 | 0.20 | -0.30% | 0.91% | 7.2% |
| 60 | -0.17 | 0.06 | -0.79% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.03 | 0.03 | 0.01 | -0.01 | -0.01 | 0.01 | 0.03 | 0.05 | 0.10 | 0.11 | -0.03 | -0.08 | -0.10 | -0.04 | -0.01 | -0.06 | -0.07 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 1.63 | 0.49 | 1.16 | -2.13 | 2.00 | 1.20 |
| 2013 | -0.13 | -0.54 | -1.84 | 0.12 | -3.59 | -0.60 | -1.53 |
| 2014 | -0.26 | -0.41 | -1.26 | -0.83 | -3.08 | -0.68 | -1.30 |
| 2015 | -0.50 | -0.70 | -1.46 | -0.70 | -2.74 | -0.88 | -1.42 |
| 2016 | 0.09 | 1.83 | 0.96 | 0.34 | -1.93 | 1.93 | 1.27 |
| 2017 | 0.47 | 1.02 | -0.07 | 1.16 | -1.60 | 0.83 | 0.04 |
| 2018 | 0.15 | 0.19 | -0.83 | 1.68 | -1.15 | -0.05 | -0.78 |
| 2019 | -0.18 | 1.76 | 0.86 | -0.08 | -2.46 | 1.99 | 1.32 |
| 2020 | 0.34 | 1.10 | 0.80 | 1.70 | 1.05 | 0.98 | 0.74 |
| 2021 | -0.01 | 1.31 | 0.75 | 0.64 | -0.61 | 1.38 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.71

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.62% against 2.45%).
- Against the market: long side 1.22% a year (Sharpe 0.66), short side 1.23% (Sharpe 0.73; positive = its names lagged the market); long share 50%. Raw: long 9.09%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.46% | 0.39 | 0.33 |
| mid | 42% | 1.02% | 0.77 | 0.34 |
| high | 39% | 0.97% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.038% | -1.6% | 2014 |
| INSM@2004-01-02 | INSM | 0.031% | 1.3% | 2055 |
| SDRL@2010-04-15 | SDRL | -0.029% | -1.2% | 1151 |
| BOOT@2014-10-30 | BOOT | -0.029% | -1.2% | 1471 |
| OSTK@2004-01-02 | OSTK | -0.027% | -1.1% | 2181 |
| INGN@2014-02-14 | INGN | -0.027% | -1.1% | 1616 |
| AMC@2013-12-18 | AMC | -0.027% | -1.1% | 1491 |
| TGI@2004-01-02 | TGI | 0.026% | 1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.024% | 1.0% | 2517 |
| PCR@2004-01-02 | TPC | 0.023% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00133 | 281.1% | -0.3743% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00143 | 193.5% | -0.2762% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1761% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1642% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00165 | 95.2% | -0.1569% | -0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1568% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00208 | 74.6% | 0.1555% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1470% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1458% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00121 | 112.4% | -0.1365% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.32% against 2.22%).
- Against the market: long side 1.06% a year (Sharpe 0.55), short side 1.16% (Sharpe 0.64; positive = its names lagged the market); long share 48%. Raw: long 8.94%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.38% | 0.30 | 0.34 |
| mid | 47% | 1.04% | 0.72 | 0.34 |
| high | 36% | 0.79% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.033% | -1.5% | 1595 |
| GME@2004-01-02 | GME | -0.033% | -1.5% | 2285 |
| INSM@2004-01-02 | INSM | 0.031% | 1.4% | 2054 |
| EROS@2013-11-13 | EROS | -0.026% | -1.2% | 963 |
| PCR@2004-01-02 | TPC | 0.024% | 1.1% | 2517 |
| VECO@2004-01-02 | VECO | 0.024% | 1.1% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.023% | -1.0% | 901 |
| ITG@2004-01-02 |  | -0.023% | -1.0% | 1803 |
| ICPT@2012-10-11 | ICPT | -0.023% | -1.0% | 2013 |
| ARNA@2004-01-02 | ARNA | 0.023% | 1.0% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2399% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2247% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1614% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1533% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1471% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00105 | 134.8% | -0.1417% | -0.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00146 | 87.0% | 0.1268% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00103 | 108.0% | -0.1114% | -0.5% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00247 | 41.2% | -0.1019% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1017% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.01 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **4,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
