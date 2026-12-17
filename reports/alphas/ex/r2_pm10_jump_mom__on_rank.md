# r2_pm10_jump_mom__on_rank

Overnight jumps, ranked instead of z-scored (damps extreme scores).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -210% / 13% / 39% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | 0.16 |
| residual Sharpe after momentum and reversal | -0.02 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.55 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.85 | 1.91 |
| P&L t-stat, gross, unsmoothed | -0.02 | 0.51 |
| Sharpe, gross, best-net half-life | 0.23 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **-0.02** | 0.25 | 0.00 | 0.40 |
| unsmoothed (h0) | -0.01 | -0.07 | 0.13 | -0.06 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.10 | -0.03 | 0.03 | 0.03 | 0.61 | -0.05 | 0.18 | 0.18 | -0.17 | -0.20 | -0.19 | -0.11 | 0.15 | 0.42 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.01 | -1.15% | 0.89% | 7.1% |
| 2 | -0.73 | -0.08 | -1.03% | 0.66% | 5.3% |
| 5 | -0.65 | -0.08 | -0.94% | 0.57% | 4.5% |
| 10 | -0.52 | -0.01 | -0.78% | 0.51% | 4.1% |
| 20 | -0.36 | 0.09 | -0.57% | 0.45% | 3.6% |
| 40 | -0.19 | 0.19 | -0.32% | 0.40% | 3.1% |
| 60 | -0.12 | 0.23 | -0.21% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.11 | 0.11 | 0.10 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.11 | 0.12 | 0.12 | 0.13 | 0.12 | 0.13 | 0.14 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.15 | -0.53 | 0.24 | -0.68 | -0.15 | -0.53 |
| 2013 | 0.32 | 1.61 | 1.18 | 1.98 | 1.00 | 1.61 | 1.18 |
| 2014 | 0.34 | -0.63 | -1.01 | 0.83 | -0.08 | -0.63 | -1.01 |
| 2015 | 0.49 | 0.42 | 0.12 | 0.55 | -0.28 | 0.42 | 0.12 |
| 2016 | -0.13 | -2.23 | -2.59 | -1.41 | -2.24 | -2.23 | -2.59 |
| 2017 | 0.31 | 1.12 | 0.79 | 1.13 | 0.17 | 1.12 | 0.79 |
| 2018 | -0.06 | 0.23 | -0.14 | -0.71 | -1.61 | 0.23 | -0.14 |
| 2019 | -0.32 | -0.73 | -1.06 | -1.02 | -1.81 | -0.73 | -1.06 |
| 2020 | -0.19 | -0.51 | -0.83 | -1.40 | -2.02 | -0.51 | -0.83 |
| 2021 | 0.51 | 3.38 | 3.04 | 1.06 | 0.29 | 3.38 | 3.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -210% of the gross P&L (13% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.38% against 0.41%).
- Against the market: long side 0.48% a year (Sharpe 0.45), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.29%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.11% | 0.14 | 0.33 |
| mid | 21% | 0.09% | 0.08 | 0.34 |
| high | 51% | 0.21% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | 17.1% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.060% | -14.7% | 2014 |
| NVAX@2004-01-02 | NVAX | 0.047% | 11.5% | 985 |
| MRNA@2018-12-07 | MRNA | 0.041% | 10.0% | 525 |
| INHX@2004-06-04 |  | 0.032% | 7.8% | 40 |
| CRC@2014-12-01 | CRC | -0.031% | -7.7% | 943 |
| BCEI@2011-12-15 |  | 0.031% | 7.7% | 1590 |
| BE@2018-07-25 | BE | -0.031% | -7.6% | 547 |
| OMI@2004-01-02 | OMI | 0.031% | 7.6% | 2367 |
| FLGT@2016-09-29 | FLGT | 0.031% | 7.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00194 | 281.1% | -0.5442% | -13.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00189 | 199.7% | 0.3773% | 9.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00214 | 140.1% | 0.3005% | 7.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00116 | 130.0% | -0.1507% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1502% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1495% | 3.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00130 | 103.9% | 0.1349% | 3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00077 | 170.8% | -0.1316% | -3.2% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00209 | 61.9% | 0.1291% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1284% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 6630% of the gross P&L (12% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.07% against -0.01%).
- Against the market: long side 0.26% a year (Sharpe 0.33), short side -0.26% (Sharpe -0.31; positive = its names lagged the market); long share -13845%. Raw: long 8.09%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2939% | 0.29% | 0.40 | 0.32 |
| mid | 1372% | -0.13% | -0.17 | 0.34 |
| high | 1667% | -0.16% | -0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | -500.8% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.036% | 371.3% | 1972 |
| TDSC@2004-01-02 | DDD | 0.034% | -349.9% | 2434 |
| ICPT@2004-01-02 | ICPT | -0.033% | 339.3% | 2014 |
| SFIX@2017-11-17 | SFIX | -0.029% | 299.2% | 796 |
| APA@2004-01-02 | APA | -0.029% | 298.5% | 2496 |
| VSTO@2015-02-10 | VSTO | -0.028% | 285.6% | 1491 |
| NCLH@2013-01-18 | NCLH | 0.027% | -280.8% | 2014 |
| IHP@2004-01-02 | DIN | 0.027% | -280.1% | 2517 |
| BWS@2004-01-02 | CAL | 0.025% | -253.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00105 | 281.1% | -0.2938% | 303.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2475% | 255.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2129% | -219.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00160 | 103.9% | 0.1661% | -171.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00115 | 140.1% | 0.1615% | -166.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00106 | 151.2% | 0.1597% | -164.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1515% | -156.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1373% | 141.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00068 | 146.0% | 0.0998% | -103.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00057 | 170.8% | -0.0969% | 100.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.23 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
