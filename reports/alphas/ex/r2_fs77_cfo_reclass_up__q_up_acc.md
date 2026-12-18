# r2_fs77_cfo_reclass_up__q_up_acc

Interim upward leg, events known by the acceptance rule.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.01 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.97 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 47% / -16% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.85 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 2.79% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 3.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 1.07 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.95 | 1.01 |
| residual Sharpe after momentum and reversal | 1.01 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 1.04 |
| rank IC x 100 | -0.05 | 0.09 |
| IC t-stat | -0.26 | 0.62 |
| P&L t-stat, gross, unsmoothed | 3.02 | 3.17 |
| Sharpe, gross, best-net half-life | 1.02 | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.85 | 0.94 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.02 | **1.01** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.95 | 0.92 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.02 | -0.02 | 0.07 | 0.01 | 0.03 | 0.03 | 0.06 | 0.03 | -0.01 | -0.00 | 0.01 | -0.06 | -0.03 | 0.02 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.76 | 0.95 | 2.49% | 0.40% | 3.2% |
| 2 | 0.82 | 1.00 | 2.71% | 0.35% | 2.7% |
| 5 | 0.85 | 1.02 | 2.79% | 0.33% | 2.6% |
| 10 | 0.85 | 1.01 | 2.76% | 0.32% | 2.5% |
| 20 | 0.82 | 0.98 | 2.63% | 0.31% | 2.5% |
| 40 | 0.72 | 0.89 | 2.24% | 0.30% | 2.4% |
| 60 | 0.63 | 0.81 | 1.95% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.07 | -0.07 | -0.06 | -0.01 | -0.02 | 0.01 | 0.00 | -0.00 | -0.00 | -0.01 | -0.01 | -0.03 | -0.05 | -0.05 | -0.06 | -0.06 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.21 | -0.00 | 0.23 | -0.02 | 0.21 | -0.00 |
| 2013 | -0.07 | 3.83 | 3.61 | 3.85 | 3.59 | 3.83 | 3.61 |
| 2014 | -0.13 | 1.08 | 0.83 | 1.12 | 0.85 | 1.08 | 0.83 |
| 2015 | 0.00 | 1.61 | 1.43 | 1.57 | 1.38 | 1.61 | 1.43 |
| 2016 | 0.20 | 1.21 | 1.01 | 1.40 | 1.17 | 1.21 | 1.01 |
| 2017 | 1.23 | 0.23 | -0.04 | 0.09 | -0.21 | 0.23 | -0.04 |
| 2018 | 1.01 | 0.24 | 0.06 | -0.53 | -0.73 | 0.24 | 0.06 |
| 2019 | -0.37 | 0.49 | 0.39 | 0.40 | 0.29 | 0.49 | 0.39 |
| 2020 | -0.92 | -0.36 | -0.50 | -0.44 | -0.59 | -0.36 | -0.50 |
| 2021 | -1.18 | 2.58 | 2.43 | 2.36 | 2.18 | 2.58 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.02

- Top 1% of name-days: -58% of the gross P&L (47% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.13% against 3.34%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 3.38% (Sharpe 0.94; positive = its names lagged the market); long share -0%. Raw: long 7.68%, short -4.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.14% | 0.90 | 0.29 |
| mid | 24% | 0.81% | 0.39 | 0.28 |
| high | 11% | 0.38% | 0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.500% | -15.0% | 1004 |
| PZZA@2004-01-02 | PZZA | -0.395% | -11.8% | 2221 |
| CATS@2017-04-26 | OTRK | 0.376% | 11.3% | 315 |
| BCEI@2011-12-15 |  | 0.337% | 10.1% | 1292 |
| UNT@2004-01-02 | UNT | 0.324% | 9.7% | 1633 |
| CURO@2017-12-07 | CURO | -0.255% | -7.6% | 169 |
| PIR@2004-01-02 | PIR | 0.248% | 7.4% | 1219 |
| DVN@2004-01-02 | DVN | -0.238% | -7.1% | 2221 |
| VC@2011-01-10 | VC | -0.225% | -6.7% | 1681 |
| TTD@2016-09-21 | TTD | -0.211% | -6.3% | 774 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02940 | -44.5% | 1.3088% | 3.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03880 | -33.7% | 1.3077% | 3.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02817 | 46.3% | -1.3056% | -3.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03471 | -37.4% | 1.2982% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03322 | 38.8% | -1.2875% | -3.9% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03407 | -31.0% | 1.0573% | 3.2% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.02981 | 31.6% | -0.9408% | -2.8% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.03503 | -26.0% | 0.9100% | 2.7% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03915 | -23.2% | 0.9094% | 2.7% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03244 | 28.0% | -0.9092% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: -71% of the gross P&L (47% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.92% against 3.12%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 3.20% (Sharpe 0.89; positive = its names lagged the market); long share -2%. Raw: long 7.60%, short -4.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 2.05% | 0.86 | 0.29 |
| mid | 26% | 0.83% | 0.39 | 0.28 |
| high | 8% | 0.24% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.467% | -15.0% | 994 |
| PZZA@2004-01-02 | PZZA | -0.405% | -13.0% | 2211 |
| CATS@2017-04-26 | OTRK | 0.383% | 12.3% | 315 |
| BCEI@2011-12-15 |  | 0.318% | 10.2% | 1292 |
| UNT@2004-01-02 | UNT | 0.313% | 10.0% | 1623 |
| VC@2011-01-10 | VC | -0.253% | -8.1% | 1671 |
| PIR@2004-01-02 | PIR | 0.248% | 7.9% | 1219 |
| CURO@2017-12-07 | CURO | -0.239% | -7.7% | 169 |
| TTD@2016-09-21 | TTD | -0.227% | -7.3% | 764 |
| DVN@2004-01-02 | DVN | -0.227% | -7.3% | 2211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02841 | 46.3% | -1.3165% | -4.2% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03493 | -37.4% | 1.3062% | 4.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02921 | -44.5% | 1.3003% | 4.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03272 | 38.8% | -1.2682% | -4.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03550 | -33.7% | 1.1966% | 3.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03351 | -31.0% | 1.0399% | 3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03091 | 31.6% | -0.9758% | -3.1% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03531 | 26.6% | -0.9384% | -3.0% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03197 | 28.0% | -0.8960% | -2.9% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04412 | -19.4% | 0.8581% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.16 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **33,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
