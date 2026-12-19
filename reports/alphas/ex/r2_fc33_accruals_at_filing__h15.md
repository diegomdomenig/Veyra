# r2_fc33_accruals_at_filing__h15

The main held 15 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 24% / 12% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 4.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.87 |
| residual Sharpe after momentum and reversal | 1.01 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.86 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 4.41 | 4.60 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.80 |
| Sharpe, gross, best-net half-life | 0.63 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **1.01** | -0.05 | 0.02 | 0.01 |
| unsmoothed (h0) | 1.00 | 1.01 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.11 | 0.01 | -0.02 | -0.09 | -0.14 | 0.00 | -0.17 | -0.03 | 0.12 | 0.12 | 0.07 | 0.09 | -0.14 | 0.07 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 1.00 | -1.62% | 4.21% | 33.4% |
| 2 | -0.56 | 0.55 | -1.31% | 2.38% | 18.9% |
| 5 | -0.45 | 0.43 | -0.87% | 1.44% | 11.5% |
| 10 | -0.23 | 0.59 | -0.32% | 0.87% | 6.9% |
| 20 | 0.01 | 0.66 | 0.01% | 0.60% | 4.8% |
| 40 | 0.12 | 0.66 | 0.17% | 0.49% | 3.9% |
| 60 | 0.15 | 0.63 | 0.22% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.15 | 0.09 | 0.07 | 0.08 | 0.07 | 0.06 | 0.12 | 0.11 | 0.08 | 0.05 | 0.07 | 0.08 | 0.10 | 0.13 | 0.11 | 0.07 | 0.07 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.83 | -0.93 | 0.83 | -0.93 | 0.97 | 0.50 |
| 2013 | 0.35 | 2.55 | 0.28 | 2.55 | 0.28 | 1.05 | 0.34 |
| 2014 | 0.19 | 0.73 | -1.05 | 0.73 | -1.05 | -0.56 | -1.07 |
| 2015 | 0.11 | -0.35 | -2.12 | -0.35 | -2.12 | -0.17 | -0.71 |
| 2016 | 0.51 | 1.95 | 0.41 | 1.95 | 0.41 | 2.38 | 1.84 |
| 2017 | 0.41 | 2.70 | 0.96 | 2.70 | 0.96 | 1.14 | 0.66 |
| 2018 | 0.41 | 1.76 | 0.11 | 1.76 | 0.11 | 2.48 | 1.97 |
| 2019 | 0.04 | 0.34 | -1.46 | 0.34 | -1.46 | 1.97 | 1.42 |
| 2020 | -0.08 | 0.00 | -1.12 | 0.00 | -1.12 | -2.04 | -2.41 |
| 2021 | 0.19 | 0.65 | -0.66 | 0.65 | -0.66 | 1.01 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 38% of the gross P&L (24% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 2.74% against 2.82%).
- Against the market: long side 0.93% a year (Sharpe 0.31), short side 1.86% (Sharpe 0.64; positive = its names lagged the market); long share 33%. Raw: long 6.87%, short -4.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.72% | 0.89 | 0.26 |
| mid | 18% | 0.50% | 0.26 | 0.27 |
| high | 21% | 0.59% | 0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | 0.215% | 7.6% | 397 |
| CTRN@2005-05-18 | CTRN | 0.211% | 7.5% | 402 |
| KBH@2004-01-02 | KBH | -0.176% | -6.3% | 439 |
| FRAN@2011-07-22 | FRAN | -0.172% | -6.1% | 315 |
| PLCE@2004-01-02 | PLCE | -0.167% | -5.9% | 571 |
| PAY@2005-04-29 | PAY | 0.152% | 5.4% | 315 |
| PDCO@2004-01-02 | PDCO | 0.151% | 5.4% | 480 |
| SIG@2004-11-16 | SIG | -0.140% | -5.0% | 565 |
| LEN@2004-01-02 | LEN | 0.136% | 4.8% | 417 |
| AIR@2004-01-02 | AIR | 0.127% | 4.5% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-22 | LTD@2004-01-02 | LB | 0.05977 | -15.5% | -0.9268% | -3.3% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01194 | 71.9% | 0.8586% | 3.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00972 | 81.1% | 0.7882% | 2.8% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02034 | 38.4% | 0.7807% | 2.8% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02758 | 27.1% | 0.7471% | 2.7% |  |
| 2020-04-23 | DDS@2004-01-02 | DDS | 0.04745 | 14.0% | 0.6622% | 2.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.01259 | 50.7% | -0.6380% | -2.3% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.02438 | 25.3% | -0.6171% | -2.2% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.02177 | 27.9% | 0.6070% | 2.2% |  |
| 2020-04-22 | DDS@2004-01-02 | DDS | 0.04508 | -12.7% | -0.5705% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.08 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **81,321**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
