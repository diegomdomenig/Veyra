# r2_ea19_streak_break__rel

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, ranked among the names with a live release (0 for releases without a break); held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.21 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.23 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 233% / 33% / 136% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.36 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.10 | 0.11 |
| residual Sharpe after momentum and reversal | 0.21 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.34 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 1.22 | 1.60 |
| P&L t-stat, gross, unsmoothed | -0.33 | 0.34 |
| Sharpe, gross, best-net half-life | 0.25 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.14 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.25 | **0.21** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | -0.10 | -0.12 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.07 | -0.01 | -0.02 | 0.00 | 0.07 | -0.01 | -0.07 | 0.05 | -0.02 | -0.00 | -0.06 | 0.02 | 0.01 | 0.03 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.10 | -2.59% | 2.08% | 16.5% |
| 2 | -0.76 | -0.19 | -2.00% | 1.28% | 10.1% |
| 5 | -0.64 | -0.19 | -1.54% | 0.86% | 6.8% |
| 10 | -0.32 | 0.05 | -0.75% | 0.63% | 5.0% |
| 20 | -0.08 | 0.25 | -0.18% | 0.50% | 4.0% |
| 40 | -0.11 | 0.19 | -0.23% | 0.41% | 3.2% |
| 60 | -0.24 | 0.05 | -0.49% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.16 | 0.17 | 0.14 | 0.15 | 0.21 | 0.27 | 0.31 | 0.28 | 0.26 | 0.24 | 0.23 | 0.16 | 0.19 | 0.23 | 0.24 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -5.92 | -0.40 | -0.48 | -0.39 | -0.50 | -0.40 | -0.48 |
| 2013 | 0.03 | 0.13 | -0.13 | 0.27 | -0.45 | 0.13 | -0.13 |
| 2014 | 0.43 | -0.44 | -0.88 | 0.67 | -0.28 | -0.44 | -0.88 |
| 2015 | -0.05 | -0.79 | -1.11 | 0.11 | -0.57 | -0.79 | -1.11 |
| 2016 | -0.16 | 0.42 | 0.05 | 0.36 | -0.46 | 0.42 | 0.05 |
| 2017 | 0.23 | -0.91 | -1.36 | -0.34 | -1.39 | -0.91 | -1.36 |
| 2018 | 0.55 | 0.71 | 0.38 | -0.73 | -1.63 | 0.71 | 0.38 |
| 2019 | 0.81 | -0.10 | -0.53 | 0.25 | -0.77 | -0.10 | -0.53 |
| 2020 | -0.47 | 0.80 | 0.47 | -1.62 | -2.39 | 0.80 | 0.47 |
| 2021 | 0.49 | 2.17 | 1.85 | 0.29 | -0.55 | 2.17 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.25

- Top 1% of name-days: 233% of the gross P&L (33% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.51% against 0.55%).
- Against the market: long side 0.63% a year (Sharpe 0.35), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 115%. Raw: long 7.81%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -118% | -0.65% | -0.43 | 0.29 |
| mid | 93% | 0.51% | 0.30 | 0.31 |
| high | 125% | 0.69% | 0.57 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.331% | 60.2% | 918 |
| TLRY@2018-07-19 | TLRY | 0.174% | 31.7% | 579 |
| BOBE@2004-01-02 |  | 0.151% | 27.6% | 1297 |
| X@2004-01-02 | X | 0.117% | 21.4% | 2283 |
| BCEI@2011-12-15 |  | -0.100% | -18.1% | 1519 |
| TSLA@2010-06-29 | TSLA | 0.096% | 17.5% | 2283 |
| GPAC@2015-10-29 | PRPL | -0.088% | -15.9% | 442 |
| OSUR@2004-01-02 | OSUR | -0.082% | -14.9% | 1223 |
| PXD@2004-01-02 | PXD | 0.074% | 13.5% | 2283 |
| URBN@2004-01-02 | URBN | 0.072% | 13.1% | 2283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-15 | BOBE@2004-01-02 | BOBE | 0.20813 | -5.0% | -1.0409% | -19.0% |  |
| 2013-01-02 | TITN@2007-12-06 | TITN | 0.22735 | 3.9% | 0.8928% | 16.3% |  |
| 2012-12-18 | TITN@2007-12-06 | TITN | 0.23894 | 3.5% | 0.8318% | 15.2% |  |
| 2013-02-19 | TITN@2007-12-06 | TITN | 0.19991 | -4.1% | -0.8097% | -14.8% |  |
| 2013-02-20 | TITN@2007-12-06 | TITN | 0.19695 | -4.1% | -0.7991% | -14.6% |  |
| 2013-02-04 | TITN@2007-12-06 | TITN | 0.20430 | -3.6% | -0.7401% | -13.5% |  |
| 2013-01-10 | TITN@2007-12-06 | TITN | 0.22283 | 3.2% | 0.7116% | 13.0% |  |
| 2013-04-10 | TITN@2007-12-06 | TITN | 0.04690 | -14.0% | -0.6584% | -12.0% |  |
| 2013-02-08 | TITN@2007-12-06 | TITN | 0.19840 | 3.2% | 0.6380% | 11.6% |  |
| 2013-04-15 | MLHR@2004-01-02 | MLHR | 0.10322 | -6.2% | -0.6372% | -11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -48% of the gross P&L (37% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.15% against -0.28%).
- Against the market: long side 0.83% a year (Sharpe 0.33), short side -1.11% (Sharpe -0.45; positive = its names lagged the market); long share -291%. Raw: long 8.00%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 443% | -1.25% | -0.62 | 0.29 |
| mid | -71% | 0.20% | 0.09 | 0.30 |
| high | -271% | 0.77% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.390% | -138.4% | 561 |
| MLHR@2004-01-02 | MLKN | -0.171% | 60.6% | 1462 |
| TLRY@2018-07-19 | TLRY | 0.150% | -53.3% | 372 |
| CONN@2004-01-02 | CONN | -0.144% | 51.0% | 1218 |
| SBNY@2004-03-23 | SBNY | 0.135% | -47.8% | 1475 |
| PI@2016-07-21 | PI | -0.134% | 47.5% | 702 |
| IOC@2004-09-08 | IOC | -0.131% | 46.5% | 606 |
| PAAS@2004-01-02 | PAAS | 0.129% | -45.7% | 1505 |
| MOV@2004-01-02 | MOV | 0.126% | -44.7% | 1483 |
| KPTI@2013-11-06 | KPTI | -0.125% | 44.3% | 1101 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-14 | PAAS@2004-01-02 | PAAS | 0.12167 | 9.9% | 1.2023% | -42.7% |  |
| 2013-04-15 | BOBE@2004-01-02 | BOBE | 0.23805 | -5.0% | -1.1905% | 42.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.02700 | 42.6% | -1.1500% | 40.8% |  |
| 2013-04-15 | MLHR@2004-01-02 | MLHR | 0.17205 | -6.2% | -1.0620% | 37.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01406 | 65.4% | -0.9197% | 32.6% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.05490 | -16.7% | 0.9179% | -32.6% |  |
| 2013-01-02 | TITN@2007-12-06 | TITN | 0.22884 | 3.9% | 0.8987% | -31.9% |  |
| 2012-12-18 | TITN@2007-12-06 | TITN | 0.23935 | 3.5% | 0.8332% | -29.6% |  |
| 2013-02-25 | BOBE@2004-01-02 | BOBE | 0.38005 | -2.2% | -0.8233% | 29.2% |  |
| 2021-10-18 | FCEL@2004-01-02 | FCEL | 0.04272 | 18.3% | 0.7803% | -27.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.04 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **49,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
