# r2_xs51_insider_vs_short__buy_cover

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IB >= 1 only, score -build (insider buys while shorts cover against buys while shorts build); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 192% / 11% / -78% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | -0.07 |
| residual Sharpe after momentum and reversal | 0.12 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.09 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.33 | -0.41 |
| P&L t-stat, gross, unsmoothed | 0.57 | -0.21 |
| Sharpe, gross, best-net half-life | -0.31 | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.12** | 0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.12 | 0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.08 | 0.00 | 0.00 | -0.08 | 0.00 | -0.13 | 0.00 | 0.07 | -0.03 | 0.03 | 0.06 | 0.06 | 0.02 | 0.04 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.17 | -2.30% | 2.50% | 19.9% |
| 2 | -0.77 | 0.00 | -2.05% | 1.80% | 14.3% |
| 5 | -0.84 | -0.19 | -2.21% | 1.45% | 11.5% |
| 10 | -0.91 | -0.36 | -2.33% | 1.17% | 9.3% |
| 20 | -0.96 | -0.48 | -2.33% | 0.90% | 7.2% |
| 40 | -0.82 | -0.41 | -1.88% | 0.68% | 5.4% |
| 60 | -0.69 | -0.31 | -1.53% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.03 | -0.03 | -0.04 | -0.07 | -0.06 | -0.08 | -0.07 | -0.04 | -0.01 | -0.03 | -0.02 | -0.03 | -0.01 | 0.00 | -0.02 | 0.00 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.78 | -0.35 | 0.78 | -0.35 | 0.39 | 0.03 |
| 2013 | 0.21 | 1.47 | 0.20 | 1.47 | 0.20 | -0.57 | -1.04 |
| 2014 | 0.14 | 1.65 | 0.44 | 1.65 | 0.44 | 0.93 | 0.53 |
| 2015 | 0.03 | -0.64 | -1.68 | -0.64 | -1.68 | -0.17 | -0.55 |
| 2016 | -0.10 | -0.19 | -1.22 | -0.19 | -1.22 | -0.18 | -0.57 |
| 2017 | 0.06 | 0.72 | -0.25 | 0.72 | -0.25 | 0.36 | -0.03 |
| 2018 | -0.12 | -0.93 | -2.05 | -0.93 | -2.05 | -0.83 | -1.23 |
| 2019 | 0.07 | 0.73 | -0.32 | 0.73 | -0.32 | -1.05 | -1.48 |
| 2020 | -0.09 | -0.16 | -0.95 | -0.16 | -0.95 | -1.29 | -1.59 |
| 2021 | -0.31 | -1.20 | -2.14 | -1.20 | -2.14 | -0.13 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 192% of the gross P&L (11% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.34% against 0.45%).
- Against the market: long side 0.71% a year (Sharpe 0.25), short side -0.26% (Sharpe -0.09; positive = its names lagged the market); long share 157%. Raw: long 8.59%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.20% | -0.10 | 0.35 |
| mid | 153% | 0.69% | 0.39 | 0.33 |
| high | -8% | -0.04% | -0.03 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.187% | -41.3% | 1257 |
| AXSM@2015-11-19 | AXSM | -0.186% | -41.1% | 341 |
| MNK@2013-07-01 | MNK | 0.121% | 26.7% | 921 |
| INSY@2013-05-02 | INSY | 0.109% | 24.1% | 507 |
| MXWL@2004-01-02 | MXWL | -0.105% | -23.2% | 449 |
| ASPS@2009-08-10 | ASPS | -0.103% | -22.8% | 1170 |
| CRBP@2015-04-16 | CRBP | -0.103% | -22.7% | 620 |
| OMI@2004-01-02 | OMI | 0.101% | 22.4% | 362 |
| ACAD@2004-05-27 | ACAD | -0.099% | -21.9% | 490 |
| CPS@2013-10-17 | CPS | 0.097% | 21.5% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00303 | 199.7% | 0.6060% | 13.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00949 | -59.5% | -0.5647% | -12.5% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01173 | 47.3% | 0.5545% | 12.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00722 | 76.3% | 0.5510% | 12.2% |  |
| 2012-11-02 | ACTV@2011-05-25 | ACTV | -0.01212 | -41.7% | 0.5050% | 11.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00332 | 146.0% | -0.4848% | -10.7% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | 0.01068 | 44.4% | 0.4738% | 10.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00888 | 48.3% | 0.4291% | 9.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00482 | 87.7% | 0.4224% | 9.3% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.00902 | -46.5% | -0.4194% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.07 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **66,733**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
