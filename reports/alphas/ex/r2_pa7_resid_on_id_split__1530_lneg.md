# r2_pa7_resid_on_id_split__1530_lneg

__1530 with lambda -0.5: fade both legs, each ending at 15:30 of t.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.13 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.38 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / 1.51% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.12 |
| residual Sharpe after momentum and reversal | 1.08 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.17 |
| rank IC x 100 | 0.34 | 0.35 |
| IC t-stat | 2.50 | 2.44 |
| P&L t-stat, gross, unsmoothed | 3.13 | 2.87 |
| Sharpe, gross, best-net half-life | 1.15 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.32 |
| best-net half-life | 10 | 20 |
| style R² | 0.66 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.08** | 0.00 | 0.65 | 0.68 |
| unsmoothed (h0) | 1.26 | 1.08 | 0.00 | 0.65 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.37 | 0.00 | -0.10 | 0.09 | 0.28 | -0.25 | -0.69 | -0.02 | -0.28 | 0.13 | 0.26 | 0.15 | 0.19 | -0.00 | 0.66 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 1.26 | -4.09% | 7.56% | 60.0% |
| 2 | -0.27 | 1.21 | -0.80% | 4.18% | 33.2% |
| 5 | 0.15 | 1.21 | 0.44% | 2.99% | 23.7% |
| 10 | 0.34 | 1.15 | 1.05% | 2.24% | 17.8% |
| 20 | 0.32 | 0.93 | 1.01% | 1.67% | 13.2% |
| 40 | 0.18 | 0.63 | 0.61% | 1.25% | 9.9% |
| 60 | 0.09 | 0.48 | 0.31% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | -0.02 | -0.02 | 0.04 | 0.02 | -0.04 | -0.07 | 0.01 | 0.01 | 0.09 | 0.06 | 0.04 | -0.01 | -0.03 | -0.07 | -0.08 | -0.04 | -0.15 | -0.22 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.31 | -3.11 | 2.31 | -3.11 | 2.34 | 1.03 |
| 2013 | 0.30 | 1.58 | -4.75 | 1.58 | -4.75 | 0.97 | -0.58 |
| 2014 | 0.32 | 1.26 | -3.28 | 1.26 | -3.28 | 1.25 | -0.08 |
| 2015 | 0.40 | 1.59 | -2.97 | 1.59 | -2.97 | 0.09 | -1.05 |
| 2016 | 0.11 | 1.33 | -2.65 | 1.33 | -2.65 | 2.39 | 1.16 |
| 2017 | 0.79 | 2.03 | -4.16 | 2.03 | -4.16 | 0.95 | -0.61 |
| 2018 | 0.39 | 2.62 | -2.18 | 2.62 | -2.18 | 0.12 | -1.14 |
| 2019 | -0.07 | 0.16 | -4.54 | 0.16 | -4.54 | 1.29 | 0.04 |
| 2020 | 0.77 | 1.99 | 0.89 | 1.99 | 0.89 | 1.58 | 1.23 |
| 2021 | 0.04 | 0.77 | -1.39 | 0.77 | -1.39 | 1.78 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.70% against 3.72%).
- Against the market: long side 1.96% a year (Sharpe 1.23), short side 1.76% (Sharpe 1.20; positive = its names lagged the market); long share 53%. Raw: long 9.84%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.47% | 1.29 | 0.32 |
| mid | 36% | 1.33% | 1.03 | 0.34 |
| high | 25% | 0.92% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.037% | 1.0% | 2501 |
| GCO@2004-01-02 | GCO | 0.036% | 1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.032% | -0.8% | 1336 |
| SGMS@2004-01-02 | SGMS | -0.029% | -0.8% | 2517 |
| BTE@2006-03-27 | BTE | -0.026% | -0.7% | 943 |
| AUPH@2014-09-02 | AUPH | 0.024% | 0.6% | 608 |
| GES@2004-01-02 | GES | 0.023% | 0.6% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.023% | -0.6% | 1781 |
| SUPN@2012-05-01 | SUPN | 0.023% | 0.6% | 1595 |
| HOLI@2008-08-01 | HOLI | 0.022% | 0.6% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1723% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00075 | 193.5% | 0.1457% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1405% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1335% | 0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1261% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1222% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1196% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00103 | 109.7% | 0.1125% | 0.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00112 | 99.8% | 0.1120% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00117 | 89.7% | -0.1052% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.24 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **20,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
