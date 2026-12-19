# r2_sh76_constraint_x_disagreement__stuck_fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the stuck-borrow product on the fails-only index over 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.71 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 21% / -36% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 1.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.51 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.51 |
| residual Sharpe after momentum and reversal | 0.74 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.59 |
| rank IC x 100 | -0.06 | 0.11 |
| IC t-stat | -0.44 | 0.84 |
| P&L t-stat, gross, unsmoothed | 2.11 | 1.54 |
| Sharpe, gross, best-net half-life | 0.67 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.29 |
| best-net half-life | 20 | 20 |
| style R² | 0.33 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.74** | -0.10 | 0.00 | 0.02 |
| unsmoothed (h0) | 0.67 | 0.69 | -0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.37 | 0.01 | 0.13 | -0.45 | -0.15 | -0.02 | -0.02 | 0.13 | 0.11 | 0.14 | 0.26 | 0.12 | -0.16 | 0.33 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.67 | -0.05% | 1.77% | 14.0% |
| 2 | 0.19 | 0.63 | 0.56% | 1.06% | 8.4% |
| 5 | 0.27 | 0.63 | 0.81% | 0.83% | 6.6% |
| 10 | 0.35 | 0.66 | 1.05% | 0.69% | 5.4% |
| 20 | 0.40 | 0.67 | 1.22% | 0.57% | 4.5% |
| 40 | 0.37 | 0.61 | 1.16% | 0.49% | 3.9% |
| 60 | 0.35 | 0.58 | 1.11% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | -0.02 | -0.01 | -0.06 | -0.09 | -0.05 | -0.07 | -0.08 | -0.07 | -0.07 | -0.08 | -0.08 | -0.08 | -0.10 | -0.08 | -0.10 | -0.09 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 2.32 | 1.97 | 1.91 | 1.00 | 2.32 | 1.97 |
| 2013 | 0.32 | 1.43 | 1.05 | 0.67 | -0.30 | 1.43 | 1.05 |
| 2014 | -0.34 | 2.51 | 2.18 | 1.91 | 1.05 | 2.51 | 2.18 |
| 2015 | -0.18 | -0.63 | -0.92 | -0.05 | -0.76 | -0.63 | -0.92 |
| 2016 | 0.87 | 2.88 | 2.57 | 2.83 | 2.10 | 2.88 | 2.57 |
| 2017 | -0.37 | 0.43 | 0.18 | 0.77 | 0.08 | 0.43 | 0.18 |
| 2018 | 0.01 | 1.06 | 0.81 | 0.44 | -0.15 | 1.06 | 0.81 |
| 2019 | -0.20 | -0.23 | -0.53 | 0.58 | -0.07 | -0.23 | -0.53 |
| 2020 | -0.35 | -1.60 | -1.82 | -1.58 | -2.11 | -1.60 | -1.82 |
| 2021 | -0.30 | 0.75 | 0.53 | 0.74 | 0.20 | 0.75 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: -79% of the gross P&L (21% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.07% against 2.05%).
- Against the market: long side 0.76% a year (Sharpe 0.30), short side 1.30% (Sharpe 0.37; positive = its names lagged the market); long share 37%. Raw: long 8.62%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 2.58% | 0.82 | 0.62 |
| mid | -27% | -0.56% | -0.20 | 0.37 |
| high | 1% | 0.03% | 0.16 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.173% | -8.5% | 694 |
| RUN@2015-08-05 | RUN | -0.144% | -7.0% | 1299 |
| BE@2018-07-25 | BE | -0.134% | -6.6% | 545 |
| FLGT@2016-09-29 | FLGT | -0.119% | -5.8% | 441 |
| ZYNE@2015-08-05 | ZYNE | 0.116% | 5.7% | 630 |
| CRC@2014-12-01 | CRC | 0.103% | 5.0% | 762 |
| HTI@2004-11-01 | HALO | -0.100% | -4.9% | 2501 |
| CARA@2014-01-31 | CARA | -0.098% | -4.8% | 1380 |
| GPAC@2015-10-29 | PRPL | -0.094% | -4.6% | 441 |
| FLXN@2014-02-12 |  | -0.091% | -4.5% | 1236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00482 | 168.1% | -0.8098% | -4.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00568 | 96.0% | -0.5454% | -2.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00750 | 70.5% | -0.5293% | -2.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00607 | 86.9% | -0.5269% | -2.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00654 | 77.5% | -0.5071% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00198 | 230.9% | 0.4579% | 2.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00631 | 72.5% | -0.4574% | -2.2% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00556 | -78.8% | 0.4382% | 2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00252 | 172.2% | 0.4347% | 2.1% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00690 | 60.2% | -0.4154% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -92% of the gross P&L (19% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.03% against 1.97%).
- Against the market: long side 0.63% a year (Sharpe 0.23), short side 1.36% (Sharpe 0.36; positive = its names lagged the market); long share 32%. Raw: long 8.50%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 2.44% | 0.82 | 0.63 |
| mid | -27% | -0.53% | -0.19 | 0.37 |
| high | 3% | 0.06% | 0.70 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.172% | -8.7% | 1410 |
| SPWRA@2008-09-30 | SPWR | -0.146% | -7.4% | 819 |
| AXSM@2015-11-19 | AXSM | -0.141% | -7.2% | 477 |
| RUN@2015-08-05 | RUN | -0.133% | -6.8% | 795 |
| UNT@2004-01-02 | UNT | -0.123% | -6.2% | 1929 |
| ZYNE@2015-08-05 | ZYNE | 0.109% | 5.5% | 621 |
| BE@2018-07-25 | BE | -0.107% | -5.4% | 181 |
| ESPR@2013-06-26 | ESPR | -0.102% | -5.2% | 1204 |
| EDIT@2016-02-03 | EDIT | -0.096% | -4.9% | 775 |
| MCRB@2015-06-26 | MCRB | 0.095% | 4.8% | 702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00626 | 193.5% | -1.2108% | -6.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00579 | 112.4% | -0.6512% | -3.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00385 | 168.1% | -0.6469% | -3.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00603 | 96.0% | -0.5788% | -2.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00625 | 85.2% | -0.5324% | -2.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00622 | 70.5% | -0.4386% | -2.2% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00679 | -61.8% | 0.4201% | 2.1% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00640 | 65.4% | -0.4187% | -2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00477 | 87.7% | -0.4180% | -2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00452 | 88.3% | -0.3994% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.12 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **80,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
