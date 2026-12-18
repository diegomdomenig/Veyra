# r2_ps18_lowvol_move_rev__slow_thin5

Only the below-median-volume days of the last 5, slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.60 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.67 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 16% / 28% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.69 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.49 | 0.38 |
| residual Sharpe after momentum and reversal | 0.60 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.69 |
| rank IC x 100 | -0.00 | 0.02 |
| IC t-stat | -0.03 | 0.39 |
| P&L t-stat, gross, unsmoothed | 1.43 | 1.12 |
| Sharpe, gross, best-net half-life | 0.58 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.60** | -0.13 | 0.16 | 0.32 |
| unsmoothed (h0) | 0.49 | -0.07 | 0.01 | 0.25 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.16 | -0.13 | -0.18 | 0.19 | 0.00 | -0.56 | -0.26 | -0.27 | -0.19 | 0.27 | 0.31 | 0.25 | 0.23 | -0.21 | 0.48 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.11 | 0.49 | -7.12% | 7.56% | 60.0% |
| 2 | -2.76 | 0.31 | -4.03% | 4.23% | 33.6% |
| 5 | -1.79 | 0.38 | -2.62% | 2.94% | 23.3% |
| 10 | -1.04 | 0.57 | -1.53% | 2.13% | 16.9% |
| 20 | -0.52 | 0.67 | -0.76% | 1.50% | 11.9% |
| 40 | -0.23 | 0.63 | -0.35% | 1.05% | 8.3% |
| 60 | -0.14 | 0.58 | -0.22% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.04 | -0.06 | -0.09 | 0.02 | -0.01 | -0.02 | 0.01 | -0.01 | -0.03 | -0.02 | -0.03 | -0.03 | 0.02 | -0.00 | -0.02 | 0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.20 | -0.43 | 1.18 | -6.48 | 1.51 | 0.40 |
| 2013 | 0.01 | 1.82 | 0.05 | 1.76 | -6.12 | 1.44 | 0.30 |
| 2014 | 0.05 | 2.33 | 0.52 | 0.51 | -6.75 | 2.70 | 1.40 |
| 2015 | -0.08 | -0.14 | -1.66 | 1.11 | -6.49 | -0.98 | -1.89 |
| 2016 | 0.07 | 1.55 | -0.03 | -0.29 | -7.28 | 2.93 | 1.85 |
| 2017 | -0.02 | 1.40 | -0.27 | 0.03 | -7.99 | 1.17 | 0.16 |
| 2018 | 0.09 | 0.37 | -0.98 | 0.05 | -6.48 | -0.11 | -0.87 |
| 2019 | -0.06 | -0.03 | -1.40 | -1.61 | -8.03 | 0.09 | -0.68 |
| 2020 | -0.02 | -0.23 | -0.81 | 1.56 | -1.27 | -0.27 | -0.63 |
| 2021 | -0.20 | 1.18 | 0.02 | 0.01 | -5.18 | 0.89 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: 142% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.99% against 0.98%).
- Against the market: long side 0.74% a year (Sharpe 0.27), short side 0.26% (Sharpe 0.09; positive = its names lagged the market); long share 74%. Raw: long 8.60%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.64% | 0.61 | 0.40 |
| mid | 5% | 0.05% | 0.06 | 0.28 |
| high | 31% | 0.30% | 0.48 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFNC@2004-01-02 | SFNC | 0.038% | 3.9% | 1949 |
| TYL@2004-01-02 | TYL | -0.037% | -3.7% | 2517 |
| MOG.A@2004-01-02 | MOG.A | 0.037% | 3.7% | 2517 |
| EV@2004-01-02 |  | 0.035% | 3.5% | 2327 |
| CNMD@2004-01-02 | CNMD | 0.034% | 3.4% | 2517 |
| MKL@2004-01-02 | MKL | 0.034% | 3.4% | 2517 |
| FFBC@2004-01-02 | FFBC | 0.033% | 3.4% | 2517 |
| FMBI@2004-01-02 | FMBI | 0.033% | 3.3% | 2517 |
| KAMNA@2004-01-02 | KAMN | 0.033% | 3.3% | 2517 |
| BANR@2004-01-02 | BANR | 0.032% | 3.2% | 2198 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-08 | NGHC@2014-02-20 | NGHC | -0.00345 | 65.8% | -0.2272% | -2.3% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00201 | 71.5% | 0.1440% | 1.5% |  |
| 2020-04-30 | LORL@2005-12-08 | LORL | 0.00567 | 24.8% | 0.1404% | 1.4% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | 0.00516 | -26.2% | -0.1353% | -1.4% |  |
| 2014-11-07 | STAY@2013-11-13 | STAY | -0.00563 | -21.5% | 0.1208% | 1.2% |  |
| 2020-03-17 | CWT@2004-01-02 | CWT | -0.00405 | 29.4% | -0.1189% | -1.2% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00224 | 51.2% | -0.1147% | -1.2% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | 0.00284 | -39.7% | -0.1127% | -1.1% |  |
| 2020-04-06 | LEVI@2019-03-21 | LEVI | 0.00748 | 15.0% | 0.1124% | 1.1% |  |
| 2016-02-24 | JBTw@2008-07-18 | JBT | 0.00598 | 18.0% | 0.1078% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 105% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.66% against 0.68%).
- Against the market: long side 0.53% a year (Sharpe 0.18), short side 0.15% (Sharpe 0.05; positive = its names lagged the market); long share 78%. Raw: long 8.42%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.10% | 0.09 | 0.41 |
| mid | 23% | 0.16% | 0.20 | 0.28 |
| high | 62% | 0.42% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAON@2004-01-02 | AAON | -0.044% | -6.4% | 2027 |
| FFBC@2004-01-02 | FFBC | 0.042% | 6.1% | 2517 |
| AMTD@2004-01-02 |  | -0.042% | -6.1% | 1756 |
| CVI@2007-10-23 | CVI | -0.042% | -6.1% | 835 |
| CNA@2004-01-02 | CNA | 0.039% | 5.8% | 2517 |
| PPL@2004-01-02 | PPL | 0.038% | 5.6% | 2322 |
| HOLI@2008-08-01 | HOLI | 0.037% | 5.5% | 507 |
| EIG@2007-01-31 | EIG | 0.037% | 5.4% | 1924 |
| CEY@2004-01-02 | FIS | 0.037% | 5.4% | 2002 |
| SIGI@2004-01-02 | SIGI | 0.036% | 5.3% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00440 | 71.5% | 0.3145% | 4.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00288 | 69.6% | 0.2006% | 2.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00259 | 62.9% | -0.1632% | -2.4% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00264 | 51.2% | -0.1352% | -2.0% |  |
| 2021-11-01 | LAUR@2017-02-01 | LAUR | 0.00285 | -41.7% | -0.1187% | -1.7% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | 0.00273 | -42.6% | -0.1164% | -1.7% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00295 | -38.6% | 0.1141% | 1.7% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00251 | -45.3% | 0.1139% | 1.7% |  |
| 2017-06-02 | CKH@2004-01-02 | CKH | 0.00286 | -39.7% | -0.1136% | -1.7% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00240 | 47.2% | -0.1132% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **20,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
