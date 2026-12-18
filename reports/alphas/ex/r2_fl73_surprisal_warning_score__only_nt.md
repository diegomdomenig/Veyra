# r2_fl73_surprisal_warning_score__only_nt

FL73 single component nt: minus the sum over the firm's NT 10-K / NT 10-Q events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -338% / 25% / -74% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.42 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.48 | 0.41 |
| residual Sharpe after momentum and reversal | 0.38 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.38 |
| rank IC x 100 | -0.22 | 0.47 |
| IC t-stat | -1.34 | 4.07 |
| P&L t-stat, gross, unsmoothed | 1.54 | 1.30 |
| Sharpe, gross, best-net half-life | 0.47 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.21 |
| best-net half-life | 5 | 10 |
| style R² | 0.08 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.38** | 0.10 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.48 | 0.38 | 0.10 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.04 | 0.04 | -0.04 | -0.01 | 0.23 | 0.02 | 0.17 | 0.04 | -0.11 | -0.16 | -0.11 | -0.17 | 0.07 | 0.08 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.48 | 0.34% | 0.31% | 2.5% |
| 2 | 0.18 | 0.47 | 0.34% | 0.29% | 2.3% |
| 5 | 0.18 | 0.47 | 0.35% | 0.28% | 2.2% |
| 10 | 0.18 | 0.46 | 0.34% | 0.28% | 2.2% |
| 20 | 0.16 | 0.44 | 0.31% | 0.27% | 2.2% |
| 40 | 0.13 | 0.41 | 0.24% | 0.27% | 2.1% |
| 60 | 0.10 | 0.38 | 0.18% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.23 | -0.22 | -0.23 | -0.24 | -0.24 | -0.23 | -0.22 | -0.23 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | -1.07 | -1.38 | -1.07 | -1.38 | -1.21 | -1.49 |
| 2013 | 0.11 | 1.52 | 1.18 | 1.52 | 1.18 | 1.49 | 1.18 |
| 2014 | -0.92 | 1.13 | 0.83 | 1.13 | 0.83 | 1.21 | 0.93 |
| 2015 | -0.63 | 0.39 | 0.13 | 0.39 | 0.13 | 0.41 | 0.16 |
| 2016 | 0.66 | 0.75 | 0.46 | 0.75 | 0.46 | 0.74 | 0.46 |
| 2017 | 0.08 | 0.57 | 0.27 | 0.57 | 0.27 | 0.51 | 0.22 |
| 2018 | 0.18 | 1.95 | 1.61 | 1.95 | 1.61 | 1.84 | 1.52 |
| 2019 | 0.15 | -0.28 | -0.62 | -0.28 | -0.62 | -0.37 | -0.68 |
| 2020 | 0.18 | 1.18 | 0.92 | 1.18 | 0.92 | 1.28 | 1.02 |
| 2021 | -0.98 | -1.22 | -1.52 | -1.22 | -1.52 | -1.18 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -338% of the gross P&L (25% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.71% against 0.91%).
- Against the market: long side 0.28% a year (Sharpe 0.26), short side 0.60% (Sharpe 0.29; positive = its names lagged the market); long share 32%. Raw: long 8.15%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.47% | 0.34 | 0.45 |
| mid | -35% | -0.32% | -0.27 | 0.34 |
| high | 83% | 0.75% | 0.84 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.128% | -14.1% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.122% | -13.4% | 2517 |
| BE@2018-07-25 | BE | -0.111% | -12.3% | 547 |
| CSC@2004-01-02 |  | -0.106% | -11.7% | 1340 |
| OMI@2004-01-02 | OMI | -0.106% | -11.6% | 2367 |
| ERI@2014-09-22 | CZR | -0.099% | -10.9% | 1177 |
| SOLR@2008-07-24 |  | 0.097% | 10.7% | 506 |
| TASR@2004-01-02 | AXON | -0.093% | -10.3% | 2266 |
| UCTT@2004-03-25 | UCTT | -0.091% | -10.0% | 1196 |
| TEN@2004-01-02 | TEN | 0.090% | 10.0% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00476 | -92.8% | 0.4412% | 4.9% | yes |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00402 | 84.2% | -0.3384% | -3.7% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00566 | 55.5% | -0.3140% | -3.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00384 | 81.4% | -0.3122% | -3.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00474 | 64.9% | -0.3072% | -3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00501 | -55.0% | 0.2753% | 3.0% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00410 | 65.8% | -0.2700% | -3.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.00503 | -49.6% | 0.2497% | 2.8% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00423 | 59.0% | -0.2495% | -2.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00479 | -51.9% | 0.2486% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.23 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **62,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
