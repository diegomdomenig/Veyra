# r2_ps14_liq_matched_horizon_rev__1530_z10

Control: fixed -Z_10 ending at 15:30 of t.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 12.2% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 1.20% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.47 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.47 |
| residual Sharpe after momentum and reversal | 0.40 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.50 |
| rank IC x 100 | 0.20 | 0.23 |
| IC t-stat | 1.19 | 1.13 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.32 |
| Sharpe, gross, best-net half-life | 0.71 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.75 | **0.40** | -0.17 | 0.70 | 0.55 |
| unsmoothed (h0) | 0.70 | 0.08 | -0.04 | 0.91 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.03 | -0.12 | 0.07 | 0.26 | -0.30 | -0.55 | -0.06 | -0.31 | 0.18 | 0.28 | 0.19 | 0.20 | -0.04 | 0.55 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.70 | -2.68% | 5.17% | 41.1% |
| 2 | -0.09 | 0.70 | -0.32% | 2.67% | 21.2% |
| 5 | 0.13 | 0.75 | 0.49% | 1.98% | 15.7% |
| 10 | 0.23 | 0.71 | 0.86% | 1.54% | 12.2% |
| 20 | 0.14 | 0.51 | 0.56% | 1.18% | 9.3% |
| 40 | -0.04 | 0.23 | -0.16% | 0.91% | 7.2% |
| 60 | -0.14 | 0.09 | -0.63% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.02 | 0.02 | 0.01 | 0.01 | -0.01 | -0.02 | 0.02 | 0.02 | 0.07 | 0.11 | 0.10 | -0.02 | -0.08 | -0.10 | -0.05 | -0.01 | -0.07 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 1.68 | 0.53 | 0.78 | -2.37 | 2.09 | 1.29 |
| 2013 | 0.17 | -0.20 | -1.51 | 0.79 | -2.95 | -0.40 | -1.33 |
| 2014 | -0.07 | -0.53 | -1.35 | -0.75 | -2.90 | -0.77 | -1.36 |
| 2015 | -0.20 | -0.72 | -1.47 | -0.34 | -2.36 | -0.89 | -1.43 |
| 2016 | 0.22 | 1.69 | 0.83 | 0.30 | -1.82 | 1.86 | 1.20 |
| 2017 | 0.77 | 1.14 | 0.05 | 1.28 | -1.63 | 0.95 | 0.16 |
| 2018 | 0.39 | 0.50 | -0.55 | 2.11 | -0.67 | 0.10 | -0.63 |
| 2019 | 0.00 | 1.55 | 0.65 | -0.11 | -2.30 | 1.92 | 1.24 |
| 2020 | 0.84 | 1.34 | 1.07 | 1.91 | 1.31 | 1.21 | 0.98 |
| 2021 | 0.08 | 1.14 | 0.61 | 0.47 | -0.68 | 1.24 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.75

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.88% against 2.72%).
- Against the market: long side 1.40% a year (Sharpe 0.72), short side 1.31% (Sharpe 0.73; positive = its names lagged the market); long share 52%. Raw: long 9.28%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.62% | 0.50 | 0.33 |
| mid | 41% | 1.11% | 0.79 | 0.34 |
| high | 36% | 0.99% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.041% | -1.5% | 2014 |
| INSM@2004-01-02 | INSM | 0.031% | 1.2% | 2055 |
| SDRL@2010-04-15 | SDRL | -0.030% | -1.1% | 1151 |
| OSTK@2004-01-02 | OSTK | -0.030% | -1.1% | 2181 |
| AMC@2013-12-18 | AMC | -0.030% | -1.1% | 1491 |
| BOOT@2014-10-30 | BOOT | -0.029% | -1.1% | 1471 |
| VECO@2004-01-02 | VECO | 0.026% | 1.0% | 2517 |
| INGN@2014-02-14 | INGN | -0.026% | -1.0% | 1616 |
| PCR@2004-01-02 | TPC | 0.026% | 0.9% | 2517 |
| TGI@2004-01-02 | TGI | 0.026% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00142 | 281.1% | -0.3980% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00149 | 193.5% | -0.2877% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1763% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1631% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1631% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00171 | 95.2% | -0.1624% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00210 | 74.6% | 0.1565% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1557% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00128 | 112.4% | -0.1438% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00087 | 140.1% | 0.1213% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.84% against 2.74%).
- Against the market: long side 1.27% a year (Sharpe 0.61), short side 1.48% (Sharpe 0.76; positive = its names lagged the market); long share 46%. Raw: long 9.15%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.85% | 0.63 | 0.33 |
| mid | 42% | 1.16% | 0.74 | 0.34 |
| high | 27% | 0.73% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.039% | -1.4% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.033% | -1.2% | 1595 |
| IPOA@2017-09-29 | SPCE | -0.030% | -1.1% | 545 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.0% | 2013 |
| CWEI@2004-01-02 |  | -0.028% | -1.0% | 1336 |
| GCO@2004-01-02 | GCO | 0.028% | 1.0% | 2517 |
| TDSC@2004-01-02 | DDD | -0.026% | -1.0% | 2434 |
| GES@2004-01-02 | GES | 0.025% | 0.9% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.025% | -0.9% | 2180 |
| PCR@2004-01-02 | TPC | 0.025% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2619% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2202% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1532% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00112 | 134.8% | -0.1514% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1437% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1267% | 0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00132 | 87.0% | 0.1152% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00120 | 95.2% | -0.1143% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1094% | 0.4% |  |
| 2021-03-08 | GME@2004-01-02 | GME | -0.00261 | 41.2% | -0.1077% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **5,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
