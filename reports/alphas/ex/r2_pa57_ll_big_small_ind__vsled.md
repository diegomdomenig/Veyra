# r2_pa57_ll_big_small_ind__vsled

PA57 (ON-t) with the leaders scored 0 instead of no position, so the industry-neutral book holds followers against their leaders.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 17% / -6% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -4.43 |
| annual return, net of 5 bps | -1.84% |
| daily turnover | 15.8% |
| cost-model cost a year | 6.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.21 | -0.19 |
| residual Sharpe after momentum and reversal | 0.21 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.24 |
| rank IC x 100 | -0.00 | 0.01 |
| IC t-stat | -0.08 | 0.11 |
| P&L t-stat, gross, unsmoothed | -0.69 | -0.65 |
| Sharpe, gross, best-net half-life | 0.26 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.23 | -1.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.21** | 0.05 | -0.00 | 0.02 |
| unsmoothed (h0) | -0.21 | -0.16 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.06 | -0.02 | 0.03 | -0.04 | 0.16 | 0.02 | 0.09 | 0.02 | -0.05 | -0.08 | -0.08 | -0.08 | 0.05 | 0.03 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.11 | -0.21 | -13.76% | 13.28% | 105.4% |
| 2 | -7.73 | -0.02 | -10.00% | 9.72% | 77.2% |
| 5 | -5.35 | 0.01 | -6.88% | 6.64% | 52.7% |
| 10 | -3.76 | 0.05 | -4.93% | 4.76% | 37.7% |
| 20 | -2.46 | 0.17 | -3.36% | 3.34% | 26.5% |
| 40 | -1.57 | 0.26 | -2.25% | 2.37% | 18.8% |
| 60 | -1.23 | 0.26 | -1.84% | 1.98% | 15.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.04 | 0.06 | 0.06 | -0.05 | -0.03 | -0.04 | -0.04 | -0.03 | 0.08 | 0.09 | -0.00 | -0.04 | 0.02 | 0.01 | 0.03 | -0.01 | -0.11 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.79 | -0.95 | -2.09 | -17.03 | 0.79 | -0.95 |
| 2013 | 0.05 | -1.71 | -3.89 | 0.41 | -15.16 | -1.71 | -3.89 |
| 2014 | 0.12 | -0.87 | -2.06 | 0.30 | -12.89 | -0.87 | -2.06 |
| 2015 | 0.16 | -0.07 | -1.61 | 0.70 | -12.87 | -0.07 | -1.61 |
| 2016 | -0.28 | 0.72 | -1.13 | -1.70 | -13.14 | 0.72 | -1.13 |
| 2017 | -0.04 | -0.29 | -1.94 | -1.41 | -14.88 | -0.29 | -1.94 |
| 2018 | -0.19 | 0.20 | -1.15 | -2.52 | -15.36 | 0.20 | -1.15 |
| 2019 | 0.01 | 0.84 | -0.36 | 0.42 | -10.99 | 0.84 | -0.36 |
| 2020 | 0.30 | 1.22 | 0.04 | 1.51 | -6.03 | 1.22 | 0.04 |
| 2021 | 0.06 | 1.25 | -0.27 | 0.93 | -11.71 | 1.25 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 53% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.44% against 0.39%).
- Against the market: long side 0.49% a year (Sharpe 0.37), short side -0.10% (Sharpe -0.08; positive = its names lagged the market); long share 127%. Raw: long 8.35%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 201% | 0.79% | 0.68 | 0.40 |
| mid | -52% | -0.20% | -0.17 | 0.39 |
| high | -49% | -0.19% | -0.30 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.100% | -25.2% | 1824 |
| AAOI@2013-09-26 | AAOI | 0.070% | 17.7% | 1426 |
| PI@2016-07-21 | PI | 0.060% | 15.1% | 986 |
| AXSM@2015-11-19 | AXSM | -0.054% | -13.8% | 568 |
| SPWRA@2008-09-30 | SPWR | -0.054% | -13.6% | 2309 |
| VNCE@2013-11-22 | VNCE | 0.052% | 13.1% | 61 |
| SSTI@2017-06-07 | SSTI | 0.049% | 12.5% | 418 |
| OSUR@2004-01-02 | OSUR | -0.048% | -12.1% | 1109 |
| INGN@2014-02-14 | INGN | 0.043% | 11.0% | 1489 |
| IMMU@2004-01-02 |  | -0.042% | -10.6% | 799 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00362 | 295.4% | -1.0683% | -27.1% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01128 | -46.8% | 0.5282% | 13.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00218 | 193.5% | 0.4224% | 10.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00346 | 103.9% | -0.3595% | -9.1% |  |
| 2021-01-06 | CHNG@2019-06-27 | CHNG | 0.01112 | 30.0% | 0.3341% | 8.5% |  |
| 2016-08-04 | INOV@2015-02-12 | INOV | -0.01141 | -27.2% | 0.3104% | 7.9% |  |
| 2019-05-10 | SSTI@2017-06-07 | SSTI | -0.01615 | -18.8% | 0.3029% | 7.7% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | -0.01487 | -19.3% | 0.2873% | 7.3% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.00992 | -27.3% | 0.2705% | 6.9% |  |
| 2012-01-17 | TSLA@2010-06-29 | TSLA | -0.01445 | 16.7% | -0.2416% | -6.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: -55%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.28% against -0.24%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side -0.24% (Sharpe -0.25; positive = its names lagged the market); long share -1%. Raw: long 7.89%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -59% | 0.14% | 0.15 | 0.40 |
| mid | 177% | -0.42% | -0.45 | 0.39 |
| high | -17% | 0.04% | 0.07 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTGR@2004-01-02 | NTGR | 0.040% | -16.9% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.040% | 16.8% | 1824 |
| HRTX@2014-01-23 | HRTX | -0.038% | 16.2% | 1489 |
| AVII@2004-01-02 | SRPT | 0.037% | -15.7% | 2225 |
| AIMT@2015-08-06 | AIMT | 0.036% | -15.2% | 782 |
| CIR@2004-01-02 | CIR | 0.034% | -14.3% | 2454 |
| RDUS@2014-06-06 | RDUS | -0.032% | 13.6% | 1604 |
| ITCI@2014-01-31 | ITCI | 0.031% | -13.3% | 1468 |
| SGMO@2004-01-02 | SGMO | 0.031% | -13.2% | 1636 |
| ACLS@2004-01-02 | ACLS | 0.031% | -13.1% | 986 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00116 | 295.4% | -0.3436% | 14.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2289% | -9.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00110 | 193.5% | 0.2133% | -9.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 130.4% | -0.1957% | 8.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00123 | 146.0% | 0.1789% | -7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1634% | -6.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00180 | 88.3% | 0.1592% | -6.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00122 | 112.4% | -0.1371% | 5.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00133 | 96.0% | -0.1280% | 5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1252% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.14 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **85,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
