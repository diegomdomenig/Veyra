# r2_pm6_id_mom_term__bench_old

Benchmark: raw 12-1 sum of intraday log returns, ranked (old mom_id_12m).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 14% / 12% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.07 |
| residual Sharpe after momentum and reversal | 0.51 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.22 |
| rank IC x 100 | 0.75 | 0.84 |
| IC t-stat | 4.53 | 3.76 |
| P&L t-stat, gross, unsmoothed | 1.59 | 0.23 |
| Sharpe, gross, best-net half-life | 0.57 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.81 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.51** | 0.68 | 0.01 | 0.81 |
| unsmoothed (h0) | 0.48 | 0.41 | 0.73 | -0.01 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.12 | 0.10 | 0.02 | -0.03 | -0.09 | 0.86 | -0.01 | 0.43 | 0.14 | -0.34 | -0.37 | -0.23 | -0.28 | 0.25 | 0.81 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.48 | 0.26% | 1.17% | 9.3% |
| 2 | 0.26 | 0.49 | 0.89% | 0.58% | 4.6% |
| 5 | 0.31 | 0.50 | 1.06% | 0.44% | 3.5% |
| 10 | 0.33 | 0.51 | 1.13% | 0.37% | 3.0% |
| 20 | 0.34 | 0.51 | 1.18% | 0.33% | 2.6% |
| 40 | 0.37 | 0.54 | 1.27% | 0.31% | 2.4% |
| 60 | 0.41 | 0.57 | 1.39% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.73 | 0.74 | 0.74 | 0.74 | 0.74 | 0.75 | 0.76 | 0.75 | 0.74 | 0.75 | 0.74 | 0.73 | 0.73 | 0.73 | 0.74 | 0.75 | 0.75 | 0.75 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.66 | 1.19 | 0.97 | 0.79 | 0.25 | 1.19 | 0.97 |
| 2013 | 0.60 | 1.38 | 1.13 | 1.14 | 0.49 | 1.38 | 1.13 |
| 2014 | 0.50 | 0.83 | 0.55 | 1.16 | 0.46 | 0.83 | 0.55 |
| 2015 | 1.76 | 1.52 | 1.37 | 1.51 | 1.15 | 1.52 | 1.37 |
| 2016 | 0.07 | -0.44 | -0.61 | -0.26 | -0.79 | -0.44 | -0.61 |
| 2017 | 0.72 | 1.30 | 1.10 | 1.16 | 0.64 | 1.30 | 1.10 |
| 2018 | 1.45 | 1.03 | 0.85 | 1.39 | 0.96 | 1.03 | 0.85 |
| 2019 | 0.33 | -0.38 | -0.51 | -0.31 | -0.68 | -0.38 | -0.51 |
| 2020 | 0.61 | 0.25 | 0.13 | -0.37 | -0.61 | 0.25 | 0.13 |
| 2021 | 0.80 | 0.42 | 0.28 | 0.34 | -0.10 | 0.42 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -15% of the gross P&L (14% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.85% against 1.94%).
- Against the market: long side 1.12% a year (Sharpe 0.48), short side 0.81% (Sharpe 0.48; positive = its names lagged the market); long share 58%. Raw: long 8.98%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.70% | 0.58 | 0.36 |
| mid | 52% | 1.01% | 0.63 | 0.34 |
| high | 12% | 0.23% | 0.15 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.054% | -2.8% | 525 |
| ARWR@2004-09-03 | ARWR | 0.051% | 2.6% | 1429 |
| IMMU@2004-01-02 |  | 0.049% | 2.5% | 926 |
| CVNA@2017-04-28 | CVNA | 0.048% | 2.5% | 903 |
| NVAX@2004-01-02 | NVAX | -0.047% | -2.4% | 985 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.2% | 989 |
| TDOC@2015-07-01 | TDOC | 0.037% | 1.9% | 1342 |
| TGH@2007-10-10 | TGH | 0.036% | 1.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.036% | 1.8% | 2014 |
| ARIA@2004-01-02 |  | 0.035% | 1.8% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00107 | 281.1% | 0.3019% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00182 | 140.1% | 0.2553% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2322% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00154 | 145.0% | 0.2228% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2217% | -1.1% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00267 | 74.3% | -0.1981% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1844% | 1.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00182 | 101.1% | 0.1841% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00154 | 110.5% | 0.1701% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00084 | 199.7% | -0.1679% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.62% against 1.68%).
- Against the market: long side 1.01% a year (Sharpe 0.45), short side 0.65% (Sharpe 0.39; positive = its names lagged the market); long share 61%. Raw: long 8.88%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.38% | 0.31 | 0.36 |
| mid | 61% | 1.03% | 0.66 | 0.34 |
| high | 16% | 0.27% | 0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.044% | 2.6% | 903 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.4% | 989 |
| CONN@2004-01-02 | CONN | 0.038% | 2.3% | 1970 |
| NVAX@2004-01-02 | NVAX | -0.038% | -2.3% | 985 |
| MRNA@2018-12-07 | MRNA | -0.038% | -2.2% | 525 |
| EDIT@2016-02-03 | EDIT | -0.035% | -2.1% | 1219 |
| ARWR@2004-09-03 | ARWR | 0.034% | 2.0% | 1429 |
| ARIA@2004-01-02 |  | 0.033% | 2.0% | 1257 |
| UNFI@2004-01-02 | UNFI | 0.033% | 1.9% | 2517 |
| TDSC@2004-01-02 | DDD | -0.032% | -1.9% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2696% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2070% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00129 | 140.1% | 0.1803% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00123 | 145.0% | 0.1783% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00101 | 168.1% | -0.1702% | -1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00216 | 74.3% | -0.1607% | -1.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00200 | -74.4% | -0.1488% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00128 | 110.5% | 0.1417% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1384% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1353% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.78 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **4,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
