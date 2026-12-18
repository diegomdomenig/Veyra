# r2_fc22_profit_crossing__dn_h40

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 40 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 36% / 3% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0081 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.26 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 6.9% |
| cost-model cost a year | 4.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 1.99% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.89 |
| residual Sharpe after momentum and reversal | 1.03 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.91 |
| rank IC x 100 | 0.03 | 0.30 |
| IC t-stat | 0.15 | 1.70 |
| P&L t-stat, gross, unsmoothed | 3.26 | 2.85 |
| Sharpe, gross, best-net half-life | 1.06 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.49 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.03** | 0.13 | -0.03 | 0.09 |
| unsmoothed (h0) | 1.06 | 1.03 | 0.13 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.12 | 0.02 | -0.03 | 0.01 | 0.27 | 0.06 | 0.15 | 0.03 | -0.17 | -0.17 | -0.24 | -0.16 | 0.15 | 0.12 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 1.06 | 1.17% | 0.86% | 6.9% |
| 2 | 0.48 | 0.88 | 1.01% | 0.68% | 5.4% |
| 5 | 0.23 | 0.59 | 0.49% | 0.62% | 4.9% |
| 10 | 0.13 | 0.47 | 0.30% | 0.58% | 4.6% |
| 20 | -0.12 | 0.14 | -0.29% | 0.41% | 3.3% |
| 40 | -0.13 | 0.13 | -0.29% | 0.34% | 2.7% |
| 60 | -0.16 | 0.10 | -0.33% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.10 | -0.06 | -0.08 | -0.07 | -0.02 | -0.01 | -0.04 | 0.05 | 0.00 | 0.07 | 0.02 | 0.01 | -0.19 | -0.16 | -0.19 | -0.17 | -0.20 | -0.19 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 2.13 | 1.49 | 2.13 | 1.49 | 2.13 | 1.49 |
| 2013 | 0.46 | 1.68 | 0.93 | 1.68 | 0.93 | 1.68 | 0.93 |
| 2014 | -0.26 | -0.45 | -1.00 | -0.45 | -1.00 | -0.45 | -1.00 |
| 2015 | -0.36 | 0.67 | 0.08 | 0.67 | 0.08 | 0.67 | 0.08 |
| 2016 | 0.82 | 0.19 | -0.30 | 0.19 | -0.30 | 0.19 | -0.30 |
| 2017 | 0.32 | 1.92 | 1.37 | 1.92 | 1.37 | 1.92 | 1.37 |
| 2018 | 0.49 | -0.03 | -0.60 | -0.03 | -0.60 | -0.03 | -0.60 |
| 2019 | -0.20 | 2.64 | 1.96 | 2.64 | 1.96 | 2.64 | 1.96 |
| 2020 | -0.26 | 2.02 | 1.67 | 2.02 | 1.67 | 2.02 | 1.67 |
| 2021 | -2.51 | -1.29 | -1.46 | -1.29 | -1.46 | -1.29 | -1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 7% of the gross P&L (36% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.12% against 2.17%).
- Against the market: long side 0.18% a year (Sharpe 0.13), short side 1.99% (Sharpe 0.75; positive = its names lagged the market); long share 8%. Raw: long 3.07%, short -0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.99% | 0.76 | 0.19 |
| mid | 30% | 0.66% | 0.58 | 0.18 |
| high | 24% | 0.52% | 0.49 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MFRM@2011-11-18 |  | -0.156% | -7.2% | 615 |
| HAL@2004-01-02 | HAL | 0.077% | 3.6% | 1378 |
| NLS@2004-01-02 | NLS | 0.072% | 3.3% | 508 |
| MUR@2004-01-02 | MUR | 0.069% | 3.2% | 1378 |
| LBRT@2018-01-12 | LBRT | 0.066% | 3.1% | 171 |
| BNNY@2012-03-28 | BNNY | -0.066% | -3.0% | 191 |
| ASPS@2009-08-10 | ASPS | -0.065% | -3.0% | 1340 |
| FANG@2012-10-12 | FANG | 0.065% | 3.0% | 1097 |
| ALJ@2005-07-28 | ALJ | -0.062% | -2.9% | 747 |
| FSLR@2006-11-17 | FSLR | 0.062% | 2.9% | 1378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01200 | 114.4% | -1.3727% | -6.3% |  |
| 2014-09-09 | BNNY@2012-03-28 | BNNY | -0.01554 | 37.6% | -0.5840% | -2.7% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01296 | 44.1% | -0.5709% | -2.6% |  |
| 2014-06-13 | OPEN@2009-05-21 | OPEN | -0.01007 | 48.3% | -0.4866% | -2.2% |  |
| 2018-06-20 | ANIK@2004-01-02 | ANIK | -0.01146 | -37.6% | 0.4312% | 2.0% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00627 | 66.0% | -0.4135% | -1.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00612 | 62.9% | -0.3850% | -1.8% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00603 | -60.5% | 0.3653% | 1.7% |  |
| 2014-12-08 | LQDT@2006-02-23 | LQDT | -0.01341 | -27.0% | 0.3620% | 1.7% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.00692 | -51.4% | 0.3557% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.17 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **68,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
