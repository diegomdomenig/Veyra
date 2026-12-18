# r2_sh4_svr_trend__s63_vw

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), the short window's mean is the volume-weighted Q_63.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.92 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.89 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.89 |
| residual Sharpe after momentum and reversal | 0.92 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.03 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 2.81 | 2.45 |
| P&L t-stat, gross, unsmoothed | 3.22 | 2.83 |
| Sharpe, gross, best-net half-life | 1.02 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.41 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.02 | **0.92** | 0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 1.00 | 0.90 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | -0.09 | -0.04 | 0.05 | -0.06 | 0.02 | -0.13 | -0.07 | 0.15 | -0.05 | 0.03 | 0.02 | 0.04 | 0.01 | 0.07 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 1.00 | 0.06% | 0.87% | 6.9% |
| 2 | 0.18 | 0.89 | 0.21% | 0.58% | 4.6% |
| 5 | 0.21 | 0.84 | 0.25% | 0.48% | 3.8% |
| 10 | 0.28 | 0.87 | 0.32% | 0.43% | 3.4% |
| 20 | 0.40 | 0.95 | 0.47% | 0.38% | 3.0% |
| 40 | 0.52 | 1.02 | 0.61% | 0.35% | 2.8% |
| 60 | 0.52 | 1.00 | 0.62% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.59 | 2.01 | 2.15 | 0.93 | 2.59 | 2.01 |
| 2013 | 0.33 | -0.44 | -1.00 | 0.77 | -0.50 | -0.44 | -1.00 |
| 2014 | 0.46 | 0.87 | 0.28 | 2.14 | 0.83 | 0.87 | 0.28 |
| 2015 | -0.08 | -0.48 | -1.05 | -0.38 | -1.44 | -0.48 | -1.05 |
| 2016 | 0.24 | 2.05 | 1.56 | 2.09 | 1.13 | 2.05 | 1.56 |
| 2017 | -0.11 | 1.94 | 1.36 | 0.74 | -0.40 | 1.94 | 1.36 |
| 2018 | 0.10 | 0.59 | 0.04 | 0.93 | -0.16 | 0.59 | 0.04 |
| 2019 | 0.04 | 1.49 | 0.95 | 0.57 | -0.38 | 1.49 | 0.95 |
| 2020 | 0.15 | 0.12 | -0.25 | 0.23 | -0.35 | 0.12 | -0.25 |
| 2021 | 0.12 | 2.12 | 1.64 | 1.71 | 0.90 | 2.12 | 1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.02

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.31% against 1.21%).
- Against the market: long side 0.55% a year (Sharpe 0.81), short side 0.69% (Sharpe 1.02; positive = its names lagged the market); long share 44%. Raw: long 8.40%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.28% | 0.36 | 0.33 |
| mid | 50% | 0.61% | 0.80 | 0.34 |
| high | 27% | 0.32% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.038% | 3.2% | 1340 |
| CDIS@2004-01-02 | HLX | -0.030% | -2.4% | 1968 |
| ACAD@2004-05-27 | ACAD | -0.029% | -2.4% | 2245 |
| CLR@2007-05-15 | CLR | -0.028% | -2.3% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.028% | 2.3% | 1868 |
| ESPR@2013-06-26 | ESPR | -0.027% | -2.2% | 1762 |
| MGNX@2013-10-10 | MGNX | 0.025% | 2.1% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.025% | -2.0% | 2014 |
| ALLK@2018-07-19 | ALLK | -0.025% | -2.0% | 610 |
| SSTK@2012-10-11 | SSTK | 0.024% | 2.0% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2106% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2071% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1877% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00104 | 145.0% | -0.1510% | -1.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00134 | 110.5% | -0.1479% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1303% | 1.1% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00135 | 87.3% | -0.1178% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1176% | 1.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00133 | 86.9% | 0.1155% | 1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00122 | 91.1% | -0.1115% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.32% against 1.18%).
- Against the market: long side 0.61% a year (Sharpe 0.94), short side 0.59% (Sharpe 0.92; positive = its names lagged the market); long share 51%. Raw: long 8.46%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.17% | 0.25 | 0.33 |
| mid | 38% | 0.44% | 0.61 | 0.34 |
| high | 48% | 0.56% | 0.85 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.046% | -3.9% | 2517 |
| IMMU@2004-01-02 |  | 0.031% | 2.6% | 926 |
| X@2004-01-02 | X | 0.030% | 2.6% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.025% | -2.1% | 2245 |
| APYw@2018-04-27 |  | 0.025% | 2.1% | 295 |
| ESPR@2013-06-26 | ESPR | -0.023% | -2.0% | 1762 |
| AVII@2004-01-02 | SRPT | -0.023% | -1.9% | 2328 |
| ITMN@2004-01-02 |  | 0.023% | 1.9% | 691 |
| HEES@2006-01-31 | HEES | 0.022% | 1.9% | 2412 |
| IRBT@2005-11-09 | IRBT | -0.022% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1952% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1814% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1632% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00074 | 171.6% | -0.1262% | -1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00101 | 110.5% | -0.1119% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1094% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1059% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00086 | 121.7% | -0.1045% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00068 | 145.0% | -0.0989% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00086 | 114.4% | 0.0986% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.17 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **61,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
