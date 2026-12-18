# r2_fs77_cfo_reclass_up__q_up_cnt

Interim upward leg, binary: -1 per upward recast in the window (clipped at -3).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.98 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 47% / -16% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.86 |
| Sharpe, net, traded one session later | 0.82 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 2.82% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 3.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 1.08 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.96 | 1.02 |
| residual Sharpe after momentum and reversal | 1.02 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 1.04 |
| rank IC x 100 | -0.04 | 0.11 |
| IC t-stat | -0.23 | 0.72 |
| P&L t-stat, gross, unsmoothed | 3.06 | 3.23 |
| Sharpe, gross, best-net half-life | 1.03 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.95 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.03 | **1.02** | 0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.96 | 0.93 | 0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.02 | -0.02 | 0.07 | 0.01 | 0.04 | 0.03 | 0.06 | 0.03 | -0.01 | -0.00 | 0.01 | -0.07 | -0.02 | 0.02 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.77 | 0.96 | 2.51% | 0.40% | 3.2% |
| 2 | 0.83 | 1.00 | 2.73% | 0.35% | 2.7% |
| 5 | 0.86 | 1.03 | 2.82% | 0.33% | 2.6% |
| 10 | 0.86 | 1.02 | 2.79% | 0.32% | 2.5% |
| 20 | 0.83 | 0.99 | 2.66% | 0.31% | 2.5% |
| 40 | 0.73 | 0.90 | 2.27% | 0.30% | 2.4% |
| 60 | 0.64 | 0.82 | 1.97% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.07 | -0.09 | -0.03 | -0.00 | -0.01 | 0.00 | -0.02 | -0.01 | 0.01 | -0.01 | -0.01 | -0.03 | -0.05 | -0.05 | -0.05 | -0.06 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.20 | -0.01 | 0.28 | 0.03 | 0.20 | -0.01 |
| 2013 | -0.07 | 3.85 | 3.62 | 3.87 | 3.61 | 3.85 | 3.62 |
| 2014 | -0.16 | 1.09 | 0.85 | 1.10 | 0.83 | 1.09 | 0.85 |
| 2015 | 0.06 | 1.62 | 1.45 | 1.61 | 1.41 | 1.62 | 1.45 |
| 2016 | 0.21 | 1.26 | 1.07 | 1.46 | 1.23 | 1.26 | 1.07 |
| 2017 | 1.25 | 0.23 | -0.04 | 0.14 | -0.16 | 0.23 | -0.04 |
| 2018 | 1.07 | 0.27 | 0.08 | -0.46 | -0.68 | 0.27 | 0.08 |
| 2019 | -0.40 | 0.48 | 0.38 | 0.36 | 0.25 | 0.48 | 0.38 |
| 2020 | -0.87 | -0.35 | -0.48 | -0.44 | -0.59 | -0.35 | -0.48 |
| 2021 | -1.19 | 2.57 | 2.42 | 2.33 | 2.15 | 2.57 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.03

- Top 1% of name-days: -57% of the gross P&L (47% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.16% against 3.37%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 3.41% (Sharpe 0.95; positive = its names lagged the market); long share -0%. Raw: long 7.69%, short -4.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.14% | 0.90 | 0.29 |
| mid | 25% | 0.84% | 0.40 | 0.28 |
| high | 11% | 0.39% | 0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.496% | -14.7% | 1004 |
| PZZA@2004-01-02 | PZZA | -0.395% | -11.7% | 2221 |
| CATS@2017-04-26 | OTRK | 0.372% | 11.1% | 315 |
| BCEI@2011-12-15 |  | 0.344% | 10.2% | 1292 |
| UNT@2004-01-02 | UNT | 0.324% | 9.6% | 1633 |
| CURO@2017-12-07 | CURO | -0.254% | -7.5% | 169 |
| PIR@2004-01-02 | PIR | 0.247% | 7.3% | 1219 |
| DVN@2004-01-02 | DVN | -0.242% | -7.2% | 2221 |
| VC@2011-01-10 | VC | -0.222% | -6.6% | 1681 |
| TTD@2016-09-21 | TTD | -0.211% | -6.3% | 774 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03904 | -33.7% | 1.3159% | 3.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02820 | 46.3% | -1.3068% | -3.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03482 | -37.4% | 1.3021% | 3.9% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02912 | -44.5% | 1.2964% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03310 | 38.8% | -1.2829% | -3.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03402 | -31.0% | 1.0558% | 3.1% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.02952 | 31.6% | -0.9319% | -2.8% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03935 | -23.2% | 0.9142% | 2.7% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03253 | 28.0% | -0.9118% | -2.7% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.03454 | -26.0% | 0.8973% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: -70% of the gross P&L (47% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.94% against 3.14%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 3.17% (Sharpe 0.89; positive = its names lagged the market); long share -0%. Raw: long 7.65%, short -4.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 2.09% | 0.88 | 0.29 |
| mid | 27% | 0.84% | 0.40 | 0.28 |
| high | 7% | 0.21% | 0.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.463% | -14.8% | 994 |
| PZZA@2004-01-02 | PZZA | -0.405% | -12.9% | 2211 |
| CATS@2017-04-26 | OTRK | 0.380% | 12.1% | 315 |
| BCEI@2011-12-15 |  | 0.318% | 10.1% | 1292 |
| UNT@2004-01-02 | UNT | 0.310% | 9.9% | 1623 |
| TTD@2016-09-21 | TTD | -0.260% | -8.3% | 764 |
| PIR@2004-01-02 | PIR | 0.251% | 8.0% | 1219 |
| VC@2011-01-10 | VC | -0.249% | -7.9% | 1671 |
| CURO@2017-12-07 | CURO | -0.237% | -7.6% | 169 |
| DVN@2004-01-02 | DVN | -0.232% | -7.4% | 2211 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02843 | 46.3% | -1.3178% | -4.2% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03501 | -37.4% | 1.3094% | 4.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02892 | -44.5% | 1.2873% | 4.1% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03260 | 38.8% | -1.2635% | -4.0% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03550 | -33.7% | 1.1965% | 3.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03346 | -31.0% | 1.0384% | 3.3% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03063 | 31.6% | -0.9669% | -3.1% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03507 | 26.6% | -0.9320% | -3.0% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03206 | 28.0% | -0.8985% | -2.9% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04396 | -19.4% | 0.8549% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.16 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **32,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
