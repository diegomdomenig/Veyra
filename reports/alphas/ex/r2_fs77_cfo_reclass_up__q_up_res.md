# r2_fs77_cfo_reclass_up__q_up_res

Interim upward leg residualised among event names on accruals and on cfo_ttm / assets (other names 0).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 45% / -28% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 2.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.62 | 0.54 |
| residual Sharpe after momentum and reversal | 0.67 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.51 |
| rank IC x 100 | 0.00 | 0.12 |
| IC t-stat | 0.02 | 0.79 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.70 |
| Sharpe, gross, best-net half-life | 0.65 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.67** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.62 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.01 | -0.01 | 0.06 | 0.04 | -0.01 | 0.07 | 0.05 | -0.04 | -0.01 | -0.03 | -0.05 | -0.10 | -0.03 | 0.03 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.40 | 0.62 | 1.38% | 0.56% | 4.4% |
| 2 | 0.39 | 0.58 | 1.37% | 0.44% | 3.5% |
| 5 | 0.39 | 0.56 | 1.34% | 0.39% | 3.1% |
| 10 | 0.42 | 0.59 | 1.44% | 0.36% | 2.9% |
| 20 | 0.45 | 0.62 | 1.53% | 0.34% | 2.7% |
| 40 | 0.46 | 0.63 | 1.52% | 0.32% | 2.6% |
| 60 | 0.48 | 0.65 | 1.54% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.02 | -0.01 | -0.03 | 0.04 | 0.06 | 0.05 | 0.04 | 0.07 | 0.03 | -0.00 | 0.02 | 0.04 | -0.05 | -0.04 | -0.02 | -0.01 | 0.00 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.92 | -1.12 | -0.13 | -0.46 | -0.92 | -1.12 |
| 2013 | -0.33 | 2.87 | 2.66 | 2.95 | 2.65 | 2.87 | 2.66 |
| 2014 | -0.22 | 0.94 | 0.70 | 1.06 | 0.77 | 0.94 | 0.70 |
| 2015 | 0.14 | 1.70 | 1.49 | 1.69 | 1.48 | 1.70 | 1.49 |
| 2016 | 0.51 | 0.90 | 0.68 | 1.36 | 1.11 | 0.90 | 0.68 |
| 2017 | 0.88 | 1.12 | 0.90 | -0.31 | -0.65 | 1.12 | 0.90 |
| 2018 | 1.03 | 0.87 | 0.65 | -0.66 | -0.89 | 0.87 | 0.65 |
| 2019 | -0.58 | 0.29 | 0.20 | 0.38 | 0.26 | 0.29 | 0.20 |
| 2020 | -0.67 | -0.44 | -0.57 | -0.53 | -0.70 | -0.44 | -0.57 |
| 2021 | -0.74 | 1.03 | 0.88 | 1.17 | 0.95 | 1.03 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -116% of the gross P&L (45% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.86% against 2.09%).
- Against the market: long side -0.15% a year (Sharpe -0.08), short side 2.25% (Sharpe 0.64; positive = its names lagged the market); long share -7%. Raw: long 7.29%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 1.86% | 0.82 | 0.30 |
| mid | 28% | 0.58% | 0.28 | 0.30 |
| high | -17% | -0.36% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.553% | -26.4% | 1114 |
| BCEI@2011-12-15 |  | 0.359% | 17.2% | 1292 |
| PZZA@2004-01-02 | PZZA | -0.330% | -15.8% | 2331 |
| UNT@2004-01-02 | UNT | 0.329% | 15.7% | 1743 |
| CATS@2017-04-26 | OTRK | 0.310% | 14.8% | 315 |
| CURO@2017-12-07 | CURO | -0.277% | -13.2% | 169 |
| TEX@2004-01-02 | TEX | -0.223% | -10.7% | 2331 |
| CREE@2004-01-02 | WOLF | -0.221% | -10.6% | 2331 |
| TWGP@2004-10-21 | TWGP | 0.219% | 10.5% | 462 |
| UTHR@2004-01-02 | UTHR | -0.203% | -9.7% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03620 | 38.8% | -1.4032% | -6.7% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03685 | -37.4% | 1.3781% | 6.6% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.04035 | -33.7% | 1.3599% | 6.5% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03730 | -31.0% | 1.1577% | 5.5% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02463 | 46.3% | -1.1417% | -5.5% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02624 | 38.3% | -1.0051% | -4.8% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02246 | -44.5% | 0.9997% | 4.8% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.04061 | -23.2% | 0.9433% | 4.5% |  |
| 2020-03-19 | ASF@2004-01-02 | NSP | -0.03730 | 25.1% | -0.9358% | -4.5% |  |
| 2021-05-10 | TTD@2016-09-21 | TTD | -0.03586 | -26.0% | 0.9316% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: -112% of the gross P&L (49% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.97% against 2.16%).
- Against the market: long side -0.57% a year (Sharpe -0.29), short side 2.74% (Sharpe 0.77; positive = its names lagged the market); long share -26%. Raw: long 7.09%, short -4.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.90% | 0.77 | 0.29 |
| mid | 45% | 0.97% | 0.43 | 0.28 |
| high | -33% | -0.71% | -0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.454% | -21.0% | 994 |
| CATS@2017-04-26 | OTRK | 0.405% | 18.8% | 315 |
| PZZA@2004-01-02 | PZZA | -0.382% | -17.7% | 2211 |
| UNT@2004-01-02 | UNT | 0.307% | 14.2% | 1623 |
| R@2004-01-02 | R | 0.295% | 13.7% | 2211 |
| BCEI@2011-12-15 |  | 0.288% | 13.3% | 1292 |
| TTD@2016-09-21 | TTD | -0.268% | -12.4% | 764 |
| PIR@2004-01-02 | PIR | 0.260% | 12.1% | 1219 |
| DVN@2004-01-02 | DVN | -0.251% | -11.6% | 2211 |
| VC@2011-01-10 | VC | -0.248% | -11.5% | 1671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02835 | 46.3% | -1.3141% | -6.1% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03496 | -37.4% | 1.3075% | 6.1% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02909 | -44.5% | 1.2951% | 6.0% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03275 | 38.8% | -1.2694% | -5.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03551 | -33.7% | 1.1968% | 5.6% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03340 | -31.0% | 1.0365% | 4.8% |  |
| 2015-12-16 | ADXS@2013-10-17 | ADXS | -0.03049 | 31.6% | -0.9624% | -4.5% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.03530 | 26.6% | -0.9381% | -4.4% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03203 | 28.0% | -0.8978% | -4.2% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04405 | -19.4% | 0.8568% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.17 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **32,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
