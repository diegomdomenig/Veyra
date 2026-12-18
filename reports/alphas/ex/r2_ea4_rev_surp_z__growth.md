# r2_ea4_rev_surp_z__growth

EA4 main score on releases by fast growers (year-on-year revenue growth of the reported quarter at least 15%; catalogue: stronger there).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.71** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.59 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.74 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 20% / 25% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.77 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.03 | 0.00 |
| residual Sharpe after momentum and reversal | 0.59 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.80 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 2.75 | 3.38 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.01 |
| Sharpe, gross, best-net half-life | 0.71 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.71 | **0.59** | 0.26 | 0.01 | 0.24 |
| unsmoothed (h0) | -0.03 | -0.12 | 0.19 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.13 | 0.06 | -0.09 | 0.07 | 0.46 | -0.03 | 0.29 | 0.09 | -0.26 | -0.24 | -0.22 | -0.19 | 0.18 | 0.28 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.03 | -2.49% | 2.18% | 17.3% |
| 2 | -0.52 | 0.06 | -1.38% | 1.31% | 10.4% |
| 5 | -0.21 | 0.24 | -0.52% | 0.87% | 6.9% |
| 10 | 0.12 | 0.47 | 0.29% | 0.62% | 5.0% |
| 20 | 0.34 | 0.64 | 0.82% | 0.49% | 3.9% |
| 40 | 0.45 | 0.71 | 1.06% | 0.41% | 3.2% |
| 60 | 0.46 | 0.71 | 1.07% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.21 | 0.16 | 0.18 | 0.20 | 0.21 | 0.22 | 0.22 | 0.20 | 0.19 | 0.19 | 0.19 | 0.17 | 0.19 | 0.17 | 0.19 | 0.15 | 0.18 | 0.16 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.24 | 0.59 | 0.21 | 0.92 | 0.03 | 0.60 | 0.23 |
| 2014 | 0.05 | 1.43 | 1.12 | -0.21 | -1.17 | 1.43 | 1.13 |
| 2015 | 0.21 | 0.96 | 0.71 | 0.82 | 0.04 | 0.87 | 0.62 |
| 2016 | 0.15 | -0.24 | -0.50 | -0.25 | -1.10 | -0.28 | -0.54 |
| 2017 | -0.04 | 1.20 | 0.91 | -0.89 | -1.80 | 1.35 | 1.07 |
| 2018 | 0.11 | 1.88 | 1.58 | -0.03 | -1.12 | 1.79 | 1.52 |
| 2019 | 0.06 | -0.35 | -0.60 | -0.70 | -1.43 | -0.22 | -0.46 |
| 2020 | 0.35 | 0.70 | 0.47 | 0.37 | -0.27 | 0.59 | 0.36 |
| 2021 | 0.36 | 1.07 | 0.75 | -0.43 | -1.31 | 1.06 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.71

- Top 1% of name-days: -38% of the gross P&L (20% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.71% against 1.70%).
- Against the market: long side 1.81% a year (Sharpe 0.55), short side -0.14% (Sharpe -0.06; positive = its names lagged the market); long share 108%. Raw: long 8.58%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.60% | 0.45 | 0.28 |
| mid | 20% | 0.34% | 0.24 | 0.33 |
| high | 44% | 0.75% | 0.60 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.138% | -8.1% | 336 |
| SHOP@2015-05-21 | SHOP | 0.128% | 7.5% | 1363 |
| Z@2011-07-20 | Z | 0.123% | 7.2% | 2236 |
| HUBS@2014-10-09 | HUBS | 0.105% | 6.2% | 1549 |
| FIVN@2014-04-04 | FIVN | 0.099% | 5.8% | 1226 |
| ROKU@2017-09-28 | ROKU | 0.097% | 5.7% | 791 |
| EXEL@2004-01-02 | EXEL | 0.090% | 5.3% | 1525 |
| VEEV@2013-10-16 | VEEV | 0.083% | 4.9% | 1786 |
| AGIO@2013-07-24 | AGIO | -0.080% | -4.7% | 1864 |
| SBNY@2004-03-23 | SBNY | -0.080% | -4.7% | 2190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00249 | 230.9% | 0.5759% | 3.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00368 | 120.1% | -0.4421% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00331 | 130.4% | 0.4312% | 2.5% |  |
| 2013-02-21 | PAY@2005-04-29 | PAY | -0.00970 | -42.8% | 0.4150% | 2.4% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00627 | 65.2% | -0.4087% | -2.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00402 | 92.4% | 0.3718% | 2.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00521 | 65.4% | 0.3410% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00203 | 168.1% | -0.3407% | -2.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00409 | -81.4% | 0.3325% | 2.0% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00188 | 172.2% | 0.3245% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1507% of the gross P&L (15% of the absolute contributions); top 10 names: -160%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against -0.08%).
- Against the market: long side 1.04% a year (Sharpe 0.26), short side -1.13% (Sharpe -0.33; positive = its names lagged the market); long share -1106%. Raw: long 7.81%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -309% | 0.26% | 0.14 | 0.26 |
| mid | 1077% | -0.89% | -0.43 | 0.32 |
| high | -668% | 0.55% | 0.30 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HQY@2014-07-31 | HQY | 0.247% | -297.7% | 840 |
| NMBL@2013-12-13 | NMBL | 0.139% | -167.5% | 336 |
| BOX@2015-01-23 | BOX | -0.131% | 158.3% | 630 |
| FRC@2010-12-09 | FRC | -0.128% | 154.9% | 914 |
| TWST@2018-10-31 | TWST | 0.128% | -154.9% | 306 |
| BLNK@2018-02-14 | BLNK | -0.128% | 154.1% | 223 |
| FRO@2004-01-02 | FRO | 0.123% | -148.0% | 294 |
| HSTM@2004-01-02 | HSTM | -0.119% | 143.1% | 588 |
| CONN@2004-01-02 | CONN | 0.117% | -140.6% | 331 |
| THO@2004-01-02 | THO | -0.114% | 138.0% | 646 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00729 | 120.1% | -0.8760% | 105.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00473 | 170.8% | -0.8078% | 97.6% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.02738 | 28.3% | 0.7744% | -93.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00394 | 172.2% | 0.6794% | -82.1% |  |
| 2014-10-10 | AVGO@2009-08-06 | AVGO | -0.05533 | -11.5% | 0.6344% | -76.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00409 | 151.2% | -0.6180% | 74.7% |  |
| 2016-07-11 | CHRS@2014-11-06 | CHRS | 0.02251 | 27.4% | 0.6156% | -74.4% |  |
| 2015-07-14 | AMBA@2012-10-10 | AMBA | 0.06799 | 8.4% | 0.5712% | -69.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00812 | 65.4% | 0.5308% | -64.1% |  |
| 2018-10-10 | DSW@2005-06-29 | DSW | 0.04136 | -12.8% | -0.5278% | 63.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.13 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **30,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
