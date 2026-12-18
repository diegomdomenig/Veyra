# r2_pa3_voltime_resid_s__tri_inv

The __tri kernel on returns x min(dv / Vbar10, 3) (heavy days count more).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.19** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.02 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.23 / 1.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.84% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.23 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.98 | 1.10 |
| residual Sharpe after momentum and reversal | 1.02 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.29 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.02 | 1.34 |
| P&L t-stat, gross, unsmoothed | 2.53 | 2.77 |
| Sharpe, gross, best-net half-life | 1.11 | 1.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.50 |
| best-net half-life | 40 | 40 |
| style R² | 0.15 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.19 | **1.02** | -0.01 | 0.11 | 0.08 |
| unsmoothed (h0) | 0.98 | 0.65 | 0.02 | 0.22 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | 0.05 | -0.06 | 0.02 | 0.19 | -0.06 | -0.22 | 0.00 | -0.23 | 0.09 | 0.14 | 0.05 | 0.07 | -0.06 | 0.15 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 0.98 | -2.15% | 3.43% | 27.2% |
| 2 | -0.28 | 1.06 | -0.41% | 1.73% | 13.7% |
| 5 | 0.00 | 1.10 | 0.01% | 1.30% | 10.3% |
| 10 | 0.17 | 1.13 | 0.24% | 1.10% | 8.8% |
| 20 | 0.34 | 1.19 | 0.49% | 0.96% | 7.6% |
| 40 | 0.40 | 1.11 | 0.62% | 0.85% | 6.7% |
| 60 | 0.39 | 1.02 | 0.64% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.10 | 0.10 | 0.08 | 0.08 | 0.06 | 0.05 | 0.04 | 0.04 | 0.05 | 0.03 | 0.03 | -0.00 | -0.00 | 0.01 | 0.02 | -0.01 | -0.01 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.67 | 1.66 | 3.10 | -0.87 | 2.70 | 1.87 |
| 2013 | 0.11 | 0.08 | -1.16 | 0.24 | -3.66 | 0.11 | -0.90 |
| 2014 | 0.15 | -1.14 | -2.05 | 0.74 | -2.39 | -1.06 | -1.77 |
| 2015 | -0.09 | -1.18 | -2.06 | 0.61 | -2.50 | -1.10 | -1.82 |
| 2016 | 0.09 | 0.68 | -0.24 | 0.07 | -2.70 | 0.92 | 0.08 |
| 2017 | 0.14 | 2.43 | 1.37 | 0.31 | -3.16 | 2.65 | 1.73 |
| 2018 | 0.13 | 0.76 | -0.22 | 1.84 | -1.03 | 0.37 | -0.43 |
| 2019 | -0.54 | 1.56 | 0.59 | -1.84 | -5.02 | 2.09 | 1.26 |
| 2020 | 0.22 | 2.86 | 2.31 | 2.26 | 1.05 | 2.53 | 2.05 |
| 2021 | 0.20 | 2.12 | 1.40 | 1.42 | -0.54 | 1.61 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.19

- Top 1% of name-days: 72% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 1.69% against 1.70%).
- Against the market: long side 0.82% a year (Sharpe 0.96), short side 0.89% (Sharpe 1.11; positive = its names lagged the market); long share 48%. Raw: long 8.68%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.88% | 1.06 | 0.34 |
| mid | 29% | 0.50% | 0.63 | 0.34 |
| high | 19% | 0.32% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.076% | -4.5% | 2014 |
| AG@2010-12-15 | AG | -0.040% | -2.4% | 2245 |
| AVII@2004-01-02 | SRPT | 0.032% | 1.9% | 2328 |
| CCXI@2012-02-08 | CCXI | 0.029% | 1.7% | 483 |
| ONCE@2015-01-30 |  | -0.027% | -1.6% | 966 |
| TGI@2004-01-02 | TGI | 0.025% | 1.5% | 2517 |
| SSRI@2004-01-02 | SSRM | -0.025% | -1.5% | 2372 |
| WWE@2004-01-02 | WWE | -0.024% | -1.4% | 2517 |
| OCN@2004-01-02 | OCN | 0.024% | 1.4% | 1125 |
| GOGO@2013-06-21 | GOGO | 0.024% | 1.4% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00201 | 281.1% | -0.5648% | -3.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00182 | 110.5% | 0.2010% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00139 | 140.1% | 0.1945% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1942% | -1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00219 | 86.9% | 0.1903% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1428% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00086 | 151.2% | 0.1305% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00108 | 120.1% | -0.1294% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1285% | 0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00137 | 89.7% | -0.1225% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.57% against 1.53%).
- Against the market: long side 0.89% a year (Sharpe 1.07), short side 0.64% (Sharpe 0.76; positive = its names lagged the market); long share 58%. Raw: long 8.77%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.75% | 0.93 | 0.33 |
| mid | 12% | 0.18% | 0.23 | 0.33 |
| high | 39% | 0.59% | 0.79 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 2.6% | 2050 |
| TK@2004-01-02 | TK | -0.031% | -2.0% | 1742 |
| NVAX@2004-01-02 | NVAX | 0.030% | 2.0% | 985 |
| GLNG@2004-01-02 | GLNG | 0.030% | 2.0% | 2517 |
| LL@2007-11-09 | LL | 0.029% | 1.9% | 2075 |
| HA@2004-01-02 | HA | -0.028% | -1.8% | 2370 |
| TGI@2004-01-02 | TGI | 0.027% | 1.8% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.027% | -1.8% | 2009 |
| VECO@2004-01-02 | VECO | 0.027% | 1.8% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.7% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2464% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1774% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00092 | 171.6% | 0.1575% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1451% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1245% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1098% | 0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00107 | 86.9% | 0.0927% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00066 | 140.1% | 0.0923% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00082 | 112.2% | -0.0919% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00081 | 112.4% | -0.0915% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.08 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **11,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
