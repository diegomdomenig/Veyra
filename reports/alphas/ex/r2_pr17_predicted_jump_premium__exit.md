# r2_pr17_predicted_jump_premium__exit

Main score, 0 once the event looks done (recent event or a gap at t).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 203% / 33% / 22% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.61 | 0.51 |
| residual Sharpe after momentum and reversal | 0.69 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.48 |
| rank IC x 100 | 0.24 | 0.03 |
| IC t-stat | 1.45 | 0.20 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.57 |
| Sharpe, gross, best-net half-life | -0.10 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.69** | 0.01 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.61 | 0.69 | 0.01 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.09 | 0.09 | -0.06 | 0.07 | -0.02 | -0.02 | -0.09 | 0.06 | 0.02 | 0.03 | 0.14 | 0.07 | -0.04 | 0.06 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.61 | -3.42% | 4.96% | 39.4% |
| 2 | -1.00 | 0.22 | -2.49% | 2.80% | 22.2% |
| 5 | -1.07 | -0.01 | -2.15% | 1.88% | 14.9% |
| 10 | -1.18 | -0.20 | -1.87% | 1.30% | 10.3% |
| 20 | -1.10 | -0.21 | -1.43% | 0.90% | 7.2% |
| 40 | -0.86 | -0.13 | -1.04% | 0.64% | 5.1% |
| 60 | -0.76 | -0.10 | -0.92% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.13 | 0.04 | 0.02 | 0.05 | 0.03 | -0.05 | -0.21 | -0.14 | -0.14 | -0.10 | -0.16 | -0.12 | -0.06 | -0.04 | 0.13 | -0.00 | -0.01 | 0.03 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.74 | -1.34 | 0.74 | -1.34 | -0.17 | -0.82 |
| 2013 | 0.17 | 1.69 | -0.50 | 1.69 | -0.50 | 0.07 | -0.66 |
| 2014 | 0.77 | 2.19 | -0.38 | 2.19 | -0.38 | 0.21 | -0.47 |
| 2015 | 1.05 | 1.15 | -0.82 | 1.15 | -0.82 | 0.64 | 0.04 |
| 2016 | 0.31 | 1.80 | -0.00 | 1.80 | -0.00 | 1.45 | 0.81 |
| 2017 | 0.15 | 1.02 | -0.96 | 1.02 | -0.96 | -0.84 | -1.61 |
| 2018 | -0.80 | -0.58 | -2.67 | -0.58 | -2.67 | -1.46 | -2.18 |
| 2019 | 0.27 | -0.37 | -2.21 | -0.37 | -2.21 | -0.82 | -1.60 |
| 2020 | -0.23 | 1.32 | 0.12 | 1.32 | 0.12 | -0.89 | -1.43 |
| 2021 | 0.41 | -1.87 | -3.38 | -1.87 | -3.38 | 0.61 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: 203% of the gross P&L (33% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.73% against 1.79%).
- Against the market: long side 1.37% a year (Sharpe 0.43), short side 0.45% (Sharpe 0.32; positive = its names lagged the market); long share 75%. Raw: long 9.21%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.40% | -0.21 | 0.31 |
| mid | 64% | 1.14% | 0.64 | 0.33 |
| high | 59% | 1.05% | 0.62 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WVE@2015-11-11 | WVE | 0.221% | 12.4% | 449 |
| GIII@2004-01-02 | GIII | 0.162% | 9.0% | 2517 |
| APYw@2018-04-27 |  | -0.154% | -8.6% | 112 |
| TLRY@2018-07-19 | TLRY | 0.150% | 8.4% | 405 |
| PLUG@2004-01-02 | PLUG | 0.139% | 7.7% | 379 |
| PRGS@2004-01-02 | PRGS | 0.123% | 6.9% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.121% | -6.8% | 2496 |
| QURE@2014-02-05 | QURE | -0.118% | -6.6% | 861 |
| MW@2004-01-02 | TLRD | -0.110% | -6.1% | 1948 |
| DERM@2014-10-03 |  | 0.102% | 5.7% | 572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.03232 | 52.8% | 1.7062% | 9.5% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | 0.02935 | 48.3% | 1.4174% | 7.9% |  |
| 2015-08-25 | DAKT@2004-01-02 | DAKT | 0.05023 | -20.3% | -1.0181% | -5.7% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01653 | 58.7% | 0.9694% | 5.4% |  |
| 2020-03-17 | RAD@2004-01-02 | RAD | 0.03245 | 29.2% | 0.9472% | 5.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01113 | 84.4% | 0.9388% | 5.2% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01258 | -69.2% | -0.8701% | -4.9% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | 0.02952 | 26.7% | 0.7877% | 4.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01314 | -58.3% | -0.7662% | -4.3% |  |
| 2020-03-17 | ATU@2004-01-02 | EPAC | 0.03489 | 19.0% | 0.6626% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.20 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **7,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
