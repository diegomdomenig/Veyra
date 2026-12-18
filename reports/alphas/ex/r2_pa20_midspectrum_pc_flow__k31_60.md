# r2_pa20_midspectrum_pc_flow__k31_60

PA20 on PCs 31-60 only (catalogue: weaker).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 17% / 33% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -2.91 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 13.5% |
| cost-model cost a year | 5.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.23 |
| residual Sharpe after momentum and reversal | 0.36 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.28 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.23 | 0.14 |
| P&L t-stat, gross, unsmoothed | -0.88 | -0.78 |
| Sharpe, gross, best-net half-life | 0.29 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.36** | 0.13 | -0.11 | 0.16 |
| unsmoothed (h0) | -0.28 | -0.10 | -0.00 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.03 | 0.02 | -0.04 | -0.05 | 0.31 | 0.20 | 0.06 | 0.17 | -0.10 | -0.16 | -0.11 | -0.12 | 0.04 | 0.16 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.29 | -0.28 | -12.26% | 11.64% | 92.4% |
| 2 | -5.44 | -0.47 | -8.12% | 7.18% | 57.0% |
| 5 | -3.78 | -0.40 | -5.85% | 4.98% | 39.5% |
| 10 | -2.78 | -0.30 | -4.37% | 3.65% | 29.0% |
| 20 | -1.85 | -0.05 | -2.99% | 2.66% | 21.1% |
| 40 | -1.12 | 0.17 | -1.94% | 1.97% | 15.7% |
| 60 | -0.78 | 0.29 | -1.42% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.06 | 0.00 | -0.02 | -0.06 | -0.04 | -0.01 | -0.04 | 0.06 | 0.04 | -0.01 | -0.01 | 0.04 | 0.07 | 0.11 | 0.02 | 0.01 | 0.02 | -0.10 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.23 | -1.58 | -0.58 | -12.21 | -0.23 | -1.58 |
| 2013 | 0.12 | 1.59 | 0.40 | 0.40 | -12.04 | 1.59 | 0.40 |
| 2014 | 0.12 | 0.51 | -0.38 | -0.03 | -10.97 | 0.51 | -0.38 |
| 2015 | 0.05 | 0.85 | -0.34 | 0.22 | -9.68 | 0.85 | -0.34 |
| 2016 | -0.02 | -1.98 | -3.40 | -0.65 | -9.29 | -1.98 | -3.40 |
| 2017 | -0.07 | 0.55 | -0.81 | -0.15 | -10.14 | 0.55 | -0.81 |
| 2018 | -0.23 | 2.14 | 1.06 | -1.10 | -11.00 | 2.14 | 1.06 |
| 2019 | 0.20 | -0.69 | -1.76 | 1.05 | -8.66 | -0.69 | -1.76 |
| 2020 | -0.19 | -0.02 | -0.87 | -1.53 | -7.45 | -0.02 | -0.87 |
| 2021 | 0.13 | -0.01 | -0.90 | 0.33 | -7.29 | -0.01 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -95% of the gross P&L (17% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.49% against 0.52%).
- Against the market: long side 0.30% a year (Sharpe 0.20), short side 0.22% (Sharpe 0.16; positive = its names lagged the market); long share 57%. Raw: long 8.17%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 125% | 0.65% | 0.62 | 0.36 |
| mid | 41% | 0.21% | 0.18 | 0.34 |
| high | -66% | -0.34% | -0.40 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.186% | 35.6% | 2013 |
| DVAX@2004-02-19 | DVAX | 0.057% | 10.9% | 996 |
| MRTX@2013-07-15 | MRTX | 0.056% | 10.7% | 1107 |
| SDRL@2010-04-15 | SDRL | 0.048% | 9.1% | 1150 |
| ATOS@2012-11-08 | ATOS | -0.047% | -8.9% | 17 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 8.7% | 2330 |
| SRNE@2013-10-25 | SRNE | -0.045% | -8.6% | 875 |
| TWST@2018-10-31 | TWST | -0.044% | -8.5% | 459 |
| CLN@2004-01-02 | CLSN | -0.043% | -8.2% | 20 |
| SNTA@2007-02-06 | MDGL | -0.043% | -8.1% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00579 | 281.1% | 1.6285% | 31.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00164 | 295.4% | -0.4857% | -9.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00585 | 68.6% | 0.4014% | 7.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00415 | -81.2% | -0.3367% | -6.4% | yes |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00762 | 43.1% | -0.3282% | -6.3% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00671 | 47.2% | 0.3163% | 6.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00721 | -42.5% | 0.3064% | 5.9% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00734 | 37.8% | 0.2774% | 5.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00189 | 145.0% | -0.2744% | -5.3% |  |
| 2021-02-11 | MVIS@2004-01-02 | MVIS | 0.00851 | 30.8% | 0.2619% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 145% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.32% against -0.37%).
- Against the market: long side -0.28% a year (Sharpe -0.27), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 77%. Raw: long 7.60%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | 0.31% | 0.37 | 0.35 |
| mid | 102% | -0.38% | -0.43 | 0.34 |
| high | 83% | -0.30% | -0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.044% | -12.1% | 955 |
| MGNX@2013-10-10 | MGNX | -0.042% | 11.5% | 1501 |
| TSRO@2012-06-28 | TSRO | 0.038% | -10.5% | 1363 |
| PBYI@2012-10-19 | PBYI | -0.035% | 9.6% | 1950 |
| CUTR@2004-03-31 | CUTR | -0.032% | 8.8% | 1005 |
| IRWD@2010-02-03 | IRWD | -0.032% | 8.8% | 2517 |
| XONE@2013-02-07 |  | 0.031% | -8.4% | 1180 |
| OSTK@2004-01-02 | OSTK | 0.030% | -8.2% | 2171 |
| WATT@2014-03-28 | WATT | -0.030% | 8.2% | 668 |
| CVNA@2017-04-28 | CVNA | -0.029% | 8.0% | 900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00070 | 295.4% | -0.2077% | 5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.2002% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00080 | 230.9% | -0.1857% | 5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1731% | 4.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1653% | 4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00110 | 130.4% | -0.1441% | 3.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1392% | 3.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00114 | 120.1% | 0.1366% | -3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00106 | 124.5% | -0.1321% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1317% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.01 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **36,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
