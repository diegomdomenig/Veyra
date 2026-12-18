# r2_xs51_insider_vs_short__ctr_agree_z

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), 40) times (1 + 2 max(-SHT, 0)) (the agreement reading: insider buys where shorts are few); position inputs where at least half the universe has u (2018 on), flow inputs before; z-scored.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 22% / 43% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0039 / -1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.63 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.63 |
| residual Sharpe after momentum and reversal | 0.90 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.56 |
| rank IC x 100 | 0.53 | -0.04 |
| IC t-stat | 3.33 | -0.38 |
| P&L t-stat, gross, unsmoothed | 2.15 | 1.88 |
| Sharpe, gross, best-net half-life | 0.88 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.90** | 0.08 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.73 | 0.82 | 0.05 | -0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.17 | -0.02 | -0.05 | 0.09 | 0.19 | 0.08 | 0.15 | -0.01 | -0.16 | -0.17 | -0.25 | -0.17 | 0.14 | 0.12 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.73 | -0.09% | 1.29% | 10.2% |
| 2 | 0.04 | 0.66 | 0.08% | 0.94% | 7.4% |
| 5 | 0.11 | 0.65 | 0.21% | 0.77% | 6.1% |
| 10 | 0.25 | 0.73 | 0.46% | 0.62% | 4.9% |
| 20 | 0.43 | 0.84 | 0.76% | 0.49% | 3.9% |
| 40 | 0.51 | 0.88 | 0.89% | 0.39% | 3.1% |
| 60 | 0.53 | 0.88 | 0.92% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.54 | 0.52 | 0.51 | 0.52 | 0.50 | 0.49 | 0.51 | 0.51 | 0.52 | 0.51 | 0.52 | 0.53 | 0.52 | 0.55 | 0.55 | 0.55 | 0.57 | 0.58 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 0.82 | 0.53 | 1.25 | 0.56 | 0.82 | 0.53 |
| 2013 | 0.38 | -0.48 | -0.91 | -0.76 | -1.72 | -0.48 | -0.91 |
| 2014 | 1.21 | 0.54 | 0.06 | -0.67 | -1.66 | 0.54 | 0.06 |
| 2015 | 0.70 | 0.72 | 0.37 | 0.80 | -0.06 | 0.72 | 0.37 |
| 2016 | -0.24 | 1.46 | 1.08 | 0.69 | -0.01 | 1.46 | 1.08 |
| 2017 | 0.44 | 1.21 | 0.85 | 1.65 | 0.81 | 1.21 | 0.85 |
| 2018 | 0.05 | 0.42 | 0.03 | 0.06 | -0.86 | 0.42 | 0.03 |
| 2019 | 0.43 | 2.25 | 1.93 | 1.85 | 1.06 | 2.25 | 1.93 |
| 2020 | 0.14 | 1.81 | 1.51 | 2.24 | 1.65 | 1.81 | 1.51 |
| 2021 | 1.50 | -0.67 | -1.03 | -0.79 | -1.55 | -0.67 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 174% of the gross P&L (22% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.34% against 1.52%).
- Against the market: long side 1.06% a year (Sharpe 0.66), short side 0.46% (Sharpe 0.27; positive = its names lagged the market); long share 70%. Raw: long 8.94%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.68% | 0.53 | 0.33 |
| mid | 1% | 0.02% | 0.01 | 0.29 |
| high | 54% | 0.82% | 0.81 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.183% | 12.0% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.111% | 7.3% | 336 |
| OPK@2007-06-13 | OPK | 0.097% | 6.3% | 1321 |
| MDCO@2004-01-02 |  | 0.095% | 6.2% | 2034 |
| MNK@2013-07-01 | MNK | 0.089% | 5.9% | 1302 |
| ITCI@2014-01-31 | ITCI | 0.086% | 5.6% | 1595 |
| TDG@2006-03-15 | TDG | 0.079% | 5.2% | 2517 |
| ORI@2004-01-02 | ORI | -0.078% | -5.1% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.078% | 5.1% | 568 |
| CAS@2004-01-02 | CAS | -0.076% | -5.0% | 794 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00835 | 199.7% | 1.6671% | 11.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00370 | 193.5% | 0.7160% | 4.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00588 | -81.2% | -0.4772% | -3.1% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00407 | 87.7% | 0.3567% | 2.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00726 | 47.8% | -0.3473% | -2.3% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00574 | -54.9% | 0.3149% | 2.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00618 | -49.8% | -0.3075% | -2.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00607 | 45.9% | 0.2788% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00245 | 112.2% | 0.2743% | 1.8% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00536 | -50.5% | 0.2706% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 137% of the gross P&L (30% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.39% against 1.45%).
- Against the market: long side 0.97% a year (Sharpe 0.47), short side 0.48% (Sharpe 0.23; positive = its names lagged the market); long share 67%. Raw: long 8.85%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.06% | 0.74 | 0.32 |
| mid | 13% | 0.19% | 0.12 | 0.29 |
| high | 14% | 0.20% | 0.17 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.138% | 9.5% | 1302 |
| AVII@2004-01-02 | SRPT | 0.127% | 8.8% | 2328 |
| REXX@2007-07-25 | REXX | -0.113% | -7.8% | 839 |
| KOD@2018-10-04 | KOD | 0.094% | 6.5% | 504 |
| MDCO@2004-01-02 |  | 0.092% | 6.3% | 2034 |
| MTDR@2012-02-02 | MTDR | -0.075% | -5.2% | 1992 |
| AAOI@2013-09-26 | AAOI | 0.074% | 5.1% | 1553 |
| TSLA@2010-06-29 | TSLA | 0.068% | 4.7% | 2517 |
| FAST@2004-01-02 | FAST | -0.067% | -4.7% | 2517 |
| EPZM@2013-05-31 | EPZM | -0.065% | -4.5% | 1784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00747 | 199.7% | 1.4921% | 10.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00667 | 67.6% | 0.4510% | 3.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00720 | -62.3% | -0.4483% | -3.1% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01928 | 18.1% | 0.3496% | 2.4% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00778 | -44.1% | -0.3430% | -2.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00303 | 95.1% | 0.2879% | 2.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.00790 | 35.7% | 0.2818% | 1.9% |  |
| 2017-02-03 | MDCO@2004-01-02 | MDCO | 0.01337 | 20.9% | 0.2800% | 1.9% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00598 | 46.6% | 0.2787% | 1.9% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | -0.01160 | -23.3% | 0.2707% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.31 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **66,761**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
