# r2_al62_tech_peer_momentum__ctrl_clu15

AL62 control: PA5 statistical-cluster lead at 15:30, the leave-one-out cluster mean of the partial-day PCA residual (close of t-1 to 15:30 of t), residual on the company's own partial-day industry-adjusted return, on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 190% / 17% / 7% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -3.63 |
| annual return, net of 5 bps | -1.94% |
| daily turnover | 19.5% |
| cost-model cost a year | 10.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / -1.78% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.07 |
| residual Sharpe after momentum and reversal | 0.26 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.22 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.52 | -0.25 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.25 |
| Sharpe, gross, best-net half-life | 0.30 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.26** | 0.08 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.20 | 0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.04 | 0.03 | -0.07 | -0.02 | 0.12 | 0.02 | 0.08 | 0.05 | -0.08 | -0.06 | -0.06 | -0.01 | 0.09 | 0.03 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.56 | -0.14 | -17.39% | 16.84% | 133.7% |
| 2 | -4.68 | 0.00 | -10.33% | 10.09% | 80.0% |
| 5 | -3.15 | 0.04 | -7.07% | 6.91% | 54.9% |
| 10 | -2.23 | 0.11 | -5.09% | 5.09% | 40.4% |
| 20 | -1.47 | 0.24 | -3.41% | 3.73% | 29.6% |
| 40 | -0.96 | 0.30 | -2.35% | 2.82% | 22.4% |
| 60 | -0.76 | 0.30 | -1.94% | 2.45% | 19.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.01 | -0.04 | -0.08 | 0.06 | -0.18 | -0.03 | -0.03 | -0.07 | 0.08 | -0.06 | -0.06 | 0.08 | -0.23 | 0.12 | -0.04 | 0.07 | -0.05 | -0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.36 | -1.71 | -0.46 | -11.36 | -0.36 | -1.71 |
| 2013 | 0.42 | -0.28 | -1.46 | -0.42 | -11.56 | -0.28 | -1.46 |
| 2014 | 0.10 | 0.24 | -0.78 | 0.43 | -9.28 | 0.24 | -0.78 |
| 2015 | -0.04 | 2.28 | 1.29 | 0.11 | -9.57 | 2.28 | 1.29 |
| 2016 | -0.02 | 0.69 | -0.43 | 1.11 | -7.20 | 0.69 | -0.43 |
| 2017 | 0.14 | 1.63 | 0.46 | 0.21 | -8.53 | 1.63 | 0.46 |
| 2018 | -0.21 | -0.29 | -1.40 | -0.66 | -9.78 | -0.29 | -1.40 |
| 2019 | 0.09 | -0.64 | -1.80 | 0.37 | -7.80 | -0.64 | -1.80 |
| 2020 | -0.86 | 0.42 | -0.46 | -1.81 | -7.83 | 0.42 | -0.46 |
| 2021 | -0.09 | -0.77 | -1.69 | 0.18 | -6.78 | -0.77 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: 190% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.63% against 0.76%).
- Against the market: long side 2.52% a year (Sharpe 0.79), short side -1.78% (Sharpe -0.61; positive = its names lagged the market); long share 343%. Raw: long 10.39%, short -9.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.68% | 0.42 | 0.27 |
| mid | 13% | 0.10% | 0.06 | 0.31 |
| high | -2% | -0.01% | -0.01 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.189% | 24.8% | 1593 |
| CARA@2014-01-31 | CARA | 0.154% | 20.2% | 799 |
| TNDM@2013-11-14 | TNDM | -0.143% | -18.8% | 900 |
| PBYI@2012-10-19 | PBYI | -0.143% | -18.7% | 1911 |
| WFR@2004-01-02 | SUNE | 0.116% | 15.2% | 668 |
| SNTA@2007-02-06 | MDGL | -0.107% | -14.0% | 1296 |
| FGEN@2014-11-14 | FGEN | -0.105% | -13.7% | 1551 |
| MRNA@2018-12-07 | MRNA | -0.104% | -13.7% | 522 |
| SPWRA@2008-09-30 | SPWR | 0.103% | 13.5% | 2330 |
| PTLA@2013-05-22 |  | 0.098% | 12.8% | 1425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01788 | 86.9% | 1.5528% | 20.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00516 | 295.4% | -1.5237% | -20.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00559 | 168.1% | 0.9389% | 12.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.01787 | 43.1% | -0.7697% | -10.1% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.02314 | 27.9% | 0.6449% | 8.5% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.02653 | -22.6% | 0.5984% | 7.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00393 | 145.0% | -0.5704% | -7.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01468 | 37.5% | 0.5503% | 7.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00421 | 130.0% | 0.5471% | 7.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00690 | 76.3% | -0.5266% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 139% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against -0.29%).
- Against the market: long side 1.42% a year (Sharpe 0.51), short side -1.72% (Sharpe -0.61; positive = its names lagged the market); long share -482%. Raw: long 9.31%, short -9.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.02% | -0.02 | 0.25 |
| mid | 15% | -0.05% | -0.04 | 0.31 |
| high | 78% | -0.23% | -0.20 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.098% | -33.4% | 1502 |
| AVII@2004-01-02 | SRPT | -0.084% | 28.6% | 2285 |
| LZB@2004-01-02 | LZB | 0.072% | -24.6% | 2517 |
| CLDR@2017-04-28 |  | -0.068% | 23.3% | 863 |
| PI@2016-07-21 | PI | 0.068% | -23.3% | 1110 |
| PTCT@2013-06-20 | PTCT | 0.067% | -22.9% | 1813 |
| OSK@2004-01-02 | OSK | -0.066% | 22.3% | 2496 |
| SNTA@2007-02-06 | MDGL | -0.065% | 22.1% | 1251 |
| CTMX@2015-10-08 | CTMX | -0.063% | 21.4% | 884 |
| EPZM@2013-05-31 | EPZM | 0.062% | -21.1% | 1782 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00257 | 295.4% | -0.7596% | 25.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00311 | 168.1% | 0.5223% | -17.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00258 | 193.5% | -0.4987% | 17.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00211 | 170.8% | -0.3599% | 12.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00253 | 119.6% | -0.3022% | 10.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00344 | 86.9% | 0.2992% | -10.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00348 | 83.4% | -0.2900% | 9.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00301 | 95.1% | -0.2857% | 9.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00281 | 96.0% | -0.2698% | 9.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00297 | 89.7% | -0.2663% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.08 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **56,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
