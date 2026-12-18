# r2_ps14_liq_matched_horizon_rev__slowh_z3

-Z_3 to t-1 only in the slower half (slow >= 1/2).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.95 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 11.5% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.25 | 1.10 |
| residual Sharpe after momentum and reversal | 1.02 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.10 |
| rank IC x 100 | 0.17 | 0.25 |
| IC t-stat | 1.92 | 2.21 |
| P&L t-stat, gross, unsmoothed | 3.29 | 3.07 |
| Sharpe, gross, best-net half-life | 0.65 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.25 | **1.02** | 0.00 | 0.52 | 0.62 |
| unsmoothed (h0) | 1.25 | 1.02 | 0.00 | 0.52 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | -0.12 | -0.12 | 0.09 | 0.12 | -0.62 | -0.36 | -0.27 | -0.25 | 0.32 | 0.36 | 0.31 | 0.27 | -0.20 | 0.64 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.95 | 1.25 | -7.20% | 9.99% | 79.3% |
| 2 | -1.16 | 1.14 | -3.00% | 5.73% | 45.5% |
| 5 | -0.56 | 1.04 | -1.46% | 3.94% | 31.3% |
| 10 | -0.19 | 1.01 | -0.48% | 2.85% | 22.6% |
| 20 | 0.01 | 0.88 | 0.02% | 2.03% | 16.1% |
| 40 | 0.03 | 0.65 | 0.08% | 1.44% | 11.5% |
| 60 | -0.00 | 0.51 | -0.01% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.09 | 0.01 | -0.05 | -0.00 | 0.04 | -0.06 | -0.06 | -0.06 | 0.06 | 0.13 | 0.09 | -0.03 | -0.01 | 0.00 | 0.09 | -0.00 | 0.01 | -0.09 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 3.71 | -4.28 | 3.71 | -4.28 | 1.68 | 0.76 |
| 2013 | 0.12 | 2.56 | -7.12 | 2.56 | -7.12 | 1.16 | -0.01 |
| 2014 | 0.17 | 0.19 | -6.83 | 0.19 | -6.83 | 0.68 | -0.36 |
| 2015 | 0.26 | 2.01 | -4.96 | 2.01 | -4.96 | -0.74 | -1.42 |
| 2016 | -0.17 | 0.10 | -5.99 | 0.10 | -5.99 | 1.47 | 0.49 |
| 2017 | 0.18 | 1.85 | -6.26 | 1.85 | -6.26 | 0.17 | -0.71 |
| 2018 | 0.16 | 0.94 | -5.22 | 0.94 | -5.22 | -0.31 | -1.01 |
| 2019 | 0.08 | 0.78 | -6.23 | 0.78 | -6.23 | 2.42 | 1.66 |
| 2020 | 0.46 | 2.16 | 0.42 | 2.16 | 0.42 | 0.46 | 0.17 |
| 2021 | -0.09 | 0.61 | -3.32 | 0.61 | -3.32 | 1.19 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.25

- Top 1% of name-days: 47% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.04% against 3.04%).
- Against the market: long side 1.72% a year (Sharpe 0.73), short side 1.33% (Sharpe 0.44; positive = its names lagged the market); long share 56%. Raw: long 9.60%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.07% | 0.87 | 0.39 |
| mid | 35% | 1.05% | 0.98 | 0.29 |
| high | 30% | 0.91% | 0.93 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | -0.040% | -1.3% | 1200 |
| COKE@2004-01-02 | COKE | -0.036% | -1.2% | 1799 |
| KAMNA@2004-01-02 | KAMN | 0.035% | 1.2% | 2453 |
| UHS@2004-01-02 | UHS | 0.035% | 1.1% | 1700 |
| AMG@2004-01-02 | AMG | 0.034% | 1.1% | 1907 |
| USM@2004-01-02 | USM | 0.034% | 1.1% | 2517 |
| SBCF@2004-01-02 | SBCF | 0.032% | 1.1% | 1161 |
| PBCT@2007-05-14 | PBCT | 0.031% | 1.0% | 2351 |
| HOLI@2008-08-01 | HOLI | 0.031% | 1.0% | 1717 |
| ROLL@2005-08-10 | ROLL | 0.031% | 1.0% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00191 | 92.6% | 0.1769% | 0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00203 | 71.5% | 0.1452% | 0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00185 | 62.9% | -0.1165% | -0.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00174 | 65.4% | 0.1136% | 0.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00319 | 33.8% | -0.1079% | -0.4% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00161 | 65.8% | 0.1060% | 0.3% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00126 | 82.0% | 0.1031% | 0.3% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00159 | -62.3% | -0.0988% | -0.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00191 | 47.2% | -0.0901% | -0.3% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00214 | 42.1% | -0.0899% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.18 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **12,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
