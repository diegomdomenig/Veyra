# r2_pa3_voltime_resid_s__tri_inv

The __tri kernel on returns x min(dv / Vbar10, 3) (heavy days count more).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.92 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.15 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.72% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.14 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.89 | 0.97 |
| residual Sharpe after momentum and reversal | 0.92 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.21 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.88 | 1.19 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.61 |
| Sharpe, gross, best-net half-life | 0.99 | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.10 | **0.92** | -0.01 | 0.12 | 0.10 |
| unsmoothed (h0) | 0.89 | 0.57 | 0.02 | 0.21 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.27 | 0.06 | -0.07 | 0.02 | 0.17 | -0.07 | -0.24 | -0.02 | -0.22 | 0.09 | 0.13 | 0.05 | 0.03 | -0.06 | 0.16 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.89 | -2.29% | 3.44% | 27.3% |
| 2 | -0.39 | 0.95 | -0.57% | 1.73% | 13.7% |
| 5 | -0.07 | 1.02 | -0.10% | 1.30% | 10.3% |
| 10 | 0.10 | 1.05 | 0.14% | 1.10% | 8.8% |
| 20 | 0.26 | 1.10 | 0.37% | 0.96% | 7.6% |
| 40 | 0.28 | 0.99 | 0.44% | 0.85% | 6.7% |
| 60 | 0.26 | 0.89 | 0.43% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.08 | 0.09 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.07 | 0.03 | 0.03 | 0.00 | 0.01 | 0.01 | 0.00 | -0.02 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.22 | 1.20 | 2.85 | -1.05 | 2.25 | 1.42 |
| 2013 | 0.13 | 0.24 | -1.00 | 0.22 | -3.67 | 0.19 | -0.83 |
| 2014 | 0.17 | -1.26 | -2.15 | 0.99 | -2.10 | -1.38 | -2.06 |
| 2015 | -0.12 | -0.89 | -1.76 | 0.45 | -2.63 | -0.80 | -1.52 |
| 2016 | 0.02 | 0.69 | -0.23 | -0.35 | -3.00 | 1.11 | 0.29 |
| 2017 | 0.14 | 2.30 | 1.25 | 0.25 | -3.28 | 2.36 | 1.45 |
| 2018 | 0.13 | 0.63 | -0.35 | 1.91 | -0.92 | 0.13 | -0.68 |
| 2019 | -0.50 | 1.35 | 0.38 | -1.94 | -5.13 | 1.94 | 1.11 |
| 2020 | 0.20 | 2.80 | 2.26 | 1.95 | 0.72 | 2.50 | 2.03 |
| 2021 | 0.20 | 1.87 | 1.17 | 1.62 | -0.28 | 1.27 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.10

- Top 1% of name-days: 66% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 1.61% against 1.58%).
- Against the market: long side 0.81% a year (Sharpe 0.94), short side 0.78% (Sharpe 0.98; positive = its names lagged the market); long share 51%. Raw: long 8.64%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.74% | 0.90 | 0.34 |
| mid | 35% | 0.55% | 0.70 | 0.34 |
| high | 18% | 0.29% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2004-01-02 | ICPT | -0.072% | -4.6% | 2014 |
| AG@2010-12-15 | AG | -0.037% | -2.4% | 2245 |
| CCXI@2012-02-08 | CCXI | 0.029% | 1.8% | 483 |
| AVII@2004-01-02 | SRPT | 0.029% | 1.8% | 2328 |
| ONCE@2015-01-30 |  | -0.029% | -1.8% | 966 |
| PBYI@2012-10-19 | PBYI | -0.027% | -1.7% | 1972 |
| NVAX@2004-01-02 | NVAX | 0.026% | 1.6% | 985 |
| SSRI@2004-01-02 | SSRM | -0.024% | -1.5% | 2372 |
| GOGO@2013-06-21 | GOGO | 0.024% | 1.5% | 1382 |
| CARA@2014-01-31 | CARA | 0.024% | 1.5% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00197 | 281.1% | -0.5540% | -3.5% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00112 | 229.0% | -0.2567% | -1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00186 | 110.5% | 0.2053% | 1.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00213 | 86.9% | 0.1852% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1775% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00123 | 140.1% | 0.1718% | 1.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00234 | -63.6% | 0.1488% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1423% | 0.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00142 | -91.8% | -0.1299% | -0.8% | yes |
| 2013-12-05 | PBYI@2012-10-19 | PBYI | -0.00189 | 68.1% | -0.1287% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.89

- Top 1% of name-days: 70% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.43% against 1.40%).
- Against the market: long side 0.80% a year (Sharpe 0.95), short side 0.60% (Sharpe 0.72; positive = its names lagged the market); long share 57%. Raw: long 8.65%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.78% | 0.99 | 0.33 |
| mid | 6% | 0.08% | 0.10 | 0.33 |
| high | 38% | 0.54% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 2.9% | 2050 |
| NVAX@2004-01-02 | NVAX | 0.032% | 2.3% | 985 |
| TK@2004-01-02 | TK | -0.032% | -2.3% | 1742 |
| VRX@2004-01-02 | BHC | -0.031% | -2.2% | 2517 |
| VECO@2004-01-02 | VECO | 0.030% | 2.2% | 2517 |
| LL@2007-11-09 | LL | 0.029% | 2.1% | 2075 |
| ASGN@2004-01-02 | ASGN | -0.029% | -2.0% | 2412 |
| ADS@2004-01-02 | ADS | -0.028% | -2.0% | 2517 |
| TRIL@2014-12-19 | TRIL | 0.028% | 2.0% | 215 |
| HA@2004-01-02 | HA | -0.028% | -2.0% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00092 | 281.1% | -0.2581% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1772% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00096 | 170.8% | 0.1641% | 1.2% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00083 | 188.8% | 0.1564% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00091 | 171.6% | 0.1555% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1242% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00070 | 151.2% | 0.1061% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00085 | 112.2% | -0.0949% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00108 | 86.9% | 0.0936% | 0.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00118 | 76.2% | 0.0902% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.09 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **2,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
