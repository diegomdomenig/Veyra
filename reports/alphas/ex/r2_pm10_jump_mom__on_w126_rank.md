# r2_pm10_jump_mom__on_w126_rank

Overnight jumps of the last six months, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -227% / 12% / 35% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.24 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.62 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.42 |
| residual Sharpe after momentum and reversal | -0.08 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.59 |
| rank IC x 100 | 0.27 | 0.31 |
| IC t-stat | 3.24 | 3.65 |
| P&L t-stat, gross, unsmoothed | 0.44 | 1.38 |
| Sharpe, gross, best-net half-life | 0.21 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **-0.08** | 0.26 | 0.01 | 0.46 |
| unsmoothed (h0) | 0.14 | 0.03 | 0.20 | -0.05 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.16 | -0.04 | 0.03 | 0.07 | 0.65 | -0.07 | 0.21 | 0.13 | -0.18 | -0.22 | -0.23 | -0.14 | 0.18 | 0.47 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.14 | -0.67% | 0.65% | 5.2% |
| 2 | -0.37 | 0.09 | -0.59% | 0.49% | 3.9% |
| 5 | -0.35 | 0.07 | -0.56% | 0.43% | 3.4% |
| 10 | -0.31 | 0.08 | -0.50% | 0.38% | 3.0% |
| 20 | -0.23 | 0.14 | -0.37% | 0.35% | 2.8% |
| 40 | -0.14 | 0.19 | -0.24% | 0.32% | 2.5% |
| 60 | -0.10 | 0.21 | -0.18% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.26 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.23 | 0.23 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.22 | -0.57 | -0.31 | -0.96 | -0.22 | -0.57 |
| 2013 | 0.25 | 1.08 | 0.67 | 1.37 | 0.66 | 1.08 | 0.67 |
| 2014 | 0.25 | -0.35 | -0.72 | -0.06 | -0.71 | -0.35 | -0.72 |
| 2015 | 0.67 | 0.71 | 0.45 | 0.34 | -0.22 | 0.71 | 0.45 |
| 2016 | -0.09 | -2.28 | -2.61 | -2.09 | -2.68 | -2.28 | -2.61 |
| 2017 | 0.54 | 0.64 | 0.35 | 1.06 | 0.48 | 0.64 | 0.35 |
| 2018 | 0.21 | 0.40 | 0.07 | 0.37 | -0.25 | 0.40 | 0.07 |
| 2019 | -0.06 | -0.58 | -0.89 | -0.54 | -1.06 | -0.58 | -0.89 |
| 2020 | 0.04 | -0.38 | -0.66 | -0.60 | -1.07 | -0.38 | -0.66 |
| 2021 | 0.76 | 3.13 | 2.80 | 2.37 | 1.83 | 3.13 | 2.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -227% of the gross P&L (12% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.31% against 0.37%).
- Against the market: long side 0.33% a year (Sharpe 0.31), short side 0.08% (Sharpe 0.08; positive = its names lagged the market); long share 81%. Raw: long 8.15%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.13% | -0.17 | 0.34 |
| mid | 24% | 0.09% | 0.09 | 0.34 |
| high | 110% | 0.41% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.068% | 18.3% | 2285 |
| MRNA@2018-12-07 | MRNA | 0.048% | 13.0% | 525 |
| NVAX@2004-01-02 | NVAX | 0.046% | 12.4% | 985 |
| BE@2018-07-25 | BE | -0.036% | -9.8% | 547 |
| BCEI@2011-12-15 |  | 0.034% | 9.2% | 1590 |
| OMI@2004-01-02 | OMI | 0.034% | 9.2% | 2367 |
| ICPT@2004-01-02 | ICPT | -0.032% | -8.6% | 2014 |
| W@2014-10-02 | W | -0.032% | -8.5% | 1574 |
| MGNX@2013-10-10 | MGNX | -0.029% | -7.8% | 1742 |
| SODA@2010-11-03 |  | 0.028% | 7.6% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00100 | 281.1% | -0.2815% | -7.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00131 | 199.7% | 0.2607% | 7.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00153 | 140.1% | 0.2137% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00147 | 145.0% | 0.2127% | 5.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1782% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1779% | -4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00159 | 95.2% | 0.1515% | 4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00102 | 146.0% | 0.1484% | 4.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1454% | -3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00136 | 96.0% | -0.1301% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -338% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.18% against 0.23%).
- Against the market: long side 0.40% a year (Sharpe 0.46), short side -0.13% (Sharpe -0.15; positive = its names lagged the market); long share 151%. Raw: long 8.21%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 0.22% | 0.31 | 0.33 |
| mid | -36% | -0.08% | -0.10 | 0.34 |
| high | 39% | 0.09% | 0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 26.8% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.050% | -21.9% | 1972 |
| MGNX@2013-10-10 | MGNX | -0.030% | -13.0% | 1742 |
| BE@2018-07-25 | BE | -0.029% | -12.9% | 547 |
| BCEI@2011-12-15 |  | 0.028% | 12.5% | 1590 |
| MRNA@2018-12-07 | MRNA | 0.028% | 12.4% | 525 |
| BOOT@2014-10-30 | BOOT | 0.028% | 12.1% | 1471 |
| YELL@2004-01-02 | YRCW | -0.027% | -11.7% | 1386 |
| NCLH@2013-01-18 | NCLH | 0.025% | 11.2% | 2014 |
| CIR@2004-01-02 | CIR | -0.025% | -11.1% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2404% | -10.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00081 | 295.4% | -0.2395% | -10.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00102 | 199.7% | 0.2047% | 9.0% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00066 | 281.1% | -0.1848% | -8.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00159 | 103.9% | 0.1653% | 7.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1636% | 7.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00097 | 151.2% | 0.1459% | 6.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1459% | 6.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00078 | 170.8% | -0.1329% | -5.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00096 | 134.8% | 0.1290% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.29 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
