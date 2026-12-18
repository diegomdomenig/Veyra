# r2_ps14_liq_matched_horizon_rev__flip

PS14 with the matching reversed: -[slow * Z_2 + (1 - slow) * Z_10] (short lookback for quiet, low-turnover names), to t-1.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.33 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 15.9% |
| cost-model cost a year | 4.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 1.39% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.54 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.52 |
| residual Sharpe after momentum and reversal | 0.33 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.58 |
| rank IC x 100 | 0.04 | 0.09 |
| IC t-stat | 0.26 | 0.48 |
| P&L t-stat, gross, unsmoothed | 1.94 | 1.48 |
| Sharpe, gross, best-net half-life | 0.69 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.79 | **0.33** | -0.09 | 0.86 | 0.71 |
| unsmoothed (h0) | 0.76 | 0.19 | -0.05 | 0.86 | 0.80 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.03 | -0.12 | 0.07 | 0.26 | -0.31 | -0.53 | -0.07 | -0.32 | 0.18 | 0.29 | 0.19 | 0.20 | -0.04 | 0.54 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.76 | -6.04% | 8.52% | 67.6% |
| 2 | -0.34 | 0.79 | -1.31% | 4.11% | 32.6% |
| 5 | 0.00 | 0.76 | 0.02% | 2.72% | 21.6% |
| 10 | 0.13 | 0.69 | 0.54% | 2.00% | 15.9% |
| 20 | 0.06 | 0.47 | 0.27% | 1.49% | 11.8% |
| 40 | -0.10 | 0.20 | -0.46% | 1.13% | 8.9% |
| 60 | -0.20 | 0.05 | -0.99% | 0.98% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.12 | 0.04 | -0.08 | -0.04 | -0.01 | -0.02 | -0.09 | -0.11 | 0.06 | 0.15 | 0.08 | -0.02 | -0.14 | -0.05 | 0.02 | -0.00 | -0.06 | -0.07 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 2.12 | -0.23 | 2.61 | -2.99 | 2.22 | 1.30 |
| 2013 | -0.08 | 0.09 | -2.57 | 0.49 | -5.84 | -0.59 | -1.67 |
| 2014 | -0.14 | -0.39 | -1.98 | -0.77 | -4.50 | -0.83 | -1.50 |
| 2015 | -0.24 | -0.25 | -1.70 | -0.19 | -3.69 | -0.61 | -1.22 |
| 2016 | -0.13 | 1.22 | -0.43 | 0.48 | -3.27 | 1.87 | 1.11 |
| 2017 | 0.29 | 1.14 | -0.87 | 1.12 | -3.57 | 0.86 | -0.05 |
| 2018 | 0.15 | 1.04 | -1.07 | 1.69 | -2.87 | 0.04 | -0.82 |
| 2019 | -0.38 | 0.36 | -1.43 | -0.62 | -4.61 | 1.72 | 0.95 |
| 2020 | 0.87 | 1.71 | 1.20 | 2.14 | 1.09 | 1.20 | 0.93 |
| 2021 | -0.26 | 0.86 | -0.06 | 0.27 | -1.77 | 1.12 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.79

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.19% against 3.04%).
- Against the market: long side 1.48% a year (Sharpe 0.67), short side 1.56% (Sharpe 0.85; positive = its names lagged the market); long share 49%. Raw: long 9.36%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.58% | 0.44 | 0.32 |
| mid | 46% | 1.40% | 0.92 | 0.35 |
| high | 35% | 1.06% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.036% | 1.2% | 2055 |
| PCR@2004-01-02 | TPC | 0.033% | 1.1% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.030% | -1.0% | 1595 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.0% | 2014 |
| SDRL@2010-04-15 | SDRL | -0.029% | -1.0% | 1151 |
| AMC@2013-12-18 | AMC | -0.029% | -0.9% | 1491 |
| VECO@2004-01-02 | VECO | 0.027% | 0.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.8% | 1471 |
| CRBP@2015-04-16 | CRBP | 0.025% | 0.8% | 859 |
| ITG@2004-01-02 |  | -0.025% | -0.8% | 1807 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00122 | 281.1% | -0.3441% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2860% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00116 | 172.2% | 0.1996% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00116 | 171.6% | 0.1988% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1921% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00129 | 130.4% | 0.1678% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1637% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00171 | 95.2% | -0.1631% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1571% | -0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00158 | 87.0% | 0.1371% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.81% against 2.73%).
- Against the market: long side 1.32% a year (Sharpe 0.70), short side 1.42% (Sharpe 0.79; positive = its names lagged the market); long share 48%. Raw: long 9.20%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.87% | 0.68 | 0.33 |
| mid | 39% | 1.07% | 0.73 | 0.34 |
| high | 29% | 0.79% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -1.4% | 2285 |
| INSM@2004-01-02 | INSM | 0.033% | 1.2% | 2054 |
| ITCI@2014-01-31 | ITCI | -0.031% | -1.1% | 1595 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.0% | 1702 |
| PCR@2004-01-02 | TPC | 0.026% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.025% | -0.9% | 901 |
| GCO@2004-01-02 | GCO | 0.024% | 0.9% | 2517 |
| EROS@2013-11-13 | EROS | -0.024% | -0.9% | 963 |
| COKE@2004-01-02 | COKE | -0.023% | -0.9% | 2517 |
| DSW@2005-06-29 | DBI | 0.023% | 0.8% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2307% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1986% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00106 | 172.2% | 0.1823% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1655% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1481% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1480% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1372% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 130.4% | 0.1126% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00114 | 95.2% | -0.1085% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1081% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.02 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **10,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
