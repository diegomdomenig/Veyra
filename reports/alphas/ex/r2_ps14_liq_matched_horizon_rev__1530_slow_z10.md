# r2_ps14_liq_matched_horizon_rev__1530_slow_z10

-Z_10 ending at 15:30 only in the slowest third of slow (sharp test at 15:30).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.32% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.70 |
| residual Sharpe after momentum and reversal | 0.41 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.70 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.65 | 1.61 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.90 |
| Sharpe, gross, best-net half-life | 0.76 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.27 |
| best-net half-life | 20 | 40 |
| style R² | 0.50 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.41** | -0.01 | 0.54 | 0.56 |
| unsmoothed (h0) | 0.85 | 0.41 | -0.01 | 0.54 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.28 | -0.09 | -0.15 | 0.10 | 0.18 | -0.44 | -0.42 | -0.15 | -0.26 | 0.23 | 0.30 | 0.24 | 0.24 | -0.12 | 0.50 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.85 | -3.91% | 5.94% | 47.2% |
| 2 | -0.50 | 0.78 | -1.24% | 2.90% | 23.0% |
| 5 | -0.21 | 0.79 | -0.48% | 2.06% | 16.4% |
| 10 | 0.03 | 0.82 | 0.08% | 1.54% | 12.3% |
| 20 | 0.15 | 0.76 | 0.35% | 1.13% | 8.9% |
| 40 | 0.13 | 0.59 | 0.30% | 0.82% | 6.5% |
| 60 | 0.07 | 0.46 | 0.18% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.03 | 0.03 | 0.01 | 0.02 | -0.01 | -0.02 | 0.03 | 0.03 | 0.09 | 0.06 | 0.06 | -0.04 | -0.09 | -0.01 | 0.02 | 0.01 | -0.02 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.12 | -4.50 | 0.12 | -4.50 | 2.20 | 1.29 |
| 2013 | 0.26 | 2.17 | -3.44 | 2.17 | -3.44 | 1.75 | 0.67 |
| 2014 | 0.08 | 0.37 | -3.58 | 0.37 | -3.58 | 0.89 | -0.09 |
| 2015 | 0.09 | 1.07 | -3.23 | 1.07 | -3.23 | -1.05 | -1.80 |
| 2016 | 0.15 | 0.49 | -2.83 | 0.49 | -2.83 | 2.17 | 1.21 |
| 2017 | 0.30 | 1.30 | -3.34 | 1.30 | -3.34 | 0.53 | -0.39 |
| 2018 | 0.19 | 1.21 | -2.39 | 1.21 | -2.39 | -0.01 | -0.78 |
| 2019 | 0.18 | 0.95 | -2.71 | 0.95 | -2.71 | 1.74 | 0.95 |
| 2020 | 0.28 | 1.88 | 0.92 | 1.88 | 0.92 | 0.47 | 0.19 |
| 2021 | -0.17 | -0.39 | -2.71 | -0.39 | -2.71 | 1.26 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.27% against 2.28%).
- Against the market: long side 1.31% a year (Sharpe 0.46), short side 0.97% (Sharpe 0.26; positive = its names lagged the market); long share 57%. Raw: long 9.19%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.89% | 0.69 | 0.40 |
| mid | 27% | 0.63% | 0.56 | 0.28 |
| high | 34% | 0.77% | 0.69 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USM@2004-01-02 | USM | 0.065% | 2.8% | 1833 |
| MSA@2004-01-02 | MSA | 0.045% | 2.0% | 2142 |
| PFS@2004-01-02 | PFS | -0.045% | -2.0% | 2509 |
| CPK@2004-01-02 | CPK | 0.042% | 1.9% | 1380 |
| JOE@2004-01-02 | JOE | -0.039% | -1.7% | 1699 |
| OTEX@2004-01-02 | OTEX | 0.038% | 1.7% | 1851 |
| IP@2004-01-02 | IP | 0.037% | 1.6% | 1567 |
| ACGL@2004-01-02 | ACGL | -0.037% | -1.6% | 2517 |
| SPSC@2010-04-22 | SPSC | -0.037% | -1.6% | 555 |
| WAL@2005-06-30 | WAL | -0.037% | -1.6% | 2076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00378 | 71.5% | 0.2702% | 1.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00306 | 69.6% | 0.2130% | 0.9% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.00368 | -42.6% | 0.1567% | 0.7% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00395 | 36.0% | -0.1422% | -0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00348 | -38.6% | 0.1346% | 0.6% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00346 | 38.8% | 0.1344% | 0.6% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00303 | -42.9% | -0.1301% | -0.6% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00267 | 47.2% | -0.1262% | -0.6% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00619 | -20.3% | 0.1256% | 0.6% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00369 | 33.8% | -0.1247% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.08 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **11,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
