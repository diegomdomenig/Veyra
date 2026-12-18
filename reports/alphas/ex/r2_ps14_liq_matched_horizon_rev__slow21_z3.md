# r2_ps14_liq_matched_horizon_rev__slow21_z3

-Z_3 to t-1 only in the slowest third of slow built on 21-session turnover and volatility.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.63 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.31 | 1.10 |
| residual Sharpe after momentum and reversal | 1.08 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.09 |
| rank IC x 100 | 0.16 | 0.19 |
| IC t-stat | 2.34 | 2.25 |
| P&L t-stat, gross, unsmoothed | 3.48 | 3.06 |
| Sharpe, gross, best-net half-life | 0.56 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.31 | **1.08** | 0.00 | 0.43 | 0.55 |
| unsmoothed (h0) | 1.31 | 1.08 | 0.00 | 0.43 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.24 | -0.13 | -0.11 | 0.09 | 0.11 | -0.64 | -0.29 | -0.29 | -0.23 | 0.31 | 0.35 | 0.29 | 0.28 | -0.22 | 0.60 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.63 | 1.31 | -7.93% | 10.54% | 83.6% |
| 2 | -1.66 | 1.06 | -3.70% | 5.81% | 46.1% |
| 5 | -0.92 | 0.95 | -2.02% | 3.85% | 30.5% |
| 10 | -0.44 | 0.93 | -0.94% | 2.70% | 21.4% |
| 20 | -0.14 | 0.85 | -0.30% | 1.86% | 14.8% |
| 40 | -0.04 | 0.67 | -0.08% | 1.31% | 10.4% |
| 60 | -0.03 | 0.56 | -0.08% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.03 | -0.01 | -0.08 | -0.03 | 0.04 | -0.03 | -0.03 | -0.05 | 0.06 | 0.10 | 0.07 | -0.04 | 0.06 | 0.05 | 0.07 | 0.01 | -0.00 | -0.10 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 3.58 | -5.40 | 3.58 | -5.40 | 2.34 | 1.42 |
| 2013 | 0.28 | 4.10 | -6.12 | 4.10 | -6.12 | 1.96 | 0.85 |
| 2014 | 0.28 | 0.79 | -7.13 | 0.79 | -7.13 | 2.04 | 0.97 |
| 2015 | 0.18 | 1.81 | -5.67 | 1.81 | -5.67 | -1.19 | -1.84 |
| 2016 | -0.06 | 0.39 | -6.13 | 0.39 | -6.13 | 1.85 | 0.94 |
| 2017 | 0.18 | 1.28 | -7.36 | 1.28 | -7.36 | 0.16 | -0.70 |
| 2018 | 0.10 | 0.42 | -6.02 | 0.42 | -6.02 | -0.69 | -1.37 |
| 2019 | 0.10 | 1.36 | -6.55 | 1.36 | -6.55 | 2.43 | 1.71 |
| 2020 | 0.23 | 2.17 | 0.05 | 2.17 | 0.05 | -0.05 | -0.33 |
| 2021 | -0.09 | 0.11 | -4.65 | 0.11 | -4.65 | 0.22 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.31

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 2.85% against 2.86%).
- Against the market: long side 1.85% a year (Sharpe 0.66), short side 1.01% (Sharpe 0.30; positive = its names lagged the market); long share 65%. Raw: long 9.73%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.25% | 0.95 | 0.41 |
| mid | 24% | 0.70% | 0.66 | 0.28 |
| high | 32% | 0.91% | 0.97 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.058% | 2.0% | 1930 |
| ROLL@2005-08-10 | ROLL | 0.052% | 1.8% | 2051 |
| ITT@2004-01-02 | ITT | 0.044% | 1.5% | 1476 |
| SBCF@2004-01-02 | SBCF | 0.041% | 1.4% | 1038 |
| MORN@2005-05-03 | MORN | -0.040% | -1.4% | 2384 |
| BLX@2004-01-02 | BLX | 0.039% | 1.4% | 1876 |
| LEN@2004-01-02 | LEN | 0.038% | 1.3% | 566 |
| OTTR@2004-01-02 | OTTR | 0.037% | 1.3% | 2453 |
| GMED@2012-08-03 | GMED | -0.037% | -1.3% | 882 |
| SC@2014-01-23 | SC | 0.036% | 1.3% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00314 | 92.6% | 0.2911% | 1.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00333 | 62.9% | -0.2093% | -0.7% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00272 | 65.8% | 0.1787% | 0.6% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | -0.00423 | 38.6% | -0.1630% | -0.6% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00210 | 71.5% | 0.1501% | 0.5% |  |
| 2017-03-16 | MCRB@2015-06-26 | MCRB | 0.00368 | 37.1% | 0.1365% | 0.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00351 | -38.6% | 0.1354% | 0.5% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00308 | 42.1% | -0.1296% | -0.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00271 | 47.2% | -0.1279% | -0.4% |  |
| 2019-08-07 | XNCR@2013-12-03 | XNCR | -0.00582 | -20.0% | 0.1165% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **12,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
