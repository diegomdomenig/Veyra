# r2_fc12_expected_sue_next__ctrl_ear_w1

Control: the earnings announcement premium on the __lag4_w1 window. 1 for every name in it (F known), 0 for the other universe names, no position on sessions with fewer than 50 names in the window.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.11 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -483% / 15% / -63% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0040 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.30 |
| residual Sharpe after momentum and reversal | 0.10 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.10 |
| rank IC x 100 | -0.13 | 0.24 |
| IC t-stat | -0.59 | 1.04 |
| P&L t-stat, gross, unsmoothed | -0.78 | -0.80 |
| Sharpe, gross, best-net half-life | -0.14 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.14 | **0.10** | -0.10 | -0.06 | 0.12 |
| unsmoothed (h0) | -0.29 | -0.28 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | -0.28 | 0.03 | 0.01 | -0.07 | -0.30 | 0.16 | -0.27 | -0.01 | 0.13 | 0.21 | 0.17 | 0.25 | -0.24 | 0.23 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.29 | -3.35% | 2.73% | 21.7% |
| 2 | -1.59 | -0.41 | -2.31% | 1.62% | 12.9% |
| 5 | -1.73 | -0.64 | -2.33% | 1.36% | 10.8% |
| 10 | -1.51 | -0.53 | -2.20% | 1.28% | 10.2% |
| 20 | -1.25 | -0.37 | -1.89% | 1.10% | 8.7% |
| 40 | -0.71 | -0.23 | -1.03% | 0.45% | 3.5% |
| 60 | -0.58 | -0.14 | -0.85% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.53 | -0.54 | -0.63 | -0.75 | -0.77 | -0.69 | -0.52 | -0.59 | -0.71 | -0.52 | -0.67 | -0.34 | -0.50 | -0.59 | -0.50 | -0.27 | -0.67 | -0.52 | -0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | -0.25 | -0.77 | 0.53 | -0.89 | -0.25 | -0.77 |
| 2013 | 0.22 | 1.07 | 0.47 | -0.10 | -1.66 | 1.07 | 0.47 |
| 2014 | 0.54 | -0.07 | -0.66 | -0.11 | -1.72 | -0.07 | -0.66 |
| 2015 | -0.54 | -0.43 | -0.95 | -1.23 | -2.77 | -0.43 | -0.95 |
| 2016 | -0.45 | 0.20 | -0.28 | 0.06 | -1.42 | 0.20 | -0.28 |
| 2017 | -0.56 | -1.50 | -2.00 | 0.54 | -1.30 | -1.50 | -2.00 |
| 2018 | -0.30 | -0.46 | -0.96 | 0.22 | -1.12 | -0.46 | -0.96 |
| 2019 | -0.70 | -0.34 | -0.81 | 0.53 | -1.12 | -0.34 | -0.81 |
| 2020 | 0.15 | -0.50 | -0.82 | 0.15 | -1.05 | -0.50 | -0.82 |
| 2021 | 0.28 | 0.96 | 0.62 | -3.35 | -4.67 | 0.96 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.14

- Top 1% of name-days: -483% of the gross P&L (15% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.16% against -0.20%).
- Against the market: long side -0.20% a year (Sharpe -0.18), short side 0.02% (Sharpe 0.03; positive = its names lagged the market); long share 113%. Raw: long 7.64%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | -0.21% | -0.21 | 0.32 |
| mid | 23% | -0.05% | -0.05 | 0.33 |
| high | -29% | 0.06% | 0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.092% | -46.2% | 942 |
| AMD@2004-01-02 | AMD | 0.081% | -40.3% | 1524 |
| STMP@2004-01-02 |  | 0.077% | -38.5% | 2475 |
| KEM@2010-06-22 |  | 0.056% | -27.9% | 945 |
| NIHD@2004-01-02 | NIHD | -0.052% | 26.2% | 420 |
| WLL@2004-01-02 | WLL | -0.044% | 22.1% | 2077 |
| SRNE@2013-10-25 | SRNE | -0.043% | 21.6% | 876 |
| ANTH@2010-03-01 | ANTH | -0.040% | 20.2% | 106 |
| TRHC@2016-09-29 | TRHC | 0.040% | -20.1% | 925 |
| PACB@2010-10-27 | PACB | -0.039% | 19.8% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00441 | 68.6% | 0.3027% | -15.2% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | 0.00942 | 27.9% | 0.2627% | -13.2% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00375 | 62.5% | 0.2347% | -11.8% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.00824 | -27.7% | -0.2285% | 11.4% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00429 | 52.3% | 0.2241% | -11.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00187 | 112.4% | 0.2107% | -10.6% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00657 | 30.7% | 0.2014% | -10.1% |  |
| 2018-03-06 | GLYC@2014-01-10 | GLYC | 0.01111 | -17.8% | -0.1981% | 9.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00178 | 110.5% | -0.1967% | 9.9% |  |
| 2018-08-02 | STAA@2004-01-02 | STAA | 0.00906 | 21.5% | 0.1946% | -9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -58% of the gross P&L (32% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.49% against -0.55%).
- Against the market: long side -0.46% a year (Sharpe -0.23), short side -0.07% (Sharpe -0.09; positive = its names lagged the market); long share 87%. Raw: long 2.98%, short -3.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.09% | 0.08 | 0.10 |
| mid | 100% | -0.54% | -0.49 | 0.10 |
| high | 17% | -0.09% | -0.10 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXPE@2004-01-02 | DXPE | 0.081% | -14.8% | 674 |
| AVII@2004-01-02 | SRPT | -0.077% | 14.1% | 735 |
| TRUE@2014-05-16 | TRUE | -0.053% | 9.7% | 343 |
| PTCT@2013-06-20 | PTCT | -0.052% | 9.6% | 580 |
| SANM@2004-01-02 | SANM | 0.051% | -9.3% | 759 |
| HAS@2004-01-02 | HAS | 0.049% | -9.0% | 759 |
| MHLD@2008-05-06 | MHLD | -0.049% | 8.9% | 502 |
| ECPG@2004-01-02 | ECPG | 0.048% | -8.8% | 759 |
| RCII@2004-01-02 | RCII | -0.047% | 8.6% | 759 |
| GTT@2013-06-17 | GTT | -0.047% | 8.6% | 253 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00988 | -64.0% | -0.6322% | 11.6% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00810 | 58.3% | 0.4721% | -8.7% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00756 | -54.9% | -0.4148% | 7.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00420 | 87.7% | 0.3685% | -6.8% |  |
| 2012-08-08 | DF@2004-01-02 | DF | 0.00809 | 40.6% | 0.3285% | -6.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00597 | -54.0% | -0.3225% | 5.9% |  |
| 2015-08-10 | KPTI@2013-11-06 | KPTI | 0.00799 | -39.0% | -0.3121% | 5.7% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.00542 | 56.4% | 0.3055% | -5.6% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.00887 | -33.1% | -0.2937% | 5.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00460 | 62.5% | 0.2878% | -5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.22 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **63,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
