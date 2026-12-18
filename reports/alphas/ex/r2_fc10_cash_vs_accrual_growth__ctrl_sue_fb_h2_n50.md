# r2_fc10_cash_vs_accrual_growth__ctrl_sue_fb_h2_n50

Control on the __fcf_h2_n50 book: the latest EPS SUE.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.36 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 17% / -9% |
| rank IC (1 session ahead), mean | 0.0120 |
| IC information ratio, annualised | 2.20 |
| IC t-stat (Newey-West, 10 lags) | 2.80 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0120 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.94 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.49 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.25 | 0.25 |
| residual Sharpe after momentum and reversal | 0.39 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.40 |
| rank IC x 100 | 1.20 | 1.30 |
| IC t-stat | 2.80 | 2.83 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.76 |
| Sharpe, gross, best-net half-life | 0.11 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.33 |
| best-net half-life | 40 | 40 |
| style R² | 0.30 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.39** | 0.10 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.25 | 0.20 | 0.08 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.15 | 0.02 | 0.02 | -0.01 | -0.03 | 0.46 | -0.01 | 0.21 | 0.13 | -0.17 | -0.22 | 0.03 | -0.13 | 0.25 | 0.30 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.25 | -3.14% | 3.54% | 28.1% |
| 2 | -0.94 | 0.45 | -1.62% | 2.32% | 18.4% |
| 5 | -1.11 | 0.21 | -1.95% | 2.23% | 17.7% |
| 10 | -1.28 | 0.00 | -2.39% | 2.26% | 17.9% |
| 20 | -1.04 | 0.09 | -2.15% | 2.11% | 16.8% |
| 40 | -0.25 | 0.11 | -0.48% | 0.45% | 3.6% |
| 60 | -0.34 | 0.03 | -0.63% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.20 | 0.87 | 0.60 | 1.35 | 1.25 | 0.95 | 0.79 | 1.08 | 0.47 | 0.69 | 1.32 | 0.91 | 0.59 | 0.53 | 0.18 | 0.53 | 1.08 | 0.02 | 0.07 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.13 | 0.16 | -1.15 | -1.54 | -3.15 | 1.37 | 0.97 |
| 2013 | 0.71 | -0.48 | -2.29 | 0.54 | -2.12 | 0.68 | 0.17 |
| 2014 | 0.35 | -1.15 | -3.04 | -0.92 | -2.94 | 0.72 | 0.17 |
| 2015 | 3.44 | 0.45 | -0.92 | 1.97 | -0.45 | 1.43 | 1.08 |
| 2016 | 2.97 | 1.48 | -0.34 | 1.84 | -0.61 | -1.27 | -1.63 |
| 2017 | 2.27 | 1.19 | -0.59 | 1.92 | -0.33 | 0.41 | 0.03 |
| 2018 | 1.81 | 0.41 | -1.52 | 0.15 | -2.13 | -0.51 | -0.91 |
| 2019 | -0.41 | -0.15 | -2.07 | -1.46 | -4.07 | -1.47 | -1.86 |
| 2020 | 0.47 | 0.70 | -0.05 | -0.55 | -1.66 | -0.85 | -1.13 |
| 2021 | 0.71 | 1.42 | 0.17 | 1.03 | -0.82 | 1.09 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: 1% of the gross P&L (17% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.58% against 0.77%).
- Against the market: long side 0.37% a year (Sharpe 0.24), short side 0.41% (Sharpe 0.31; positive = its names lagged the market); long share 47%. Raw: long 1.39%, short -0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.21% | 0.23 | 0.08 |
| mid | 1% | 0.01% | 0.01 | 0.09 |
| high | 72% | 0.55% | 0.60 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 | MNTA | 0.126% | 16.4% | 174 |
| CEMP@2012-02-03 | CEMP | -0.081% | -10.5% | 36 |
| NIHD@2004-01-02 | NIHD | 0.069% | 8.9% | 36 |
| MYOV@2016-10-27 | MYOV | 0.068% | 8.8% | 32 |
| CAB@2004-06-25 | CAB | -0.067% | -8.7% | 120 |
| DRNA@2014-01-30 | DRNA | 0.066% | 8.6% | 66 |
| CBM@2004-01-02 | CBM | -0.064% | -8.3% | 112 |
| GEVA@2011-11-04 | GEVA | -0.062% | -8.1% | 36 |
| MYGN@2004-01-02 | MYGN | -0.061% | -8.0% | 175 |
| GLUU@2007-03-22 | GLUU | -0.060% | -7.8% | 88 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.01794 | 69.2% | 1.2407% | 16.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00856 | 78.7% | 0.6741% | 8.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00551 | 112.2% | -0.6178% | -8.0% |  |
| 2015-10-28 | CAB@2004-06-25 | CAB | -0.02939 | 17.5% | -0.5136% | -6.7% |  |
| 2021-10-28 | MYOV@2016-10-27 | MYOV | 0.06206 | 7.8% | 0.4868% | 6.3% |  |
| 2015-03-19 | GEB@2004-01-02 | INO | -0.03719 | 12.8% | -0.4748% | -6.2% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | 0.04933 | -8.8% | -0.4354% | -5.7% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02339 | -18.3% | -0.4292% | -5.6% |  |
| 2015-02-09 | OYOG@2004-01-02 | GEOS | -0.05194 | -7.3% | 0.3805% | 5.0% |  |
| 2017-02-08 | CBM@2004-01-02 | CBM | 0.06660 | -5.6% | -0.3707% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -111% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.29% against 0.44%).
- Against the market: long side 0.46% a year (Sharpe 0.31), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 0.84%, short -0.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 0.47% | 0.41 | 0.06 |
| mid | -29% | -0.13% | -0.12 | 0.07 |
| high | 23% | 0.10% | 0.10 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GTIV@2004-01-02 | GTIV | 0.108% | 24.4% | 8 |
| ASPS@2009-08-10 | ASPS | -0.082% | -18.6% | 52 |
| KPTI@2013-11-06 | KPTI | 0.080% | 18.2% | 24 |
| ALNY@2004-05-28 | ALNY | 0.062% | 14.1% | 74 |
| Z@2011-07-20 | Z | -0.061% | -13.9% | 46 |
| SGEN@2004-01-02 | SGEN | -0.056% | -12.6% | 67 |
| TRTN@2016-07-13 | TRTN | 0.053% | 12.1% | 22 |
| PII@2004-01-02 | PII | 0.052% | 11.7% | 68 |
| BMC@2004-01-02 | BMC | -0.051% | -11.6% | 9 |
| LRCX@2004-01-02 | LRCX | -0.050% | -11.3% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-05-15 | GTIV@2004-01-02 | GTIV | 0.01688 | 61.9% | 1.0456% | 23.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.01054 | 69.6% | 0.7340% | 16.6% |  |
| 2014-10-29 | ORB@2004-01-02 | ORB | 0.03182 | -16.8% | -0.5343% | -12.1% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.00721 | -69.3% | 0.5001% | 11.3% |  |
| 2021-10-28 | MYOV@2016-10-27 | MYOV | 0.06206 | 7.8% | 0.4868% | 11.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00627 | -75.5% | 0.4736% | 10.7% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | 0.04933 | -8.8% | -0.4354% | -9.8% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02339 | -18.3% | -0.4292% | -9.7% |  |
| 2016-02-16 | BA@2004-01-02 | BA | -0.10863 | 3.7% | -0.3970% | -9.0% |  |
| 2014-10-28 | MXWL@2004-01-02 | MXWL | -0.02942 | 13.2% | -0.3873% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.45 | 0.84 | 2.28 |

## Trials

Trials in this window, every evaluation counted: **51,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
