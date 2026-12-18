# r2_fc22_profit_crossing__ctrl_loss_h20

Control: every quarter with net_income_q < 0 at its release (any history), score -min(|net_income_q| / assets[1] / 0.01, 1), held 20 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.10 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1179% / 25% / -310% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0054 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.80 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.45% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.02 |
| residual Sharpe after momentum and reversal | 0.10 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.10 |
| rank IC x 100 | -0.13 | 0.47 |
| IC t-stat | -0.65 | 2.64 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.05 |
| Sharpe, gross, best-net half-life | -0.12 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.22 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.10** | -0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.10 | -0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | -0.45 | 0.07 | 0.01 | -0.30 | -0.14 | 0.07 | -0.24 | 0.19 | 0.25 | 0.25 | 0.64 | 0.32 | -0.22 | 0.57 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.10 | -1.89% | 1.95% | 15.4% |
| 2 | -0.76 | -0.10 | -1.87% | 1.44% | 11.4% |
| 5 | -0.75 | -0.23 | -1.90% | 1.11% | 8.8% |
| 10 | -0.55 | -0.08 | -1.37% | 0.92% | 7.3% |
| 20 | -0.40 | -0.12 | -1.05% | 0.48% | 3.8% |
| 40 | -0.41 | -0.17 | -1.14% | 0.41% | 3.2% |
| 60 | -0.42 | -0.19 | -1.20% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.23 | -0.28 | -0.27 | -0.19 | -0.16 | -0.11 | -0.12 | -0.07 | -0.01 | -0.09 | -0.13 | -0.06 | -0.00 | 0.00 | 0.11 | 0.19 | 0.10 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.06 | -0.29 | -1.51 | -0.29 | -1.51 | -0.38 | -0.73 |
| 2013 | -0.83 | -2.08 | -3.31 | -2.08 | -3.31 | -1.28 | -1.67 |
| 2014 | -0.81 | -0.94 | -1.90 | -0.94 | -1.90 | -1.54 | -1.86 |
| 2015 | 0.12 | -0.22 | -1.28 | -0.22 | -1.28 | 0.84 | 0.55 |
| 2016 | 0.25 | -0.53 | -1.37 | -0.53 | -1.37 | 1.59 | 1.31 |
| 2017 | 0.75 | 2.38 | 1.24 | 2.38 | 1.24 | -0.22 | -0.52 |
| 2018 | 0.70 | -1.76 | -2.73 | -1.76 | -2.73 | -1.03 | -1.33 |
| 2019 | -0.60 | 0.13 | -0.85 | 0.13 | -0.85 | -0.68 | -1.02 |
| 2020 | 0.64 | 1.10 | 0.36 | 1.10 | 0.36 | -1.64 | -1.89 |
| 2021 | -0.63 | 1.44 | 0.78 | 1.44 | 0.78 | 1.96 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -1179% of the gross P&L (25% of the absolute contributions); top 10 names: -310%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.38% against 0.23%).
- Against the market: long side 0.03% a year (Sharpe 0.02), short side 0.18% (Sharpe 0.06; positive = its names lagged the market); long share 15%. Raw: long 5.38%, short -5.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.04% | 0.03 | 0.25 |
| mid | -47% | -0.11% | -0.08 | 0.23 |
| high | 130% | 0.30% | 0.24 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRED@2004-01-02 | FRED | -0.151% | -65.7% | 954 |
| SGEN@2004-01-02 | SGEN | -0.078% | -33.8% | 1732 |
| ZUO@2018-04-12 | ZUO | -0.072% | -31.2% | 529 |
| CREE@2004-01-02 | WOLF | -0.065% | -28.4% | 1732 |
| BLUE@2013-06-19 | BLUE | -0.062% | -26.8% | 1325 |
| ALNY@2004-05-28 | ALNY | -0.059% | -25.6% | 1732 |
| COUP@2016-10-06 | COUP | -0.058% | -25.1% | 782 |
| PD@2019-04-11 | PD | -0.057% | -24.9% | 344 |
| BLOX@2012-04-20 |  | -0.056% | -24.4% | 607 |
| DOCU@2018-04-27 | DOCU | -0.056% | -24.3% | 517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01345 | 81.1% | -1.0905% | -47.5% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00661 | 72.4% | -0.4786% | -20.9% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.01331 | -32.6% | 0.4343% | 18.9% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01490 | 28.6% | -0.4263% | -18.6% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00699 | 55.5% | -0.3874% | -16.9% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | -0.00948 | 38.6% | -0.3655% | -15.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00454 | 76.3% | -0.3463% | -15.1% |  |
| 2019-06-25 | DMN@2004-01-02 | PYX | -0.01274 | 26.9% | -0.3425% | -14.9% |  |
| 2017-06-26 | FRED@2004-01-02 | FRED | -0.01431 | 23.0% | -0.3295% | -14.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00607 | 50.7% | -0.3075% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.10 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **69,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
