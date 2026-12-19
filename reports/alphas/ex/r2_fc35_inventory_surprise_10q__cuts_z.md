# r2_fc35_inventory_surprise_10q__cuts_z

Cuts only: -min(SUR(d), 0), 0 for the other eligible names (the other side of the inverted U); SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 40; winsorised z; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 423% / 18% / -234% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.97% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.25 |
| residual Sharpe after momentum and reversal | 0.09 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.32 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.48 | 0.35 |
| P&L t-stat, gross, unsmoothed | 0.31 | 0.84 |
| Sharpe, gross, best-net half-life | -0.13 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.09** | 0.09 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.10 | 0.09 | 0.09 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.03 | -0.01 | 0.01 | -0.04 | 0.14 | 0.03 | -0.05 | 0.10 | -0.06 | -0.07 | -0.01 | 0.02 | 0.09 | 0.06 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.10 | -2.04% | 2.04% | 16.2% |
| 2 | -0.69 | -0.02 | -1.62% | 1.33% | 10.6% |
| 5 | -0.58 | -0.02 | -1.25% | 0.96% | 7.6% |
| 10 | -0.51 | -0.06 | -1.02% | 0.65% | 5.2% |
| 20 | -0.47 | -0.10 | -0.90% | 0.47% | 3.7% |
| 40 | -0.43 | -0.11 | -0.83% | 0.37% | 2.9% |
| 60 | -0.43 | -0.13 | -0.84% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.01 | 0.00 | -0.02 | -0.02 | -0.03 | -0.03 | -0.05 | -0.04 | -0.06 | -0.06 | -0.07 | -0.07 | -0.04 | -0.05 | -0.05 | -0.05 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.41 | -0.38 | 0.41 | -0.38 | -1.03 | -1.28 |
| 2013 | -0.28 | -0.60 | -1.66 | -0.60 | -1.66 | -0.08 | -0.39 |
| 2014 | 0.25 | 1.53 | 0.48 | 1.53 | 0.48 | -0.50 | -0.88 |
| 2015 | 0.34 | 3.67 | 2.59 | 3.67 | 2.59 | 1.30 | 0.93 |
| 2016 | 0.07 | 0.47 | -0.57 | 0.47 | -0.57 | 1.52 | 1.17 |
| 2017 | -0.08 | -0.33 | -1.47 | -0.33 | -1.47 | -0.83 | -1.21 |
| 2018 | 0.03 | 0.31 | -0.69 | 0.31 | -0.69 | 0.86 | 0.55 |
| 2019 | -0.17 | -1.13 | -2.09 | -1.13 | -2.09 | -0.55 | -0.84 |
| 2020 | -0.10 | -1.84 | -2.57 | -1.84 | -2.57 | -1.61 | -1.87 |
| 2021 | 0.20 | -0.13 | -0.85 | -0.13 | -0.85 | 0.72 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 423% of the gross P&L (18% of the absolute contributions); top 10 names: -234%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.52% against 0.25%).
- Against the market: long side 0.21% a year (Sharpe 0.07), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 87%. Raw: long 7.74%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 352% | 0.88% | 0.58 | 0.29 |
| mid | -59% | -0.15% | -0.10 | 0.29 |
| high | -194% | -0.48% | -0.28 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.437% | -174.8% | 1397 |
| KSS@2004-01-02 | KSS | -0.209% | -83.8% | 1174 |
| HIBB@2004-01-02 | HIBB | 0.202% | 80.9% | 1413 |
| NAV@2004-01-02 |  | 0.143% | 57.2% | 1357 |
| FINL@2004-01-02 |  | -0.143% | -57.2% | 713 |
| LTD@2004-01-02 | LB | -0.140% | -56.0% | 1488 |
| HZO@2004-01-02 | HZO | 0.128% | 51.1% | 486 |
| SIG@2004-11-16 | SIG | -0.127% | -50.8% | 1458 |
| WGO@2004-01-02 | WGO | -0.114% | -45.8% | 1168 |
| CONN@2004-01-02 | CONN | 0.114% | 45.5% | 960 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01920 | 134.8% | -2.5890% | -103.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.03742 | 43.4% | 1.6261% | 65.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01665 | 92.7% | -1.5438% | -61.8% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.04090 | -36.4% | -1.4886% | -59.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01407 | 67.9% | -0.9552% | -38.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01584 | 51.1% | -0.8090% | -32.4% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01825 | -44.3% | 0.8081% | 32.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01309 | 57.4% | -0.7515% | -30.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01215 | -60.0% | 0.7288% | 29.2% |  |
| 2012-07-05 | KSS@2004-01-02 | KSS | -0.10639 | 6.3% | -0.6658% | -26.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **85,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
