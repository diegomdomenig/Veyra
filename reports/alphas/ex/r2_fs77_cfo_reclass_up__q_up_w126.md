# r2_fs77_cfo_reclass_up__q_up_w126

Interim upward leg, events of the last 126 sessions.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.62 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 47% / 11% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0108 / -1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.79% / 3.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.77 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.41 | 0.47 |
| residual Sharpe after momentum and reversal | 0.62 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.76 |
| rank IC x 100 | -0.02 | 0.09 |
| IC t-stat | -0.09 | 0.50 |
| P&L t-stat, gross, unsmoothed | 1.21 | 1.39 |
| Sharpe, gross, best-net half-life | 0.67 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.65 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.67 | **0.62** | 0.05 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.40 | 0.04 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.00 | -0.02 | 0.07 | 0.01 | 0.07 | 0.00 | 0.06 | 0.03 | -0.03 | -0.00 | 0.02 | -0.05 | -0.00 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.41 | 0.58% | 0.47% | 3.7% |
| 2 | 0.37 | 0.55 | 1.13% | 0.38% | 3.0% |
| 5 | 0.45 | 0.62 | 1.39% | 0.36% | 2.8% |
| 10 | 0.29 | 0.46 | 0.94% | 0.33% | 2.7% |
| 20 | 0.41 | 0.56 | 1.39% | 0.33% | 2.7% |
| 40 | 0.51 | 0.67 | 1.73% | 0.32% | 2.5% |
| 60 | 0.44 | 0.60 | 1.42% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | 0.02 | 0.10 | 0.14 | 0.20 | 0.21 | 0.08 | 0.14 | 0.20 | 0.24 | 0.20 | 0.19 | 0.17 | 0.13 | 0.17 | 0.21 | 0.23 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -0.80 | -0.98 | 0.39 | 0.09 | -0.80 | -0.98 |
| 2013 | -0.45 | 3.55 | 3.35 | 1.93 | 1.69 | 3.55 | 3.35 |
| 2014 | 0.01 | 0.72 | 0.49 | 0.05 | -0.26 | 0.72 | 0.49 |
| 2015 | 0.39 | 1.33 | 1.16 | 1.05 | 0.88 | 1.33 | 1.16 |
| 2016 | 0.36 | 1.00 | 0.83 | 0.77 | 0.53 | 1.00 | 0.83 |
| 2017 | 1.34 | -0.33 | -0.61 | -1.23 | -1.54 | -0.33 | -0.61 |
| 2018 | nan | -0.45 | -0.61 | n/a | n/a | -0.45 | -0.61 |
| 2019 | -0.51 | 0.38 | 0.28 | 0.17 | 0.04 | 0.38 | 0.28 |
| 2020 | -2.15 | -0.91 | -1.05 | -1.50 | -1.72 | -0.91 | -1.05 |
| 2021 | -1.66 | 1.98 | 1.83 | 0.78 | 0.57 | 1.98 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.67

- Top 1% of name-days: -78% of the gross P&L (47% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.14% against 2.26%).
- Against the market: long side -0.79% a year (Sharpe -0.44), short side 3.08% (Sharpe 0.83; positive = its names lagged the market); long share -34%. Raw: long 6.19%, short -3.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.89% | 0.77 | 0.27 |
| mid | 33% | 0.74% | 0.34 | 0.27 |
| high | -16% | -0.36% | -0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.597% | 26.4% | 1243 |
| CATS@2017-04-26 | OTRK | 0.530% | 23.4% | 313 |
| PZZA@2004-01-02 | PZZA | -0.387% | -17.1% | 2116 |
| UNT@2004-01-02 | UNT | 0.326% | 14.4% | 1577 |
| DKNG@2020-04-24 | DKNG | 0.240% | 10.6% | 165 |
| TEX@2004-01-02 | TEX | -0.217% | -9.6% | 2116 |
| AQUA@2017-11-02 | AQUA | -0.213% | -9.4% | 562 |
| DVN@2004-01-02 | DVN | -0.211% | -9.3% | 2116 |
| FAF@2004-01-02 |  | -0.209% | -9.2% | 1989 |
| TTD@2016-09-21 | TTD | -0.206% | -9.1% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.04402 | -44.5% | 1.9596% | 8.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.03667 | 46.3% | -1.6995% | -7.5% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.04383 | 38.8% | -1.6988% | -7.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.04457 | -37.4% | 1.6666% | 7.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03576 | -33.7% | 1.2054% | 5.3% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.04397 | 26.6% | -1.1687% | -5.2% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02916 | 38.3% | -1.1170% | -4.9% |  |
| 2020-03-16 | CUBI@2013-05-16 | CUBI | -0.04561 | -22.6% | 1.0298% | 4.6% |  |
| 2020-03-10 | MTW@2004-01-02 | MTW | -0.04619 | 21.0% | -0.9719% | -4.3% |  |
| 2020-03-16 | PZZA@2004-01-02 | PZZA | -0.04394 | -21.7% | 0.9538% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -231% of the gross P&L (49% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.19% against 1.21%).
- Against the market: long side -0.71% a year (Sharpe -0.57), short side 1.93% (Sharpe 0.60; positive = its names lagged the market); long share -59%. Raw: long 5.01%, short -3.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.02% | 0.48 | 0.21 |
| mid | 56% | 0.68% | 0.37 | 0.20 |
| high | -40% | -0.49% | -0.29 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CATS@2017-04-26 | OTRK | 0.366% | 30.1% | 135 |
| UNT@2004-01-02 | UNT | 0.314% | 25.9% | 1338 |
| PIR@2004-01-02 | PIR | 0.260% | 21.5% | 1115 |
| SPWRA@2008-09-30 | SPWR | -0.255% | -21.0% | 1488 |
| PZZA@2004-01-02 | PZZA | -0.253% | -20.9% | 1619 |
| TTD@2016-09-21 | TTD | -0.246% | -20.3% | 331 |
| PRAA@2004-01-02 | PRAA | 0.229% | 18.9% | 1619 |
| DKNG@2020-04-24 | DKNG | 0.223% | 18.4% | 101 |
| ILMN@2004-01-02 | ILMN | -0.214% | -17.7% | 1619 |
| FD@2004-01-02 | M | 0.194% | 16.0% | 1619 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.04418 | -44.5% | 1.9665% | 16.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.03645 | 46.3% | -1.6891% | -13.9% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03213 | 31.6% | -1.0142% | -8.4% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.03456 | 26.6% | -0.9196% | -7.6% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04412 | -19.4% | 0.8581% | 7.1% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02212 | 38.3% | -0.8473% | -7.0% |  |
| 2014-06-19 | TRGP@2010-12-07 | TRGP | -0.04063 | 20.4% | -0.8308% | -6.9% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03557 | -23.2% | 0.8262% | 6.8% |  |
| 2012-07-26 | PHM@2004-01-02 | PHM | -0.04394 | 18.4% | -0.8068% | -6.7% |  |
| 2019-11-08 | MTW@2004-01-02 | MTW | -0.04388 | 16.5% | -0.7219% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.16 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **32,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
