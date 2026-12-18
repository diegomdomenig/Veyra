# r2_fs77_cfo_reclass_up__q_up_w378

Interim upward leg, events of the last 378 sessions.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -142% / 44% / -44% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0053 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / 2.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.83 |
| residual Sharpe after momentum and reversal | 0.73 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.77 |
| rank IC x 100 | -0.08 | 0.12 |
| IC t-stat | -0.44 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.67 |
| Sharpe, gross, best-net half-life | 0.74 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.67 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.73** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.75 | 0.73 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | 0.00 | -0.02 | 0.05 | 0.03 | 0.02 | 0.03 | 0.06 | -0.00 | -0.03 | -0.03 | -0.01 | -0.08 | -0.02 | 0.02 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.75 | 1.62% | 0.37% | 3.0% |
| 2 | 0.56 | 0.74 | 1.65% | 0.33% | 2.6% |
| 5 | 0.53 | 0.72 | 1.57% | 0.32% | 2.5% |
| 10 | 0.50 | 0.68 | 1.47% | 0.31% | 2.4% |
| 20 | 0.38 | 0.56 | 1.11% | 0.30% | 2.4% |
| 40 | 0.29 | 0.48 | 0.86% | 0.30% | 2.4% |
| 60 | 0.20 | 0.39 | 0.58% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.07 | -0.07 | -0.09 | -0.07 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.05 | -0.07 | -0.05 | -0.05 | -0.04 | -0.02 | -0.02 | -0.01 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.03 | -0.23 | 0.03 | -0.23 | -0.10 | -0.33 |
| 2013 | 0.02 | 3.96 | 3.70 | 3.96 | 3.70 | 4.02 | 3.78 |
| 2014 | -0.89 | 1.15 | 0.86 | 1.15 | 0.86 | 1.13 | 0.86 |
| 2015 | -0.35 | 1.84 | 1.59 | 1.84 | 1.59 | 1.90 | 1.67 |
| 2016 | 0.27 | 0.85 | 0.58 | 0.85 | 0.58 | 0.72 | 0.47 |
| 2017 | 1.27 | 0.92 | 0.63 | 0.92 | 0.63 | 0.90 | 0.63 |
| 2018 | 0.91 | 0.20 | -0.10 | 0.20 | -0.10 | -0.02 | -0.30 |
| 2019 | -0.40 | 0.36 | 0.25 | 0.36 | 0.25 | 0.49 | 0.39 |
| 2020 | -0.51 | -0.59 | -0.73 | -0.59 | -0.73 | -0.57 | -0.71 |
| 2021 | -0.95 | 1.24 | 1.04 | 1.24 | 1.04 | 1.25 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: -142% of the gross P&L (44% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.99% against 2.22%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side 2.09% (Sharpe 0.64; positive = its names lagged the market); long share 7%. Raw: long 8.01%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.61% | 0.76 | 0.29 |
| mid | 25% | 0.56% | 0.29 | 0.29 |
| high | 2% | 0.05% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.387% | -17.4% | 1095 |
| PZZA@2004-01-02 | PZZA | -0.365% | -16.4% | 2312 |
| BCEI@2011-12-15 |  | 0.365% | 16.4% | 1292 |
| UNT@2004-01-02 | UNT | 0.311% | 14.0% | 1724 |
| CATS@2017-04-26 | OTRK | 0.274% | 12.3% | 315 |
| CREE@2004-01-02 | WOLF | -0.248% | -11.2% | 2312 |
| CURO@2017-12-07 | CURO | -0.243% | -10.9% | 169 |
| TTD@2016-09-21 | TTD | -0.227% | -10.2% | 865 |
| PETQ@2017-07-21 | PETQ | -0.226% | -10.1% | 633 |
| DVN@2004-01-02 | DVN | -0.225% | -10.1% | 2312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.03493 | -37.4% | 1.3062% | 5.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.03272 | 38.8% | -1.2682% | -5.7% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03550 | -33.7% | 1.1966% | 5.4% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.03351 | -31.0% | 1.0399% | 4.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02076 | 46.3% | -0.9623% | -4.3% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02127 | -44.5% | 0.9470% | 4.3% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.03197 | 28.0% | -0.8960% | -4.0% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04412 | -19.4% | 0.8581% | 3.9% |  |
| 2020-03-19 | ASF@2004-01-02 | NSP | -0.03348 | 25.1% | -0.8398% | -3.8% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03557 | -23.2% | 0.8262% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.17 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **32,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
