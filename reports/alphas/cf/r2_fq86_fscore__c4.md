# r2_fq86_fscore__c4

Control (one check alone): CFO > NI.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -127% / 12% / 40% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | -0.0031 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 1.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.70 |
| residual Sharpe after momentum and reversal | 0.50 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.60 |
| rank IC x 100 | -0.23 | -0.05 |
| IC t-stat | -1.26 | -0.33 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.92 |
| Sharpe, gross, best-net half-life | 0.50 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.35 |
| best-net half-life | 0 | 60 |
| style R² | 0.17 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.50** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.50 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | 0.00 | 0.16 | 0.04 | 0.09 | -0.05 | 0.03 | 0.03 | -0.26 | -0.04 | -0.13 | -0.12 | -0.22 | -0.13 | -0.08 | 0.17 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.50 | 0.17% | 0.42% | 3.3% |
| 2 | 0.03 | 0.40 | 0.04% | 0.38% | 3.0% |
| 5 | 0.02 | 0.39 | 0.03% | 0.36% | 2.9% |
| 10 | 0.06 | 0.42 | 0.09% | 0.35% | 2.8% |
| 20 | 0.05 | 0.40 | 0.09% | 0.34% | 2.7% |
| 40 | 0.04 | 0.36 | 0.06% | 0.33% | 2.6% |
| 60 | 0.05 | 0.36 | 0.08% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.23 | -0.21 | -0.20 | -0.23 | -0.24 | -0.24 | -0.28 | -0.31 | -0.31 | -0.32 | -0.30 | -0.29 | -0.28 | -0.27 | -0.27 | -0.26 | -0.28 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | 0.53 | 0.15 | 0.53 | 0.15 | 0.53 | 0.15 |
| 2023 | -0.36 | 0.47 | 0.03 | 0.47 | 0.03 | 0.47 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -127% of the gross P&L (12% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.61% against 0.83%).
- Against the market: long side -0.38% a year (Sharpe -0.29), short side 1.25% (Sharpe 0.67; positive = its names lagged the market); long share -44%. Raw: long 0.51%, short 0.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.29% | -0.27 | 0.35 |
| mid | 26% | 0.22% | 0.22 | 0.34 |
| high | 108% | 0.91% | 1.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.340% | 40.7% | 481 |
| IMGN@2004-01-02 | IMGN | -0.239% | -28.6% | 210 |
| EGRX@2014-02-12 | EGRX | 0.155% | 18.6% | 501 |
| TGTX@2013-05-30 | TGTX | -0.151% | -18.1% | 416 |
| JWS@2020-07-06 | CANO | 0.126% | 15.1% | 103 |
| ARVN@2018-09-27 | ARVN | -0.111% | -13.3% | 501 |
| ADTN@2004-01-02 | ADTN | 0.110% | 13.2% | 501 |
| OGN@2021-06-03 | OGN | 0.107% | 12.8% | 397 |
| SCSS@2004-01-02 | SNBR | -0.107% | -12.8% | 501 |
| APPY@2007-08-28 | RIOT | 0.102% | 12.2% | 234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00175 | 135.8% | -0.2374% | -14.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00235 | 82.8% | -0.1943% | -11.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00185 | 79.2% | -0.1469% | -8.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00052 | 268.1% | 0.1393% | 8.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00048 | 259.7% | 0.1246% | 7.5% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00222 | 51.2% | -0.1137% | -6.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00079 | 124.8% | 0.0987% | 5.9% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00170 | -56.7% | 0.0962% | 5.8% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | -0.00227 | -40.5% | 0.0921% | 5.5% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00157 | 57.7% | -0.0905% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.13 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **6,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
