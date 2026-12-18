# r2_pr20_semibeta_spread__crash

Beta on crash days (market below minus its 63-session vol) ⟂ β, 252 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 13% / 6% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.38% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.21 |
| residual Sharpe after momentum and reversal | -0.13 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.20 |
| rank IC x 100 | -0.09 | -0.12 |
| IC t-stat | -0.62 | -0.77 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.61 |
| Sharpe, gross, best-net half-life | 0.24 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.05 |
| best-net half-life | 2 | 2 |
| style R² | 0.39 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **-0.13** | -0.02 | 0.45 | 0.26 |
| unsmoothed (h0) | 0.28 | -0.13 | -0.02 | 0.45 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.19 | 0.17 | 0.03 | -0.04 | 0.32 | -0.07 | -0.45 | 0.20 | -0.11 | -0.09 | 0.06 | 0.04 | 0.05 | 0.27 | 0.39 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.28 | -0.26% | 0.92% | 7.3% |
| 2 | -0.02 | 0.24 | -0.05% | 0.53% | 4.2% |
| 5 | -0.02 | 0.21 | -0.07% | 0.42% | 3.4% |
| 10 | -0.08 | 0.15 | -0.22% | 0.37% | 2.9% |
| 20 | -0.16 | 0.07 | -0.41% | 0.33% | 2.7% |
| 40 | -0.21 | 0.02 | -0.51% | 0.31% | 2.5% |
| 60 | -0.24 | -0.01 | -0.57% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.09 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 | -0.16 | -0.19 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.67 | 0.03 | 0.67 | 0.03 | 0.60 | 0.17 |
| 2013 | 0.40 | 0.80 | 0.09 | 0.80 | 0.09 | 0.80 | 0.32 |
| 2014 | -0.32 | -0.22 | -0.78 | -0.22 | -0.78 | -0.13 | -0.50 |
| 2015 | -1.25 | -1.35 | -1.83 | -1.35 | -1.83 | -1.44 | -1.74 |
| 2016 | 0.16 | 0.17 | -0.27 | 0.17 | -0.27 | 0.06 | -0.24 |
| 2017 | 0.14 | -0.06 | -0.81 | -0.06 | -0.81 | 0.26 | -0.24 |
| 2018 | -0.71 | -0.80 | -1.39 | -0.80 | -1.39 | -0.98 | -1.36 |
| 2019 | 0.35 | 1.52 | 0.92 | 1.52 | 0.92 | 1.69 | 1.30 |
| 2020 | 0.56 | 1.30 | 1.14 | 1.30 | 1.14 | 1.19 | 1.06 |
| 2021 | -0.24 | -0.24 | -0.57 | -0.24 | -0.57 | -0.26 | -0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 105% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.88% against 0.90%).
- Against the market: long side 0.42% a year (Sharpe 0.21), short side 0.47% (Sharpe 0.28; positive = its names lagged the market); long share 47%. Raw: long 8.29%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.29% | -0.21 | 0.36 |
| mid | 69% | 0.63% | 0.47 | 0.34 |
| high | 63% | 0.56% | 0.41 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.061% | -6.8% | 2285 |
| ESPR@2013-06-26 | ESPR | 0.045% | 5.0% | 1762 |
| NVAX@2004-01-02 | NVAX | -0.041% | -4.6% | 985 |
| GIII@2004-01-02 | GIII | 0.041% | 4.5% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.041% | 4.5% | 1742 |
| AMC@2013-12-18 | AMC | -0.040% | -4.5% | 1491 |
| SAGE@2014-07-18 | SAGE | 0.038% | 4.2% | 1638 |
| HTI@2004-11-01 | HALO | 0.035% | 3.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.034% | 3.7% | 1911 |
| TDSC@2004-01-02 | DDD | -0.034% | -3.7% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00128 | 199.7% | -0.2547% | -2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00110 | 172.2% | -0.1893% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1702% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1637% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00106 | 145.0% | -0.1540% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1524% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00160 | 95.2% | -0.1521% | -1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 130.4% | 0.1460% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00144 | 98.0% | -0.1409% | -1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00201 | 68.6% | -0.1382% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.12 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **5,224**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
