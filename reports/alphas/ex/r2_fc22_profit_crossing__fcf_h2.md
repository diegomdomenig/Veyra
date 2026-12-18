# r2_fc22_profit_crossing__fcf_h2

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 2 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.59 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 54% / 41% |
| rank IC (1 session ahead), mean | 0.0120 |
| IC information ratio, annualised | 2.92 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.1522 / 3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 0.5% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.56 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.05 | 0.03 |
| residual Sharpe after momentum and reversal | 0.59 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.53 |
| rank IC x 100 | 1.20 | 1.59 |
| IC t-stat | 0.72 | 2.49 |
| P&L t-stat, gross, unsmoothed | 0.15 | 0.08 |
| Sharpe, gross, best-net half-life | 0.61 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.46 |
| best-net half-life | 5 | 5 |
| style R² | 0.00 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.61 | **0.59** | 0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.03 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.02 | -0.00 | -0.02 | 0.00 | 0.05 | 0.01 | 0.03 | 0.02 | -0.02 | -0.02 | -0.01 | -0.03 | -0.01 | 0.00 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.05 | -0.04% | 0.05% | 0.4% |
| 2 | 0.34 | 0.48 | 0.15% | 0.05% | 0.4% |
| 5 | 0.50 | 0.61 | 0.31% | 0.06% | 0.5% |
| 10 | 0.18 | 0.28 | 0.14% | 0.06% | 0.5% |
| 20 | 0.30 | 0.39 | 0.32% | 0.07% | 0.6% |
| 40 | 0.10 | 0.19 | 0.18% | 0.10% | 0.8% |
| 60 | -0.02 | 0.06 | -0.05% | 0.12% | 1.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.20 | -4.71 | 0.79 | 5.35 | 1.81 | 5.98 | 3.62 | 6.34 | 3.55 | -4.19 | -7.00 | -5.10 | 4.79 | -1.58 | 3.80 | -3.52 | 2.54 | -2.21 | -3.84 | -1.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 9.25 | 0.52 | 0.31 | 1.00 | 0.68 | 0.52 | 0.31 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.06 | 1.00 | 0.80 | 1.00 | 0.82 | 1.00 | 0.80 |
| 2019 | 3.76 | 1.52 | 1.35 | -1.00 | -1.33 | 1.52 | 1.35 |
| 2020 | 5.24 | -0.38 | -0.47 | -1.00 | -1.06 | -0.38 | -0.47 |
| 2021 | -5.55 | 2.23 | 2.12 | 1.32 | 1.04 | 2.23 | 2.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.61

- Top 1% of name-days: 64% of the gross P&L (54% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.35% against 0.38%).
- Against the market: long side 0.25% a year (Sharpe 0.42), short side 0.13% (Sharpe 0.19; positive = its names lagged the market); long share 66%. Raw: long 0.46%, short -0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.35% | 0.75 | 0.01 |
| mid | 20% | 0.07% | 0.26 | 0.01 |
| high | -13% | -0.05% | -0.13 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CATS@2017-04-26 | OTRK | 0.128% | 34.0% | 12 |
| X@2004-01-02 | X | -0.087% | -23.1% | 56 |
| REGI@2012-01-19 | REGI | 0.077% | 20.3% | 56 |
| FLGT@2016-09-29 | FLGT | -0.047% | -12.4% | 23 |
| PHH@2005-02-01 | PHH | 0.040% | 10.7% | 11 |
| SGMS@2004-01-02 | SGMS | 0.040% | 10.5% | 56 |
| MBI@2004-01-02 | MBI | -0.038% | -10.1% | 56 |
| GRPN@2011-11-04 | GRPN | 0.038% | 10.1% | 12 |
| DVAX@2004-02-19 | DVAX | 0.036% | 9.6% | 56 |
| ATI@2004-01-02 | ATI | -0.033% | -8.8% | 56 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01673 | -44.5% | 0.7447% | 19.8% |  |
| 2020-08-17 | OSTK@2004-01-02 | OSTK | 0.01563 | 26.5% | 0.4147% | 11.0% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01538 | 23.5% | -0.3615% | -9.6% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01598 | 21.3% | -0.3411% | -9.1% |  |
| 2020-08-14 | ASPS@2009-08-10 | ASPS | -0.01634 | 16.9% | -0.2765% | -7.3% |  |
| 2020-08-20 | FLGT@2016-09-29 | FLGT | -0.01617 | 14.8% | -0.2389% | -6.3% |  |
| 2016-03-10 | X@2004-01-02 | X | -0.01524 | 14.7% | -0.2238% | -5.9% |  |
| 2016-03-08 | CRR@2004-01-02 | CRR | 0.01474 | -14.5% | -0.2141% | -5.7% |  |
| 2020-08-21 | OSUR@2004-01-02 | OSUR | -0.01676 | 12.1% | -0.2026% | -5.4% |  |
| 2019-03-11 | GTT@2013-06-17 | GTT | 0.01841 | 10.9% | 0.2013% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -60% of the gross P&L (55% of the absolute contributions); top 10 names: -510%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.02% against 0.01%).
- Against the market: long side 0.06% a year (Sharpe 0.31), short side -0.05% (Sharpe -0.16; positive = its names lagged the market); long share 444%. Raw: long 0.13%, short -0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 578% | 0.08% | 0.42 | 0.00 |
| mid | 110% | 0.02% | 0.26 | 0.00 |
| high | -589% | -0.08% | -0.43 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.036% | -253.3% | 6 |
| FLGT@2016-09-29 | FLGT | -0.035% | -242.0% | 3 |
| GRPN@2011-11-04 | GRPN | 0.022% | 152.2% | 2 |
| ATI@2004-01-02 | ATI | -0.020% | -140.1% | 6 |
| VRTV@2014-07-02 | VRTV | -0.019% | -135.0% | 3 |
| RDC@2004-01-02 | RDC | 0.016% | 110.7% | 3 |
| PKw@2016-12-13 | PK | -0.016% | -110.5% | 5 |
| CTMX@2015-10-08 | CTMX | 0.015% | 107.2% | 5 |
| DVAX@2004-02-19 | DVAX | 0.013% | 92.6% | 6 |
| MBI@2004-01-02 | MBI | -0.013% | -91.5% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-02 | X@2004-01-02 | X | -0.01538 | 23.5% | -0.3615% | -252.7% |  |
| 2020-08-10 | FLGT@2016-09-29 | FLGT | -0.01598 | 21.3% | -0.3411% | -238.4% |  |
| 2016-03-02 | ATI@2004-01-02 | ATI | -0.01522 | 12.1% | -0.1846% | -129.0% |  |
| 2019-03-05 | VRTV@2014-07-02 | VRTV | -0.01759 | 10.1% | -0.1776% | -124.1% |  |
| 2016-03-02 | RDC@2004-01-02 | RDC | 0.01674 | 9.5% | 0.1586% | 110.8% |  |
| 2020-08-10 | PKw@2016-12-13 | PK | -0.01498 | 10.4% | -0.1561% | -109.1% |  |
| 2021-08-09 | DVAX@2004-02-19 | DVAX | 0.01688 | 7.8% | 0.1320% | 92.3% |  |
| 2016-03-02 | MBI@2004-01-02 | MBI | -0.01668 | 7.9% | -0.1316% | -92.0% |  |
| 2021-08-09 | GRPN@2011-11-04 | GRPN | -0.01717 | -7.6% | 0.1301% | 90.9% |  |
| 2020-08-10 | ADNT@2016-10-31 | ADNT | -0.01639 | 7.5% | -0.1232% | -86.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.25 | 0.46 | 1.25 |

## Trials

Trials in this window, every evaluation counted: **68,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
