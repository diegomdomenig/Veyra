# r2_fc22_profit_crossing__h5

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 252% / 39% / 23% |
| rank IC (1 session ahead), mean | -0.0090 |
| IC information ratio, annualised | -1.59 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0092 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 1.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.36% / 0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.73 |
| residual Sharpe after momentum and reversal | 0.67 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.74 |
| rank IC x 100 | -0.90 | -0.19 |
| IC t-stat | -0.68 | -0.21 |
| P&L t-stat, gross, unsmoothed | 1.99 | 2.07 |
| Sharpe, gross, best-net half-life | 0.56 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.40 |
| best-net half-life | 5 | 0 |
| style R² | 0.04 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.67** | 0.01 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.67 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.04 | 0.00 | 0.00 | -0.02 | 0.11 | 0.06 | 0.01 | 0.12 | -0.09 | -0.06 | -0.10 | -0.02 | 0.04 | 0.04 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.67 | 0.17% | 0.21% | 1.7% |
| 2 | 0.27 | 0.54 | 0.18% | 0.17% | 1.4% |
| 5 | 0.33 | 0.56 | 0.25% | 0.16% | 1.3% |
| 10 | 0.09 | 0.27 | 0.09% | 0.16% | 1.3% |
| 20 | 0.22 | 0.39 | 0.28% | 0.17% | 1.4% |
| 40 | 0.05 | 0.19 | 0.08% | 0.18% | 1.4% |
| 60 | -0.16 | -0.00 | -0.29% | 0.20% | 1.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.90 | 0.83 | 1.69 | 0.84 | 0.92 | 0.24 | -0.04 | 0.21 | -0.82 | -0.45 | 0.39 | 0.48 | 1.18 | 3.02 | 2.94 | 2.01 | 1.71 | 0.30 | -1.08 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | -0.62 | 1.04 | 0.40 | 1.04 | 0.40 | 1.75 | 1.44 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | 0.40 | 1.13 | 0.93 | 1.13 | 0.93 | 0.48 | 0.30 |
| 2018 | 0.25 | 1.34 | 0.55 | 1.34 | 0.55 | 0.58 | -0.08 |
| 2019 | 1.04 | 0.92 | 0.20 | 0.92 | 0.20 | 2.39 | 2.02 |
| 2020 | -3.11 | 1.35 | 0.86 | 1.35 | 0.86 | 0.65 | 0.38 |
| 2021 | -0.93 | -0.45 | -0.83 | -0.45 | -0.83 | -0.37 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 252% of the gross P&L (39% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.39% against 0.39%).
- Against the market: long side -0.20% a year (Sharpe -0.37), short side 0.58% (Sharpe 0.80; positive = its names lagged the market); long share -51%. Raw: long -0.58%, short 0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.07% | 0.17 | 0.01 |
| mid | 21% | 0.08% | 0.23 | 0.01 |
| high | 62% | 0.24% | 0.78 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROSE@2006-02-13 | ROSE | -0.040% | -10.3% | 6 |
| MGNX@2013-10-10 | MGNX | 0.035% | 9.0% | 72 |
| CTMX@2015-10-08 | CTMX | -0.029% | -7.5% | 37 |
| GWB@2014-10-15 | GWB | 0.028% | 7.3% | 66 |
| BZH@2004-01-02 | BZH | 0.027% | 6.9% | 72 |
| EIGI@2013-10-25 | EIGI | 0.024% | 6.2% | 42 |
| KLIC@2004-01-02 | KLIC | 0.022% | 5.6% | 72 |
| VRX@2004-01-02 | BHC | 0.021% | 5.5% | 72 |
| OSTK@2004-01-02 | OSTK | 0.021% | 5.5% | 57 |
| POSTw@2012-01-27 | POST | -0.021% | -5.4% | 72 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-11 | ROSE@2006-02-13 | ROSE | -0.01590 | 27.2% | -0.4325% | -11.2% |  |
| 2020-05-14 | CTMX@2015-10-08 | CTMX | 0.00777 | -36.1% | -0.2804% | -7.3% |  |
| 2017-05-10 | ATW@2004-01-02 | ATW | -0.01719 | 12.4% | -0.2127% | -5.5% |  |
| 2021-08-10 | LTHM@2018-10-11 | LTHM | 0.01516 | 12.3% | 0.1869% | 4.8% |  |
| 2015-05-13 | POSTw@2012-01-27 | POST | 0.01812 | -8.2% | -0.1482% | -3.8% |  |
| 2018-01-29 | MXIM@2004-01-02 | MXIM | -0.01170 | 12.3% | -0.1440% | -3.7% |  |
| 2018-02-14 | TOWR@2010-10-15 | TOWR | -0.01063 | 12.5% | -0.1323% | -3.4% |  |
| 2017-05-11 | VRX@2004-01-02 | VRX | 0.01456 | 8.8% | 0.1286% | 3.3% |  |
| 2018-02-23 | UCO@2004-01-02 | AROC | 0.01095 | 11.5% | 0.1263% | 3.3% |  |
| 2020-08-05 | OSTK@2004-01-02 | OSTK | 0.00898 | 13.9% | 0.1248% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -1.06 | -0.68 |

## Trials

Trials in this window, every evaluation counted: **67,797**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
