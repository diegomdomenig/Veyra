# r2_ps3_rev_open_to_open__quiet

Catalogue main only where today's 09:30-15:30 dollar volume is below the cross-sectional median of its own norm: a gap without volume is pressure, not news.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.28 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 14% / 4% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.99 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 16.7% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.17% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.35 | 0.00 |
| residual Sharpe after momentum and reversal | 0.28 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.56 |
| rank IC x 100 | -0.00 | -0.02 |
| IC t-stat | -0.06 | -0.14 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.01 |
| Sharpe, gross, best-net half-life | 0.18 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.29 |
| best-net half-life | 40 | 60 |
| style R² | 0.64 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.77 | **0.28** | -0.00 | 0.58 | 0.67 |
| unsmoothed (h0) | 0.35 | -0.06 | 0.04 | 0.36 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.35 | 0.11 | -0.11 | 0.04 | 0.22 | -0.53 | -0.50 | -0.26 | -0.23 | 0.20 | 0.33 | 0.20 | 0.10 | -0.13 | 0.64 | -1.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.32 | 0.35 | -19.87% | 20.56% | 163.2% |
| 2 | -2.99 | 0.77 | -8.01% | 9.83% | 78.0% |
| 5 | -1.70 | 0.76 | -4.47% | 6.21% | 49.3% |
| 10 | -1.11 | 0.68 | -2.85% | 4.33% | 34.4% |
| 20 | -0.81 | 0.47 | -2.06% | 3.00% | 23.8% |
| 40 | -0.74 | 0.18 | -1.89% | 2.11% | 16.7% |
| 60 | -0.75 | 0.02 | -1.93% | 1.73% | 13.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.01 | 0.05 | -0.16 | -0.10 | -0.03 | -0.06 | -0.02 | -0.19 | -0.01 | -0.05 | -0.04 | 0.07 | -0.00 | -0.13 | 0.00 | -0.08 | 0.04 | -0.06 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.68 | -6.61 | -0.12 | -12.56 | 0.62 | -0.73 |
| 2013 | -0.38 | 1.70 | -7.11 | -0.41 | -16.01 | 1.04 | -0.54 |
| 2014 | -0.40 | -1.42 | -7.51 | -1.65 | -13.51 | -0.82 | -2.02 |
| 2015 | 0.18 | 0.86 | -4.23 | 0.44 | -9.27 | -1.15 | -1.96 |
| 2016 | -0.24 | -0.69 | -5.79 | -0.04 | -8.72 | 0.90 | -0.27 |
| 2017 | 0.29 | 2.01 | -4.54 | 1.09 | -11.57 | 0.49 | -1.03 |
| 2018 | 0.35 | 1.17 | -4.66 | 2.08 | -9.01 | -0.86 | -2.03 |
| 2019 | -0.08 | -0.98 | -6.24 | -1.49 | -12.16 | 0.70 | -0.52 |
| 2020 | 0.34 | 2.19 | 0.59 | 1.07 | -2.44 | 0.87 | 0.39 |
| 2021 | -0.09 | 0.92 | -2.61 | 0.96 | -5.46 | 0.09 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.77

- Top 1% of name-days: 85% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.08% against 2.07%).
- Against the market: long side 1.11% a year (Sharpe 0.57), short side 0.96% (Sharpe 0.83; positive = its names lagged the market); long share 54%. Raw: long 8.96%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.44% | 0.36 | 0.34 |
| mid | 45% | 0.94% | 0.77 | 0.33 |
| high | 33% | 0.69% | 0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | 0.042% | 2.0% | 1348 |
| LRN@2007-12-13 | LRN | -0.032% | -1.6% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.031% | 1.5% | 1808 |
| PVAC@2016-12-28 | PVAC | 0.031% | 1.5% | 405 |
| GLNG@2004-01-02 | GLNG | 0.030% | 1.5% | 2517 |
| MHO@2004-01-02 | MHO | -0.030% | -1.4% | 2517 |
| GBT@2015-08-12 | GBT | 0.029% | 1.4% | 1265 |
| KNDI@2008-03-18 | KNDI | 0.028% | 1.4% | 890 |
| GMS@2016-05-26 | GMS | -0.028% | -1.3% | 1074 |
| NBIX@2004-01-02 | NBIX | -0.027% | -1.3% | 2419 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00198 | 124.5% | 0.2460% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00155 | 146.0% | 0.2268% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00136 | 145.0% | 0.1971% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00160 | 109.7% | 0.1753% | 0.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00187 | 87.0% | -0.1628% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1546% | -0.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00178 | 85.2% | 0.1515% | 0.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00203 | 72.9% | -0.1480% | -0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1461% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00148 | 98.0% | -0.1446% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.96% against 0.94%).
- Against the market: long side 0.42% a year (Sharpe 0.20), short side 0.52% (Sharpe 0.34; positive = its names lagged the market); long share 45%. Raw: long 8.28%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.24% | -0.18 | 0.34 |
| mid | 71% | 0.67% | 0.48 | 0.33 |
| high | 55% | 0.51% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RGEN@2004-01-02 | RGEN | 0.040% | 4.2% | 897 |
| ZAGG@2009-11-10 | ZAGG | 0.039% | 4.2% | 602 |
| GMS@2016-05-26 | GMS | -0.036% | -3.9% | 558 |
| CLVS@2011-11-16 | CLVS | 0.036% | 3.9% | 1000 |
| CENX@2004-01-02 | CENX | 0.036% | 3.8% | 1073 |
| BOLD@2016-07-20 | BOLD | -0.036% | -3.8% | 210 |
| GBX@2004-01-02 | GBX | 0.034% | 3.6% | 1337 |
| NBIX@2004-01-02 | NBIX | -0.033% | -3.6% | 1149 |
| SNTA@2007-02-06 | MDGL | 0.033% | 3.5% | 639 |
| PVAC@2016-12-28 | PVAC | 0.033% | 3.5% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00166 | 230.9% | -0.3838% | -4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00254 | 130.0% | -0.3299% | -3.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00166 | 188.8% | 0.3140% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00202 | 145.0% | 0.2934% | 3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00233 | 124.5% | 0.2905% | 3.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00266 | 106.0% | -0.2822% | -3.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00285 | 87.0% | -0.2475% | -2.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00313 | 74.6% | -0.2332% | -2.5% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | -0.00508 | 44.4% | -0.2252% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00199 | 103.9% | -0.2067% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.03 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
