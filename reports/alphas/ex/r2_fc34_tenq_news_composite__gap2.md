# r2_fc34_tenq_news_composite__gap2

The main where the 10-Q came 2 or more business days after the release; other names neutral; no position on sessions with fewer than 50 live names (FC34 f).

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 17% / 64% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.54 |
| residual Sharpe after momentum and reversal | 0.58 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.56 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 3.72 | 3.72 |
| P&L t-stat, gross, unsmoothed | 1.94 | 1.82 |
| Sharpe, gross, best-net half-life | 0.34 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.04 |
| best-net half-life | 60 | 40 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.58** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.58 | 0.58 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.08 | 0.03 | -0.02 | -0.03 | 0.03 | 0.07 | -0.13 | 0.03 | 0.05 | 0.03 | 0.07 | 0.06 | 0.01 | 0.04 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.58 | -1.68% | 2.92% | 23.2% |
| 2 | -0.59 | 0.34 | -1.36% | 1.93% | 15.3% |
| 5 | -0.78 | 0.10 | -1.47% | 1.42% | 11.3% |
| 10 | -0.38 | 0.27 | -0.62% | 0.81% | 6.4% |
| 20 | -0.13 | 0.39 | -0.20% | 0.54% | 4.3% |
| 40 | -0.08 | 0.37 | -0.12% | 0.41% | 3.3% |
| 60 | -0.07 | 0.34 | -0.11% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.08 | 0.12 | 0.07 | 0.10 | 0.08 | 0.04 | 0.09 | 0.10 | 0.06 | 0.07 | 0.07 | 0.05 | 0.07 | 0.06 | 0.02 | 0.05 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.57 | -1.71 | -0.57 | -1.71 | 1.79 | 1.44 |
| 2013 | 0.19 | 0.40 | -1.16 | 0.40 | -1.16 | -0.16 | -0.69 |
| 2014 | 0.17 | 0.67 | -0.96 | 0.67 | -0.96 | 1.15 | 0.65 |
| 2015 | 0.18 | 0.08 | -1.42 | 0.08 | -1.42 | 1.39 | 0.90 |
| 2016 | 0.12 | 0.22 | -1.23 | 0.22 | -1.23 | 1.01 | 0.53 |
| 2017 | 0.41 | 1.43 | -0.02 | 1.43 | -0.02 | 0.65 | 0.23 |
| 2018 | 0.28 | -0.62 | -2.10 | -0.62 | -2.10 | 0.08 | -0.32 |
| 2019 | 0.18 | 2.38 | 0.94 | 2.38 | 0.94 | -0.21 | -0.63 |
| 2020 | -0.01 | 0.41 | -0.38 | 0.41 | -0.38 | -1.82 | -2.15 |
| 2021 | 0.13 | 1.33 | 0.27 | 1.33 | 0.27 | 0.72 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 34% of the gross P&L (17% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.48% against 1.44%).
- Against the market: long side 0.81% a year (Sharpe 0.32), short side 0.61% (Sharpe 0.25; positive = its names lagged the market); long share 57%. Raw: long 6.68%, short -5.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.22% | 0.76 | 0.21 |
| mid | -28% | -0.40% | -0.24 | 0.24 |
| high | 43% | 0.62% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | 0.207% | 14.4% | 641 |
| EXPR@2010-05-13 | EXPR | -0.196% | -13.6% | 428 |
| BLI@2004-01-02 | BIG | 0.191% | 13.3% | 550 |
| RSC@2004-01-02 | REX | -0.186% | -12.9% | 465 |
| HIBB@2004-01-02 | HIBB | 0.180% | 12.5% | 636 |
| HQY@2014-07-31 | HQY | 0.159% | 11.1% | 341 |
| VEEV@2013-10-16 | VEEV | 0.156% | 10.8% | 465 |
| FD@2004-01-02 | M | 0.139% | 9.7% | 708 |
| ENTA@2013-03-21 | ENTA | 0.137% | 9.5% | 435 |
| JCP@2004-01-02 | JCP | 0.131% | 9.1% | 373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.05967 | 16.4% | -0.9798% | -6.8% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.03203 | 24.5% | 0.7840% | 5.5% |  |
| 2020-04-29 | SLB@2004-01-02 | SLB | 0.05967 | 12.7% | 0.7574% | 5.3% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.02659 | 27.1% | 0.7204% | 5.0% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01408 | 45.4% | -0.6387% | -4.4% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.07478 | 8.4% | -0.6286% | -4.4% |  |
| 2020-05-01 | CLB@2004-01-02 | CLB | -0.05827 | -10.7% | 0.6240% | 4.3% |  |
| 2019-01-04 | GME@2004-01-02 | GME | 0.03360 | 17.5% | 0.5880% | 4.1% |  |
| 2012-11-05 | BMRN@2004-01-02 | BMRN | 0.01722 | 31.2% | 0.5366% | 3.7% |  |
| 2020-04-24 | HIBB@2004-01-02 | HIBB | 0.05781 | 9.1% | 0.5244% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.00 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **82,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
