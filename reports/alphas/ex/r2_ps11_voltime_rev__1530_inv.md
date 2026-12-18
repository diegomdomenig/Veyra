# r2_ps11_voltime_rev__1530_inv

__1530 on the inverse clock 1/q.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 1.39% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.61 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.58 |
| residual Sharpe after momentum and reversal | 0.40 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.65 |
| rank IC x 100 | 0.42 | 0.51 |
| IC t-stat | 2.54 | 2.55 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.68 |
| Sharpe, gross, best-net half-life | 0.77 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.62 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.40** | 0.00 | 0.87 | 0.75 |
| unsmoothed (h0) | 0.88 | 0.40 | 0.00 | 0.87 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.39 | 0.02 | -0.09 | 0.06 | 0.24 | -0.26 | -0.65 | -0.03 | -0.31 | 0.14 | 0.27 | 0.18 | 0.19 | -0.03 | 0.62 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.88 | -4.32% | 7.37% | 58.5% |
| 2 | -0.29 | 0.86 | -1.13% | 4.18% | 33.2% |
| 5 | 0.00 | 0.83 | 0.01% | 2.94% | 23.3% |
| 10 | 0.15 | 0.77 | 0.57% | 2.18% | 17.3% |
| 20 | 0.09 | 0.55 | 0.39% | 1.60% | 12.7% |
| 40 | -0.07 | 0.26 | -0.32% | 1.19% | 9.5% |
| 60 | -0.17 | 0.10 | -0.81% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.09 | 0.07 | 0.00 | -0.09 | -0.07 | -0.05 | -0.02 | -0.03 | -0.01 | 0.06 | 0.09 | 0.05 | 0.02 | -0.04 | -0.01 | -0.02 | -0.06 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.50 | -2.33 | 2.50 | -2.33 | 2.38 | 1.35 |
| 2013 | 0.37 | 1.32 | -4.00 | 1.32 | -4.00 | 0.14 | -1.12 |
| 2014 | 0.31 | -0.20 | -3.29 | -0.20 | -3.29 | -0.71 | -1.46 |
| 2015 | 0.53 | 0.98 | -2.04 | 0.98 | -2.04 | -0.78 | -1.50 |
| 2016 | 0.24 | 0.69 | -2.20 | 0.69 | -2.20 | 1.31 | 0.44 |
| 2017 | 0.70 | 1.29 | -2.72 | 1.29 | -2.72 | 1.08 | 0.06 |
| 2018 | 0.47 | 1.93 | -1.80 | 1.93 | -1.80 | 0.45 | -0.55 |
| 2019 | -0.08 | -0.68 | -3.92 | -0.68 | -3.92 | 1.75 | 0.80 |
| 2020 | 1.12 | 1.92 | 1.04 | 1.92 | 1.04 | 1.50 | 1.20 |
| 2021 | 0.14 | 0.31 | -1.35 | 0.31 | -1.35 | 0.85 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.39% against 3.30%).
- Against the market: long side 1.51% a year (Sharpe 0.76), short side 1.79% (Sharpe 0.96; positive = its names lagged the market); long share 46%. Raw: long 9.40%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.78% | 1.36 | 0.32 |
| mid | 29% | 0.97% | 0.64 | 0.34 |
| high | 17% | 0.56% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.044% | -1.3% | 2285 |
| GCO@2004-01-02 | GCO | 0.038% | 1.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.1% | 2013 |
| GLNG@2004-01-02 | GLNG | 0.035% | 1.1% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.034% | -1.0% | 545 |
| ITCI@2014-01-31 | ITCI | -0.033% | -1.0% | 1595 |
| OSTK@2004-01-02 | OSTK | -0.030% | -0.9% | 2180 |
| CWEI@2004-01-02 |  | -0.030% | -0.9% | 1336 |
| KOP@2006-02-01 | KOP | 0.028% | 0.9% | 2501 |
| GDP@2004-01-02 | GDP | -0.027% | -0.8% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2802% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2473% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1905% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 230.9% | -0.1829% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1818% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1639% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1442% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1310% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1308% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1192% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.26 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **7,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
