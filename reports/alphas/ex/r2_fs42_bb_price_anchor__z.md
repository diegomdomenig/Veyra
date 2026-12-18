# r2_fs42_bb_price_anchor__z

The main score with a winsorised z transform.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 15% / 12% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / -0.51% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.34 |
| residual Sharpe after momentum and reversal | 0.34 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.34 |
| rank IC x 100 | -0.05 | -0.06 |
| IC t-stat | -0.97 | -1.12 |
| P&L t-stat, gross, unsmoothed | 1.15 | 1.11 |
| Sharpe, gross, best-net half-life | 0.29 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.10 |
| best-net half-life | 2 | 2 |
| style R² | 0.39 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.34** | -0.44 | 0.43 | 0.36 |
| unsmoothed (h0) | 0.39 | 0.34 | -0.44 | 0.43 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.26 | -0.04 | -0.08 | 0.05 | 0.13 | -0.48 | -0.28 | -0.15 | -0.19 | 0.21 | 0.27 | 0.23 | 0.21 | -0.11 | 0.39 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.39 | -0.24% | 1.65% | 13.1% |
| 2 | 0.01 | 0.29 | 0.04% | 0.88% | 7.0% |
| 5 | -0.05 | 0.18 | -0.21% | 0.67% | 5.3% |
| 10 | -0.17 | 0.05 | -0.62% | 0.55% | 4.3% |
| 20 | -0.27 | -0.08 | -0.98% | 0.46% | 3.6% |
| 40 | -0.31 | -0.13 | -1.11% | 0.39% | 3.1% |
| 60 | -0.34 | -0.16 | -1.16% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.07 | -0.07 | -0.08 | -0.09 | -0.11 | -0.10 | -0.11 | -0.10 | -0.08 | -0.06 | -0.07 | -0.09 | -0.06 | -0.06 | -0.05 | -0.08 | -0.04 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.41 | 0.82 | 1.41 | 0.82 | 1.61 | 1.26 |
| 2013 | -0.19 | -0.41 | -1.16 | -0.41 | -1.16 | -0.62 | -1.07 |
| 2014 | 0.06 | -0.71 | -1.36 | -0.71 | -1.36 | -0.92 | -1.31 |
| 2015 | -0.18 | -0.64 | -1.12 | -0.64 | -1.12 | -0.87 | -1.16 |
| 2016 | 0.00 | 0.47 | -0.12 | 0.47 | -0.12 | 0.41 | 0.06 |
| 2017 | -0.00 | 0.17 | -0.38 | 0.17 | -0.38 | 0.19 | -0.14 |
| 2018 | -0.25 | -0.66 | -1.12 | -0.66 | -1.12 | -0.94 | -1.22 |
| 2019 | 0.02 | 1.27 | 0.74 | 1.27 | 0.74 | 1.31 | 0.99 |
| 2020 | 0.05 | 1.25 | 1.00 | 1.25 | 1.00 | 1.19 | 1.02 |
| 2021 | -0.01 | 0.53 | 0.09 | 0.53 | 0.09 | 0.43 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 91% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.65% against 1.65%).
- Against the market: long side 2.01% a year (Sharpe 0.61), short side -0.37% (Sharpe -0.13; positive = its names lagged the market); long share 123%. Raw: long 9.90%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.60% | -0.33 | 0.22 |
| mid | 34% | 0.57% | 0.27 | 0.31 |
| high | 102% | 1.68% | 0.54 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.287% | 17.4% | 104 |
| FLEX@2004-01-02 | FLEX | 0.198% | 12.0% | 1940 |
| QCOM@2004-01-02 | QCOM | 0.178% | 10.8% | 1493 |
| AAWW@2006-05-31 | AAWW | -0.167% | -10.1% | 1666 |
| VRTS@2009-01-02 | VRTS | -0.164% | -9.9% | 1526 |
| KLIC@2004-01-02 | KLIC | -0.160% | -9.7% | 1248 |
| QDEL@2004-01-02 | QDEL | 0.153% | 9.2% | 670 |
| MPCw@2011-06-23 | MPC | 0.149% | 9.0% | 1366 |
| MRC@2012-04-12 | MRC | -0.147% | -8.9% | 408 |
| VSI@2009-10-28 | VSI | -0.132% | -8.0% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01745 | 55.7% | 0.9714% | 5.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01675 | -51.4% | -0.8605% | -5.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.01390 | 59.8% | 0.8310% | 5.0% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.02940 | 27.0% | 0.7944% | 4.8% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01527 | 51.9% | 0.7922% | 4.8% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.02098 | 33.9% | 0.7122% | 4.3% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01767 | -35.2% | -0.6214% | -3.8% |  |
| 2012-02-23 | KMRT@2004-01-02 | SHLD | 0.03176 | 18.7% | 0.5928% | 3.6% |  |
| 2020-08-21 | CTR@2004-01-02 | CATO | 0.02717 | -21.5% | -0.5848% | -3.5% |  |
| 2017-11-21 | SIG@2004-11-16 | SIG | -0.01864 | -30.4% | 0.5665% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.05 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **57,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
