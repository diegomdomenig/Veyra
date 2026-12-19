# r2_sh76_constraint_x_disagreement__stuck_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the swing read the other way: -max(xr(CI), 0) * max(-xr(sd_63(a)), 0), constrained names whose short ratio does not move (the borrow is stuck), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.77 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.77 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 21% / -32% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0045 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 1.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.56 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.56 |
| residual Sharpe after momentum and reversal | 0.77 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.64 |
| rank IC x 100 | -0.04 | 0.11 |
| IC t-stat | -0.33 | 0.81 |
| P&L t-stat, gross, unsmoothed | 2.24 | 1.65 |
| Sharpe, gross, best-net half-life | 0.73 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.33 |
| best-net half-life | 20 | 20 |
| style R² | 0.33 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.73 | **0.77** | -0.10 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.72 | 0.73 | -0.06 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.37 | 0.00 | 0.13 | -0.45 | -0.14 | -0.05 | -0.03 | 0.13 | 0.11 | 0.15 | 0.26 | 0.12 | -0.17 | 0.33 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.72 | 0.02% | 1.86% | 14.7% |
| 2 | 0.25 | 0.70 | 0.72% | 1.10% | 8.7% |
| 5 | 0.32 | 0.69 | 0.95% | 0.85% | 6.8% |
| 10 | 0.40 | 0.72 | 1.19% | 0.70% | 5.6% |
| 20 | 0.45 | 0.73 | 1.38% | 0.58% | 4.6% |
| 40 | 0.42 | 0.66 | 1.32% | 0.50% | 4.0% |
| 60 | 0.39 | 0.62 | 1.25% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.02 | -0.01 | -0.04 | -0.08 | -0.06 | -0.08 | -0.07 | -0.04 | -0.03 | -0.07 | -0.06 | -0.06 | -0.08 | -0.07 | -0.09 | -0.09 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.94 | 1.59 | 1.53 | 0.60 | 1.94 | 1.59 |
| 2013 | 0.38 | 1.55 | 1.16 | 0.63 | -0.40 | 1.55 | 1.16 |
| 2014 | -0.42 | 2.55 | 2.20 | 2.12 | 1.21 | 2.55 | 2.20 |
| 2015 | -0.16 | -0.56 | -0.86 | -0.17 | -0.97 | -0.56 | -0.86 |
| 2016 | 0.91 | 2.81 | 2.49 | 2.65 | 1.86 | 2.81 | 2.49 |
| 2017 | -0.37 | 0.31 | 0.06 | 0.64 | -0.08 | 0.31 | 0.06 |
| 2018 | -0.04 | 1.03 | 0.78 | 0.49 | -0.14 | 1.03 | 0.78 |
| 2019 | -0.27 | 0.45 | 0.14 | 1.07 | 0.38 | 0.45 | 0.14 |
| 2020 | -0.23 | -1.63 | -1.85 | -1.48 | -2.04 | -1.63 | -1.85 |
| 2021 | -0.21 | 1.04 | 0.83 | 1.08 | 0.53 | 1.04 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.73

- Top 1% of name-days: -66% of the gross P&L (21% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.25% against 2.22%).
- Against the market: long side 1.00% a year (Sharpe 0.39), short side 1.24% (Sharpe 0.35; positive = its names lagged the market); long share 44%. Raw: long 8.86%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 2.91% | 0.88 | 0.62 |
| mid | -32% | -0.71% | -0.24 | 0.37 |
| high | 1% | 0.02% | 0.14 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.156% | -7.1% | 694 |
| RUN@2015-08-05 | RUN | -0.151% | -6.8% | 1299 |
| BE@2018-07-25 | BE | -0.136% | -6.1% | 545 |
| ZYNE@2015-08-05 | ZYNE | 0.115% | 5.2% | 630 |
| GPAC@2015-10-29 | PRPL | -0.103% | -4.6% | 441 |
| CRC@2014-12-01 | CRC | 0.102% | 4.6% | 762 |
| CARA@2014-01-31 | CARA | -0.101% | -4.6% | 1380 |
| FLXN@2014-02-12 |  | -0.096% | -4.3% | 1236 |
| FLGT@2016-09-29 | FLGT | -0.093% | -4.2% | 441 |
| HTI@2004-11-01 | HALO | -0.091% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00479 | 168.1% | -0.8054% | -3.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00630 | 86.9% | -0.5475% | -2.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00721 | 70.5% | -0.5084% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00212 | 230.9% | 0.4899% | 2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00479 | 96.0% | -0.4593% | -2.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00616 | 72.5% | -0.4469% | -2.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00569 | 77.5% | -0.4411% | -2.0% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00550 | -78.8% | 0.4334% | 2.0% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00699 | 60.2% | -0.4207% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00241 | 172.2% | 0.4149% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -85% of the gross P&L (19% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.20% against 2.12%).
- Against the market: long side 0.69% a year (Sharpe 0.25), short side 1.45% (Sharpe 0.39; positive = its names lagged the market); long share 32%. Raw: long 8.57%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 127% | 2.69% | 0.89 | 0.63 |
| mid | -29% | -0.62% | -0.22 | 0.37 |
| high | 2% | 0.05% | 0.67 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.174% | -8.2% | 1410 |
| SPWRA@2008-09-30 | SPWR | -0.140% | -6.6% | 819 |
| RUN@2015-08-05 | RUN | -0.136% | -6.4% | 795 |
| AXSM@2015-11-19 | AXSM | -0.116% | -5.5% | 477 |
| UNT@2004-01-02 | UNT | -0.114% | -5.3% | 1929 |
| ZYNE@2015-08-05 | ZYNE | 0.107% | 5.1% | 621 |
| BE@2018-07-25 | BE | -0.104% | -4.9% | 181 |
| EDIT@2016-02-03 | EDIT | -0.101% | -4.8% | 775 |
| LEAP@2005-06-29 |  | -0.098% | -4.6% | 490 |
| EBIX@2004-01-02 | EBIX | -0.092% | -4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00584 | 193.5% | -1.1301% | -5.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00613 | 112.4% | -0.6887% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00405 | 168.1% | -0.6803% | -3.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00559 | 81.4% | -0.4545% | -2.1% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00524 | 85.2% | -0.4462% | -2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00480 | 87.7% | -0.4210% | -2.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00475 | 88.3% | -0.4199% | -2.0% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00675 | -61.8% | 0.4172% | 2.0% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00637 | 65.4% | -0.4164% | -2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00579 | 70.5% | -0.4085% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.13 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **80,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
