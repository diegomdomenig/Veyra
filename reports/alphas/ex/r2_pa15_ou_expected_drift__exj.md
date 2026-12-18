# r2_pa15_ou_expected_drift__exj

PA15, no position for 5 sessions after a JUMP day (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.60 / 1.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.49 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.70 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.21 |
| residual Sharpe after momentum and reversal | 1.27 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.60 | 1.29 |
| rank IC x 100 | 0.24 | 0.23 |
| IC t-stat | 3.49 | 3.23 |
| P&L t-stat, gross, unsmoothed | 3.52 | 3.05 |
| Sharpe, gross, best-net half-life | 1.03 | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.41 |
| best-net half-life | 40 | 60 |
| style R² | 0.14 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.27** | 0.04 | 0.25 | 0.40 |
| unsmoothed (h0) | 1.51 | 1.27 | 0.04 | 0.25 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.16 | 0.07 | -0.06 | 0.02 | 0.24 | -0.04 | -0.22 | 0.10 | -0.23 | 0.01 | 0.02 | 0.02 | -0.04 | 0.03 | 0.14 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 1.51 | -2.58% | 4.65% | 36.9% |
| 2 | -0.31 | 1.35 | -0.44% | 2.10% | 16.7% |
| 5 | 0.01 | 1.26 | 0.02% | 1.42% | 11.3% |
| 10 | 0.20 | 1.22 | 0.26% | 1.09% | 8.6% |
| 20 | 0.30 | 1.15 | 0.39% | 0.85% | 6.7% |
| 40 | 0.32 | 1.03 | 0.42% | 0.67% | 5.3% |
| 60 | 0.30 | 0.95 | 0.39% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.23 | 0.21 | 0.21 | 0.21 | 0.19 | 0.15 | 0.16 | 0.15 | 0.14 | 0.10 | 0.07 | 0.06 | 0.06 | 0.08 | 0.08 | 0.06 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 4.16 | -0.98 | 4.16 | -0.98 | 2.86 | 1.95 |
| 2013 | 0.13 | 1.65 | -4.07 | 1.65 | -4.07 | 0.77 | -0.35 |
| 2014 | 0.29 | 1.74 | -2.96 | 1.74 | -2.96 | 2.15 | 1.19 |
| 2015 | 0.38 | 2.14 | -2.55 | 2.14 | -2.55 | -0.06 | -0.90 |
| 2016 | 0.29 | 0.41 | -3.82 | 0.41 | -3.82 | 1.20 | 0.39 |
| 2017 | 0.02 | -0.56 | -5.21 | -0.56 | -5.21 | 0.04 | -0.90 |
| 2018 | 0.08 | 1.35 | -3.16 | 1.35 | -3.16 | 0.58 | -0.34 |
| 2019 | 0.08 | 0.62 | -3.09 | 0.62 | -3.09 | 0.36 | -0.41 |
| 2020 | 0.13 | 2.23 | 0.69 | 2.23 | 0.69 | 0.94 | 0.55 |
| 2021 | 0.49 | 2.42 | -0.52 | 2.42 | -0.52 | 2.31 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.60 (return a year 2.42% against 2.31%).
- Against the market: long side 0.98% a year (Sharpe 1.16), short side 1.34% (Sharpe 1.55; positive = its names lagged the market); long share 42%. Raw: long 8.86%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.50% | 0.64 | 0.33 |
| mid | 48% | 1.11% | 1.31 | 0.33 |
| high | 31% | 0.71% | 0.99 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOH@2004-01-02 | MOH | 0.033% | 1.4% | 2324 |
| CAKE@2004-01-02 | CAKE | 0.031% | 1.3% | 2394 |
| LE@2014-04-07 | LE | 0.030% | 1.3% | 1485 |
| BLUE@2013-06-19 | BLUE | -0.027% | -1.2% | 1685 |
| MSTR@2004-01-02 | MSTR | 0.025% | 1.1% | 2287 |
| TEX@2004-01-02 | TEX | 0.024% | 1.0% | 2406 |
| FARO@2004-01-02 | FARO | 0.024% | 1.0% | 2347 |
| OFG@2004-01-02 | OFG | -0.023% | -1.0% | 2334 |
| CHRS@2014-11-06 | CHRS | 0.023% | 1.0% | 1319 |
| CLB@2004-01-02 | CLB | -0.023% | -1.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1616% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00109 | 130.4% | -0.1421% | -0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00189 | 66.2% | -0.1249% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00112 | 109.7% | -0.1231% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00107 | 112.4% | 0.1208% | 0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1135% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1118% | -0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00123 | 88.3% | 0.1086% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00131 | 81.1% | -0.1062% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00091 | 112.2% | -0.1022% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.36 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **28,940**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
