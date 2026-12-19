# r2_ps33_clv_resid__raw

Raw close location, minus 2^(-j/2) CLV over the 3 newest full days (benchmark).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.26 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.31 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.70% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 0.89 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 0.82 |
| residual Sharpe after momentum and reversal | 1.26 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 0.91 |
| rank IC x 100 | -0.02 | -0.10 |
| IC t-stat | -0.21 | -0.68 |
| P&L t-stat, gross, unsmoothed | 2.90 | 2.27 |
| Sharpe, gross, best-net half-life | 0.73 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.27 | **1.26** | -0.07 | 0.59 | 0.73 |
| unsmoothed (h0) | 1.22 | 1.01 | -0.04 | 0.51 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | 0.01 | -0.11 | 0.04 | 0.28 | -0.50 | -0.46 | -0.23 | -0.28 | 0.25 | 0.32 | 0.24 | 0.25 | -0.13 | 0.62 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.97 | 1.22 | -7.57% | 10.44% | 82.8% |
| 2 | -0.95 | 1.27 | -2.50% | 5.58% | 44.3% |
| 5 | -0.31 | 1.18 | -0.84% | 3.72% | 29.6% |
| 10 | -0.04 | 1.02 | -0.10% | 2.67% | 21.2% |
| 20 | -0.00 | 0.73 | -0.00% | 1.90% | 15.1% |
| 40 | -0.06 | 0.44 | -0.20% | 1.37% | 10.9% |
| 60 | -0.12 | 0.30 | -0.39% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.10 | -0.20 | -0.09 | 0.03 | -0.14 | -0.17 | -0.19 | -0.02 | 0.08 | -0.03 | -0.02 | -0.03 | 0.01 | -0.03 | -0.08 | -0.08 | -0.19 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.07 | -1.75 | 3.98 | -3.57 | 1.95 | 0.95 |
| 2013 | -0.08 | 2.62 | -2.43 | 2.44 | -6.95 | 1.15 | -0.18 |
| 2014 | -0.19 | 0.75 | -2.62 | -0.06 | -7.28 | 0.10 | -0.96 |
| 2015 | 0.41 | 1.79 | -1.09 | 1.93 | -4.10 | -0.61 | -1.34 |
| 2016 | -0.48 | -0.17 | -3.44 | 0.61 | -5.36 | 0.68 | -0.38 |
| 2017 | 0.07 | 0.69 | -3.08 | 1.15 | -6.57 | 0.60 | -0.40 |
| 2018 | 0.12 | 0.53 | -3.24 | 1.44 | -5.64 | -0.75 | -1.64 |
| 2019 | -0.34 | 0.96 | -2.38 | -0.23 | -7.13 | 1.63 | 0.73 |
| 2020 | 0.37 | 2.11 | 1.13 | 2.23 | 0.42 | 1.02 | 0.65 |
| 2021 | -0.59 | 1.92 | 0.06 | 0.57 | -2.82 | 1.85 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.27

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 3.32% against 3.33%).
- Against the market: long side 1.83% a year (Sharpe 1.36), short side 1.50% (Sharpe 1.07; positive = its names lagged the market); long share 55%. Raw: long 9.70%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.80% | 0.68 | 0.34 |
| mid | 35% | 1.16% | 1.04 | 0.34 |
| high | 41% | 1.36% | 1.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.067% | -2.0% | 2328 |
| CZR@2012-02-08 |  | -0.039% | -1.2% | 1823 |
| INSM@2004-01-02 | INSM | 0.030% | 0.9% | 2055 |
| DERM@2014-10-03 |  | 0.029% | 0.9% | 753 |
| ECOM@2013-05-23 | ECOM | 0.026% | 0.8% | 673 |
| NPO@2004-01-02 | NPO | 0.025% | 0.8% | 2517 |
| SIG@2004-11-16 | SIG | 0.025% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.025% | -0.7% | 565 |
| CNST@2018-07-19 |  | 0.025% | 0.7% | 391 |
| GME@2004-01-02 | GME | 0.025% | 0.7% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00174 | 199.7% | -0.3483% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2263% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00162 | 109.7% | 0.1780% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1760% | -0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1479% | -0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00103 | 140.1% | 0.1437% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00115 | 119.6% | 0.1378% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1249% | 0.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00152 | 81.1% | -0.1229% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00124 | 95.1% | -0.1176% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.09% against 3.12%).
- Against the market: long side 1.38% a year (Sharpe 1.06), short side 1.74% (Sharpe 1.27; positive = its names lagged the market); long share 44%. Raw: long 9.26%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.90% | 0.81 | 0.34 |
| mid | 35% | 1.10% | 0.97 | 0.34 |
| high | 36% | 1.12% | 1.02 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.044% | -1.4% | 2327 |
| QSII@2004-01-02 | NXGN | 0.031% | 1.0% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.030% | 1.0% | 1491 |
| ZAGG@2009-11-10 | ZAGG | 0.029% | 0.9% | 1087 |
| RAD@2004-01-02 | RAD | -0.026% | -0.8% | 1488 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2054 |
| CVM@2004-01-02 | CVM | 0.025% | 0.8% | 588 |
| SIG@2004-11-16 | SIG | 0.025% | 0.8% | 2517 |
| LCI@2004-01-02 | LCI | 0.024% | 0.8% | 1639 |
| DERM@2014-10-03 |  | 0.024% | 0.8% | 749 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00100 | 199.7% | -0.1989% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00093 | 193.5% | 0.1802% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1506% | 0.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1407% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00048 | 281.1% | -0.1359% | -0.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00124 | -87.3% | -0.1084% | -0.3% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00085 | 119.6% | 0.1021% | 0.3% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00132 | -75.9% | 0.0998% | 0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00033 | 295.4% | 0.0979% | 0.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00113 | 81.1% | -0.0914% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **79,767**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
