# r2_pm10_jump_mom__on_volconf_rank

Overnight jumps on at least 2x normal dollar volume, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.10 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -388% / 14% / 60% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.10 |
| residual Sharpe after momentum and reversal | -0.19 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.31 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.87 | 1.25 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.28 |
| Sharpe, gross, best-net half-life | 0.12 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **-0.19** | 0.31 | -0.01 | 0.51 |
| unsmoothed (h0) | -0.21 | -0.42 | 0.19 | -0.04 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.14 | 0.00 | -0.00 | 0.03 | 0.68 | -0.01 | 0.20 | 0.20 | -0.24 | -0.24 | -0.20 | -0.19 | 0.17 | 0.51 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.21 | -1.44% | 0.85% | 6.8% |
| 2 | -0.80 | -0.24 | -1.29% | 0.65% | 5.1% |
| 5 | -0.71 | -0.22 | -1.17% | 0.57% | 4.5% |
| 10 | -0.58 | -0.13 | -0.99% | 0.51% | 4.1% |
| 20 | -0.42 | -0.02 | -0.73% | 0.46% | 3.6% |
| 40 | -0.26 | 0.09 | -0.48% | 0.40% | 3.2% |
| 60 | -0.20 | 0.12 | -0.39% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.06 | 0.05 | 0.05 | 0.05 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.06 | -0.40 | -0.47 | -1.21 | -0.06 | -0.40 |
| 2013 | 0.22 | 1.29 | 0.89 | 1.04 | 0.23 | 1.29 | 0.89 |
| 2014 | 0.11 | -0.76 | -1.15 | 0.11 | -0.69 | -0.76 | -1.15 |
| 2015 | 0.34 | 0.51 | 0.21 | 0.71 | -0.01 | 0.51 | 0.21 |
| 2016 | -0.12 | -2.25 | -2.58 | -1.69 | -2.40 | -2.25 | -2.58 |
| 2017 | 0.24 | 1.07 | 0.75 | 1.11 | 0.23 | 1.07 | 0.75 |
| 2018 | 0.04 | 0.03 | -0.31 | -0.63 | -1.38 | 0.03 | -0.31 |
| 2019 | -0.32 | -0.88 | -1.18 | -0.99 | -1.64 | -0.88 | -1.18 |
| 2020 | -0.38 | -0.41 | -0.68 | -1.59 | -2.14 | -0.41 | -0.68 |
| 2021 | 0.50 | 2.77 | 2.46 | 1.16 | 0.56 | 2.77 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: -388% of the gross P&L (14% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.24%).
- Against the market: long side 0.41% a year (Sharpe 0.28), short side -0.14% (Sharpe -0.12; positive = its names lagged the market); long share 150%. Raw: long 8.25%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.10% | -0.12 | 0.32 |
| mid | 78% | 0.18% | 0.18 | 0.35 |
| high | 66% | 0.16% | 0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.063% | -26.6% | 2014 |
| GME@2004-01-02 | GME | 0.056% | 23.7% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.044% | 18.7% | 442 |
| PBYI@2012-10-19 | PBYI | -0.042% | -18.0% | 1951 |
| NVAX@2004-01-02 | NVAX | 0.041% | 17.2% | 985 |
| OMI@2004-01-02 | OMI | 0.039% | 16.6% | 2367 |
| INHX@2004-06-04 |  | 0.035% | 14.8% | 40 |
| MRNA@2018-12-07 | MRNA | 0.035% | 14.8% | 525 |
| ITCI@2014-01-31 | ITCI | -0.034% | -14.6% | 1595 |
| GNRC@2010-02-11 | GNRC | 0.032% | 13.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00193 | 281.1% | -0.5437% | -23.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00195 | 199.7% | 0.3889% | 16.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00237 | 140.1% | 0.3322% | 14.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2184% | -9.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00118 | 170.8% | -0.2021% | -8.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00084 | 193.5% | -0.1626% | -6.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00187 | 85.8% | 0.1601% | 6.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00104 | 151.2% | 0.1566% | 6.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00244 | 61.9% | 0.1510% | 6.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00114 | 130.0% | -0.1480% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 200% of the gross P&L (13% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.38% against -0.34%).
- Against the market: long side 0.10% a year (Sharpe 0.08), short side -0.43% (Sharpe -0.39; positive = its names lagged the market); long share -31%. Raw: long 7.96%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | 0.06% | 0.09 | 0.31 |
| mid | 24% | -0.08% | -0.09 | 0.35 |
| high | 94% | -0.32% | -0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | -14.7% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.048% | 14.2% | 1951 |
| SFIX@2017-11-17 | SFIX | -0.042% | 12.4% | 796 |
| TDSC@2004-01-02 | DDD | 0.039% | -11.5% | 2434 |
| VSTO@2015-02-10 | VSTO | -0.034% | 9.9% | 1491 |
| APA@2004-01-02 | APA | -0.032% | 9.4% | 2496 |
| ICPT@2012-10-11 | ICPT | -0.031% | 9.1% | 2014 |
| TWTR@2013-11-07 | TWTR | -0.029% | 8.6% | 1803 |
| PCG@2004-01-02 | PCG | -0.028% | 8.1% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.027% | -8.1% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00111 | 295.4% | -0.3271% | 9.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2980% | 8.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00113 | 199.7% | 0.2265% | -6.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00147 | 140.1% | 0.2061% | -6.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1733% | 5.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00160 | 103.9% | 0.1665% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00109 | 151.2% | 0.1649% | -4.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1293% | -3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 130.4% | -0.1269% | 3.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00142 | 84.2% | 0.1199% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **6,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
