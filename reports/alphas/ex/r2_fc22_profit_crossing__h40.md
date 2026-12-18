# r2_fc22_profit_crossing__h40

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 40 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 40% / 25% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 8.9% |
| cost-model cost a year | 5.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 1.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.86 |
| residual Sharpe after momentum and reversal | 0.85 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.88 |
| rank IC x 100 | 0.08 | 0.05 |
| IC t-stat | 0.37 | 0.30 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.72 |
| Sharpe, gross, best-net half-life | 0.91 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.85** | 0.20 | -0.02 | 0.12 |
| unsmoothed (h0) | 0.91 | 0.85 | 0.20 | -0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.14 | -0.01 | -0.01 | 0.03 | 0.32 | 0.02 | 0.11 | 0.05 | -0.17 | -0.20 | -0.23 | -0.16 | 0.18 | 0.15 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.91 | 1.06% | 1.13% | 8.9% |
| 2 | 0.17 | 0.58 | 0.45% | 0.89% | 7.0% |
| 5 | 0.11 | 0.47 | 0.29% | 0.79% | 6.2% |
| 10 | -0.12 | 0.22 | -0.33% | 0.72% | 5.7% |
| 20 | -0.19 | 0.07 | -0.54% | 0.47% | 3.8% |
| 40 | -0.30 | -0.05 | -0.76% | 0.39% | 3.1% |
| 60 | -0.30 | -0.04 | -0.72% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.12 | 0.21 | 0.17 | 0.17 | 0.14 | 0.16 | 0.13 | 0.15 | 0.10 | 0.07 | 0.11 | 0.14 | 0.13 | 0.17 | 0.16 | 0.17 | 0.15 | 0.13 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | 1.81 | 1.25 | 1.81 | 1.25 | 1.81 | 1.25 |
| 2013 | 0.17 | 0.92 | 0.13 | 0.92 | 0.13 | 0.92 | 0.13 |
| 2014 | 0.23 | 0.39 | -0.17 | 0.39 | -0.17 | 0.39 | -0.17 |
| 2015 | 0.21 | 1.39 | 0.81 | 1.39 | 0.81 | 1.39 | 0.81 |
| 2016 | 0.51 | 0.85 | 0.36 | 0.85 | 0.36 | 0.85 | 0.36 |
| 2017 | -0.01 | 0.66 | 0.10 | 0.66 | 0.10 | 0.66 | 0.10 |
| 2018 | 0.69 | 1.04 | 0.54 | 1.04 | 0.54 | 1.04 | 0.54 |
| 2019 | -0.64 | 0.18 | -0.36 | 0.18 | -0.36 | 0.18 | -0.36 |
| 2020 | -0.87 | 1.27 | 0.89 | 1.27 | 0.89 | 1.27 | 0.89 |
| 2021 | 1.06 | 0.71 | 0.25 | 0.71 | 0.25 | 0.71 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 64% of the gross P&L (40% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.39% against 2.36%).
- Against the market: long side 0.39% a year (Sharpe 0.18), short side 1.97% (Sharpe 0.72; positive = its names lagged the market); long share 17%. Raw: long 5.56%, short -3.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.91% | 0.57 | 0.24 |
| mid | 36% | 0.85% | 0.57 | 0.23 |
| high | 26% | 0.60% | 0.44 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDIT@2016-02-03 | EDIT | 0.134% | 5.7% | 880 |
| MFRM@2011-11-18 |  | -0.124% | -5.3% | 692 |
| RGNX@2015-09-17 | RGNX | 0.114% | 4.8% | 762 |
| X@2004-01-02 | X | 0.106% | 4.5% | 1775 |
| ANGI@2011-11-17 | ANGI | 0.098% | 4.2% | 1418 |
| NKTR@2004-01-02 | NKTR | 0.092% | 3.9% | 1775 |
| MSTR@2004-01-02 | MSTR | -0.090% | -3.8% | 1775 |
| MRO@2004-01-02 | MRO | 0.088% | 3.7% | 1736 |
| HAL@2004-01-02 | HAL | 0.086% | 3.6% | 1775 |
| CENX@2004-01-02 | CENX | 0.086% | 3.6% | 1392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00997 | 114.4% | -1.1403% | -4.8% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01231 | 44.1% | -0.5423% | -2.3% |  |
| 2014-06-13 | OPEN@2009-05-21 | OPEN | -0.00965 | 48.3% | -0.4667% | -2.0% |  |
| 2017-09-28 | DXCM@2005-04-14 | DXCM | 0.01387 | -32.7% | -0.4530% | -1.9% |  |
| 2018-12-21 | PRGO@2004-01-02 | PRGO | -0.01478 | -29.3% | 0.4327% | 1.8% |  |
| 2020-12-10 | EDIT@2016-02-03 | EDIT | 0.01318 | 32.1% | 0.4236% | 1.8% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.00927 | 44.4% | 0.4118% | 1.7% |  |
| 2014-09-09 | BNNY@2012-03-28 | BNNY | -0.01076 | 37.6% | -0.4041% | -1.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00599 | 66.0% | -0.3955% | -1.7% |  |
| 2018-06-20 | ANIK@2004-01-02 | ANIK | -0.01003 | -37.6% | 0.3772% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.02 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **68,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
