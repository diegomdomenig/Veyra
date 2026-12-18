# r2_pm10_jump_mom__on_w126_rank

Overnight jumps of the last six months, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -193% / 12% / 31% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | 0.41 |
| residual Sharpe after momentum and reversal | -0.06 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.61 |
| rank IC x 100 | 0.26 | 0.31 |
| IC t-stat | 3.21 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.40 | 1.33 |
| Sharpe, gross, best-net half-life | 0.23 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **-0.06** | 0.27 | 0.01 | 0.47 |
| unsmoothed (h0) | 0.13 | 0.01 | 0.21 | -0.05 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.18 | -0.03 | 0.02 | 0.06 | 0.66 | -0.07 | 0.21 | 0.14 | -0.23 | -0.23 | -0.22 | -0.21 | 0.16 | 0.48 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.13 | -0.70% | 0.65% | 5.2% |
| 2 | -0.37 | 0.10 | -0.58% | 0.49% | 3.9% |
| 5 | -0.34 | 0.09 | -0.54% | 0.43% | 3.4% |
| 10 | -0.28 | 0.11 | -0.46% | 0.38% | 3.0% |
| 20 | -0.20 | 0.16 | -0.33% | 0.35% | 2.8% |
| 40 | -0.12 | 0.22 | -0.20% | 0.32% | 2.5% |
| 60 | -0.08 | 0.23 | -0.14% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.26 | 0.24 | 0.23 | 0.22 | 0.23 | 0.23 | 0.22 | 0.21 | 0.22 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.22 | 0.23 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.23 | -0.58 | -0.30 | -0.94 | -0.23 | -0.58 |
| 2013 | 0.24 | 1.00 | 0.59 | 1.19 | 0.49 | 1.00 | 0.59 |
| 2014 | 0.23 | -0.45 | -0.83 | -0.19 | -0.85 | -0.45 | -0.83 |
| 2015 | 0.70 | 0.86 | 0.60 | 0.50 | -0.05 | 0.86 | 0.60 |
| 2016 | -0.05 | -2.17 | -2.50 | -1.98 | -2.57 | -2.17 | -2.50 |
| 2017 | 0.52 | 0.54 | 0.25 | 0.97 | 0.39 | 0.54 | 0.25 |
| 2018 | 0.20 | 0.38 | 0.06 | 0.39 | -0.23 | 0.38 | 0.06 |
| 2019 | -0.11 | -0.53 | -0.83 | -0.61 | -1.14 | -0.53 | -0.83 |
| 2020 | 0.05 | -0.30 | -0.58 | -0.62 | -1.09 | -0.30 | -0.58 |
| 2021 | 0.70 | 3.26 | 2.93 | 2.38 | 1.84 | 3.26 | 2.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: -193% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.34% against 0.42%).
- Against the market: long side 0.39% a year (Sharpe 0.36), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 86%. Raw: long 8.23%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.14% | -0.18 | 0.34 |
| mid | 33% | 0.14% | 0.14 | 0.34 |
| high | 101% | 0.42% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | 16.6% | 2285 |
| MRNA@2018-12-07 | MRNA | 0.049% | 11.7% | 525 |
| NVAX@2004-01-02 | NVAX | 0.047% | 11.2% | 985 |
| BE@2018-07-25 | BE | -0.037% | -8.8% | 547 |
| BCEI@2011-12-15 |  | 0.035% | 8.3% | 1590 |
| OMI@2004-01-02 | OMI | 0.034% | 8.0% | 2367 |
| ICPT@2012-10-11 | ICPT | -0.033% | -7.8% | 2014 |
| W@2014-10-02 | W | -0.031% | -7.5% | 1574 |
| MGNX@2013-10-10 | MGNX | -0.029% | -7.0% | 1742 |
| SODA@2010-11-03 |  | 0.028% | 6.7% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2857% | -6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00123 | 199.7% | 0.2448% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00146 | 145.0% | 0.2115% | 5.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00148 | 140.1% | 0.2079% | 5.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1802% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1784% | 4.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00161 | 95.2% | 0.1528% | 3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1461% | 3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1459% | -3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00134 | 96.0% | -0.1289% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -434% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.15% against 0.20%).
- Against the market: long side 0.38% a year (Sharpe 0.44), short side -0.14% (Sharpe -0.17; positive = its names lagged the market); long share 161%. Raw: long 8.22%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.16% | 0.22 | 0.33 |
| mid | -27% | -0.05% | -0.07 | 0.34 |
| high | 48% | 0.10% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.062% | 30.3% | 2285 |
| PBYI@2012-10-19 | PBYI | -0.053% | -26.0% | 1951 |
| MGNX@2013-10-10 | MGNX | -0.030% | -14.8% | 1742 |
| BE@2018-07-25 | BE | -0.029% | -14.5% | 547 |
| MRNA@2018-12-07 | MRNA | 0.028% | 13.9% | 525 |
| BCEI@2011-12-15 |  | 0.028% | 13.9% | 1590 |
| BOOT@2014-10-30 | BOOT | 0.028% | 13.6% | 1471 |
| YELL@2004-01-02 | YRCW | -0.027% | -13.4% | 1386 |
| NCLH@2013-01-18 | NCLH | 0.026% | 12.7% | 2014 |
| CIR@2004-01-02 | CIR | -0.025% | -12.3% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2430% | -12.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2301% | -11.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1921% | 9.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1873% | -9.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00161 | 103.9% | 0.1672% | 8.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1640% | 8.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00095 | 151.2% | 0.1436% | 7.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00102 | 140.1% | 0.1427% | 7.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1314% | 6.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1297% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.29 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **6,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
