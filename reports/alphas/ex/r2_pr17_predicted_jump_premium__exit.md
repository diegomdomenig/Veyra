# r2_pr17_predicted_jump_premium__exit

Main score, 0 once the event looks done (recent event or a gap at t).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 204% / 33% / 30% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.57 |
| residual Sharpe after momentum and reversal | 0.74 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.50 |
| rank IC x 100 | 0.18 | 0.02 |
| IC t-stat | 1.12 | 0.12 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.74 |
| Sharpe, gross, best-net half-life | 0.12 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.74** | 0.02 | -0.09 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.74 | 0.02 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.07 | 0.10 | -0.06 | 0.07 | 0.01 | -0.01 | -0.08 | 0.04 | 0.01 | -0.01 | 0.14 | 0.05 | -0.03 | 0.06 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.65 | -3.25% | 4.97% | 39.4% |
| 2 | -0.93 | 0.29 | -2.33% | 2.80% | 22.2% |
| 5 | -0.97 | 0.07 | -1.98% | 1.88% | 14.9% |
| 10 | -1.02 | -0.08 | -1.69% | 1.31% | 10.4% |
| 20 | -0.91 | -0.06 | -1.24% | 0.90% | 7.2% |
| 40 | -0.63 | 0.07 | -0.80% | 0.64% | 5.1% |
| 60 | -0.49 | 0.12 | -0.64% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | 0.03 | 0.04 | 0.05 | 0.04 | -0.03 | -0.18 | -0.13 | -0.16 | -0.13 | -0.18 | -0.15 | -0.07 | -0.05 | 0.11 | 0.01 | 0.00 | 0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.43 | -0.14 | 1.43 | -0.14 | 0.57 | 0.10 |
| 2013 | 0.23 | 1.84 | -0.34 | 1.84 | -0.34 | 0.05 | -0.68 |
| 2014 | 0.76 | 1.89 | -0.64 | 1.89 | -0.64 | 0.14 | -0.50 |
| 2015 | 1.10 | 1.81 | -0.27 | 1.81 | -0.27 | 0.75 | 0.16 |
| 2016 | 0.24 | 1.54 | -0.28 | 1.54 | -0.28 | 1.44 | 0.80 |
| 2017 | 0.04 | 1.06 | -0.92 | 1.06 | -0.92 | -0.19 | -0.97 |
| 2018 | -0.87 | -1.03 | -3.08 | -1.03 | -3.08 | -1.27 | -1.96 |
| 2019 | 0.11 | -0.31 | -2.16 | -0.31 | -2.16 | -0.81 | -1.57 |
| 2020 | -0.31 | 1.16 | -0.03 | 1.16 | -0.03 | -0.84 | -1.38 |
| 2021 | 0.31 | -1.88 | -3.39 | -1.88 | -3.39 | 1.14 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 204% of the gross P&L (33% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.74% against 1.97%).
- Against the market: long side 1.80% a year (Sharpe 0.56), short side 0.19% (Sharpe 0.13; positive = its names lagged the market); long share 91%. Raw: long 9.62%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.19% | -0.10 | 0.30 |
| mid | 60% | 1.17% | 0.62 | 0.33 |
| high | 50% | 0.98% | 0.56 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.306% | 15.6% | 2328 |
| WVE@2015-11-11 | WVE | 0.198% | 10.1% | 449 |
| GIII@2004-01-02 | GIII | 0.159% | 8.1% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.150% | 7.6% | 442 |
| TLRY@2018-07-19 | TLRY | 0.148% | 7.5% | 405 |
| APYw@2018-04-27 |  | -0.139% | -7.0% | 112 |
| BBBY@2004-01-02 | BBBY | -0.123% | -6.2% | 2496 |
| PRGS@2004-01-02 | PRGS | 0.122% | 6.2% | 2517 |
| MW@2004-01-02 | TLRD | -0.120% | -6.1% | 1948 |
| QURE@2014-02-05 | QURE | -0.112% | -5.7% | 678 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01019 | 199.7% | 2.0361% | 10.4% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.02731 | 52.8% | 1.4417% | 7.3% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | 0.02934 | 48.3% | 1.4169% | 7.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01654 | 58.7% | 0.9702% | 4.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01138 | 84.4% | 0.9602% | 4.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01288 | -69.2% | -0.8907% | -4.5% |  |
| 2020-03-17 | RAD@2004-01-02 | RAD | 0.02818 | 29.2% | 0.8225% | 4.2% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | 0.02950 | 26.7% | 0.7874% | 4.0% |  |
| 2013-09-30 | EF@2004-01-02 | ACHN | 0.01195 | -58.3% | -0.6963% | -3.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01232 | 52.7% | 0.6491% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.13 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **3,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
