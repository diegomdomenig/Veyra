# r2_pa3_voltime_resid_s__sqrt_rs

The plain PCA residual, then each day x (Vbar / dv)^0.5 before the OU fit (residual measured in trading time, not the return).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.96 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 11% / 8% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.95 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.91 |
| residual Sharpe after momentum and reversal | 0.57 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.03 |
| rank IC x 100 | -0.01 | 0.16 |
| IC t-stat | -0.10 | 1.88 |
| P&L t-stat, gross, unsmoothed | 2.07 | 2.29 |
| Sharpe, gross, best-net half-life | 0.71 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.57** | 0.05 | 0.20 | 0.27 |
| unsmoothed (h0) | 0.85 | 0.43 | 0.05 | 0.25 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.20 | 0.22 | -0.08 | 0.04 | 0.19 | 0.35 | -0.27 | 0.10 | -0.11 | -0.08 | -0.06 | -0.13 | -0.12 | 0.05 | 0.26 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 0.85 | -3.36% | 4.48% | 35.6% |
| 2 | -0.56 | 0.94 | -0.83% | 1.99% | 15.8% |
| 5 | -0.22 | 0.91 | -0.32% | 1.37% | 10.9% |
| 10 | -0.11 | 0.82 | -0.16% | 1.08% | 8.6% |
| 20 | 0.03 | 0.79 | 0.04% | 0.88% | 7.0% |
| 40 | 0.11 | 0.73 | 0.17% | 0.73% | 5.8% |
| 60 | 0.17 | 0.71 | 0.27% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.04 | 0.04 | 0.05 | 0.07 | 0.06 | 0.06 | 0.03 | 0.02 | 0.04 | 0.07 | 0.03 | 0.04 | -0.00 | 0.00 | 0.01 | 0.01 | -0.05 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.25 | -1.97 | 0.08 | -4.70 | 1.36 | 0.73 |
| 2013 | 0.17 | 1.21 | -1.23 | 1.56 | -3.60 | 0.07 | -0.59 |
| 2014 | 0.17 | 0.74 | -1.14 | 0.94 | -2.94 | -1.02 | -1.56 |
| 2015 | 0.23 | 1.38 | -0.74 | 1.46 | -3.06 | 0.02 | -0.52 |
| 2016 | -0.18 | -0.11 | -1.91 | -0.11 | -3.86 | -0.15 | -0.79 |
| 2017 | 0.33 | 2.25 | 0.19 | 2.29 | -2.31 | 2.52 | 1.92 |
| 2018 | 0.13 | 1.61 | -0.12 | 2.18 | -1.48 | -0.18 | -0.80 |
| 2019 | -0.48 | -0.47 | -2.52 | -0.91 | -5.20 | 0.71 | 0.05 |
| 2020 | -0.18 | 0.96 | 0.21 | 0.80 | -0.53 | 1.42 | 1.02 |
| 2021 | -0.03 | 2.10 | 0.74 | 1.56 | -1.25 | 1.88 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.39% against 1.40%).
- Against the market: long side 0.62% a year (Sharpe 0.76), short side 0.78% (Sharpe 0.99; positive = its names lagged the market); long share 45%. Raw: long 8.50%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.52% | 0.57 | 0.34 |
| mid | 27% | 0.38% | 0.49 | 0.33 |
| high | 36% | 0.50% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.037% | 2.6% | 2028 |
| KRA@2009-12-17 | KRA | -0.028% | -2.0% | 2390 |
| SMTC@2004-01-02 | SMTC | 0.027% | 2.0% | 2400 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 1.9% | 2281 |
| TGI@2004-01-02 | TGI | 0.025% | 1.8% | 2480 |
| SNTA@2007-02-06 | MDGL | 0.025% | 1.8% | 1230 |
| GDOT@2010-07-22 | GDOT | 0.025% | 1.8% | 2401 |
| ICPT@2012-10-11 | ICPT | -0.024% | -1.7% | 1903 |
| ANF@2004-01-02 | ANF | 0.023% | 1.6% | 2442 |
| OMER@2009-10-08 | OMER | -0.023% | -1.6% | 1690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2474% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00097 | 199.7% | 0.1930% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00102 | 172.2% | 0.1748% | 1.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00131 | 95.9% | 0.1254% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1179% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1162% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1104% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00059 | 171.6% | 0.1020% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00085 | 119.6% | 0.1019% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00105 | 92.6% | -0.0969% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 82% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.37% against 1.38%).
- Against the market: long side 0.65% a year (Sharpe 0.71), short side 0.73% (Sharpe 0.88; positive = its names lagged the market); long share 47%. Raw: long 8.53%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.50% | 0.54 | 0.34 |
| mid | 22% | 0.30% | 0.38 | 0.33 |
| high | 42% | 0.57% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.040% | 2.9% | 1984 |
| OMER@2009-10-08 | OMER | -0.027% | -1.9% | 1628 |
| HA@2004-01-02 | HA | -0.026% | -1.9% | 2259 |
| CLVS@2011-11-16 | CLVS | 0.025% | 1.8% | 1745 |
| SNTA@2007-02-06 | MDGL | 0.025% | 1.8% | 1166 |
| TEX@2004-01-02 | TEX | 0.024% | 1.8% | 2408 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.7% | 2306 |
| BTE@2006-03-27 | BTE | -0.024% | -1.7% | 926 |
| CNQ@2004-01-02 | CNQ | 0.024% | 1.7% | 2461 |
| ICPT@2012-10-11 | ICPT | -0.023% | -1.7% | 1812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00084 | 281.1% | -0.2374% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00088 | 199.7% | 0.1767% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1627% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00107 | 145.0% | 0.1555% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1388% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00077 | 168.1% | 0.1301% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1232% | 0.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00120 | 95.9% | 0.1154% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1111% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1102% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.10 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **11,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
