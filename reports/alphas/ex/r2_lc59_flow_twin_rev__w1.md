# r2_lc59_flow_twin_rev__w1

Minus own 1-session residual move vs its non-SIC2 correlation twins, bars to t-1.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.06 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 13% / -0% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.50 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.32 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -2.22 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 21.8% |
| cost-model cost a year | 8.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.82% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.86 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.63 | 0.43 |
| residual Sharpe after momentum and reversal | 0.71 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.91 |
| rank IC x 100 | -0.05 | -0.06 |
| IC t-stat | -0.50 | -0.64 |
| P&L t-stat, gross, unsmoothed | 1.70 | 1.35 |
| Sharpe, gross, best-net half-life | 0.61 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.62 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.01 | **0.71** | -0.06 | 0.67 | 0.66 |
| unsmoothed (h0) | 0.63 | 0.14 | 0.01 | 0.38 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.32 | -0.02 | -0.08 | 0.07 | 0.23 | -0.53 | -0.45 | -0.10 | -0.35 | 0.21 | 0.28 | 0.17 | 0.20 | -0.07 | 0.62 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.36 | 0.63 | -15.83% | 16.94% | 134.4% |
| 2 | -2.63 | 0.94 | -7.66% | 10.15% | 80.5% |
| 5 | -1.32 | 1.01 | -4.07% | 6.95% | 55.1% |
| 10 | -0.76 | 1.00 | -2.31% | 5.09% | 40.4% |
| 20 | -0.44 | 0.89 | -1.32% | 3.71% | 29.5% |
| 40 | -0.38 | 0.61 | -1.15% | 2.75% | 21.8% |
| 60 | -0.39 | 0.44 | -1.21% | 2.34% | 18.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | 0.01 | -0.14 | -0.13 | 0.08 | 0.05 | 0.01 | -0.01 | -0.16 | 0.12 | 0.09 | 0.05 | -0.06 | 0.00 | 0.05 | 0.07 | -0.10 | -0.11 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 2.73 | -1.85 | 3.55 | -9.68 | 2.55 | 1.20 |
| 2013 | -0.06 | 1.35 | -4.10 | 0.62 | -15.96 | 1.06 | -0.62 |
| 2014 | -0.34 | 0.69 | -3.29 | -0.23 | -14.13 | 0.26 | -1.32 |
| 2015 | 0.06 | 0.60 | -3.70 | 0.39 | -12.38 | -0.94 | -2.21 |
| 2016 | -0.37 | 0.42 | -3.60 | -0.09 | -11.75 | 0.94 | -0.43 |
| 2017 | 0.37 | 0.69 | -4.08 | 1.20 | -12.56 | 0.23 | -1.15 |
| 2018 | 0.44 | 1.97 | -2.27 | 2.91 | -10.17 | -0.21 | -1.34 |
| 2019 | -0.61 | -0.60 | -4.58 | -1.34 | -13.41 | 0.78 | -0.40 |
| 2020 | -0.13 | 1.65 | 0.72 | 0.90 | -2.45 | 0.96 | 0.49 |
| 2021 | -0.41 | 1.76 | -0.40 | 0.06 | -7.09 | 0.65 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.01

- Top 1% of name-days: 80% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.15% against 3.12%).
- Against the market: long side 1.66% a year (Sharpe 0.93), short side 1.47% (Sharpe 0.94; positive = its names lagged the market); long share 53%. Raw: long 9.52%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.41% | 0.34 | 0.34 |
| mid | 48% | 1.49% | 1.20 | 0.34 |
| high | 39% | 1.23% | 0.94 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRA@2009-12-17 | KRA | -0.031% | -1.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.0% | 2517 |
| BZH@2004-01-02 | BZH | 0.030% | 1.0% | 2292 |
| WVE@2015-11-11 | WVE | 0.030% | 1.0% | 580 |
| MXWL@2004-01-02 | MXWL | -0.030% | -1.0% | 901 |
| ASF@2004-01-02 | NSP | -0.030% | -0.9% | 2506 |
| OSG@2004-01-02 | OSG | -0.029% | -0.9% | 210 |
| TGI@2004-01-02 | TGI | 0.029% | 0.9% | 2517 |
| SIG@2004-11-16 | SIG | 0.028% | 0.9% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.028% | 0.9% | 915 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.00578 | -46.8% | -0.2707% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00169 | 130.4% | 0.2204% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00186 | 112.4% | -0.2085% | -0.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00323 | 61.9% | -0.2000% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00122 | 145.0% | 0.1773% | 0.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00231 | 76.3% | 0.1763% | 0.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00198 | 84.4% | 0.1674% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00170 | 95.1% | -0.1617% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1604% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1595% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.35% against 1.35%).
- Against the market: long side 0.72% a year (Sharpe 0.55), short side 0.64% (Sharpe 0.55; positive = its names lagged the market); long share 53%. Raw: long 8.60%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.32% | 0.33 | 0.34 |
| mid | 41% | 0.55% | 0.52 | 0.33 |
| high | 36% | 0.48% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -3.8% | 2249 |
| LCI@2004-01-02 | LCI | 0.040% | 3.0% | 1496 |
| ALNY@2004-05-28 | ALNY | -0.034% | -2.5% | 1992 |
| CSTM@2013-05-23 | CSTM | 0.031% | 2.3% | 1587 |
| AXK@2004-01-02 | AXDX | -0.030% | -2.2% | 1283 |
| CODX@2017-07-12 | CODX | 0.029% | 2.2% | 423 |
| SAH@2004-01-02 | SAH | 0.028% | 2.1% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.028% | 2.1% | 843 |
| CENX@2004-01-02 | CENX | 0.028% | 2.1% | 1953 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 2.0% | 2295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2047% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00117 | 172.2% | -0.2012% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1768% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00096 | 168.1% | 0.1620% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1394% | 1.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00131 | 103.9% | -0.1363% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1266% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00077 | 134.8% | -0.1042% | -0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00118 | -87.3% | -0.1028% | -0.8% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00111 | 91.1% | -0.1012% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **8,668**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
