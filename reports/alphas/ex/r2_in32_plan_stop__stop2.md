# r2_in32_plan_stop__stop2

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 2; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months before m; (i) over two months: no sale with a trade date in m or m + 1 known by D (a stopped plan, not a skipped month).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 200% / 23% / 97% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0076 / -2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / -0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.10 |
| residual Sharpe after momentum and reversal | 0.31 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.34 |
| rank IC x 100 | -0.24 | -0.27 |
| IC t-stat | -1.23 | -1.71 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.32 |
| Sharpe, gross, best-net half-life | 0.48 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.31** | 0.31 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.29 | 0.12 | 0.30 | 0.01 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | 0.20 | 0.05 | -0.03 | 0.08 | 0.47 | -0.03 | 0.46 | 0.02 | -0.38 | -0.36 | -0.35 | -0.33 | 0.35 | 0.46 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.29 | -0.11% | 0.72% | 5.7% |
| 2 | 0.02 | 0.29 | 0.06% | 0.54% | 4.3% |
| 5 | 0.04 | 0.29 | 0.12% | 0.46% | 3.7% |
| 10 | 0.06 | 0.29 | 0.16% | 0.42% | 3.3% |
| 20 | 0.09 | 0.32 | 0.24% | 0.38% | 3.0% |
| 40 | 0.20 | 0.42 | 0.53% | 0.34% | 2.7% |
| 60 | 0.27 | 0.48 | 0.70% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.22 | -0.20 | -0.22 | -0.24 | -0.23 | -0.25 | -0.26 | -0.25 | -0.26 | -0.26 | -0.25 | -0.26 | -0.28 | -0.29 | -0.33 | -0.35 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.20 | -0.09 | -1.20 | -1.62 | 0.20 | -0.09 |
| 2013 | -0.44 | 0.66 | 0.33 | 0.83 | 0.36 | 0.66 | 0.33 |
| 2014 | -0.25 | 1.64 | 1.45 | 1.73 | 1.44 | 1.64 | 1.45 |
| 2015 | -0.31 | 0.36 | 0.11 | 0.83 | 0.41 | 0.36 | 0.11 |
| 2016 | 0.73 | -2.12 | -2.35 | -1.73 | -2.13 | -2.12 | -2.35 |
| 2017 | -0.72 | 0.67 | 0.37 | -0.06 | -0.45 | 0.67 | 0.37 |
| 2018 | -0.57 | 1.78 | 1.57 | 1.98 | 1.64 | 1.78 | 1.57 |
| 2019 | -0.78 | 0.37 | 0.17 | -0.10 | -0.40 | 0.37 | 0.17 |
| 2020 | -1.05 | 1.65 | 1.49 | 1.26 | 1.02 | 1.65 | 1.49 |
| 2021 | 0.81 | -0.90 | -1.10 | -1.08 | -1.37 | -0.90 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 200% of the gross P&L (23% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.31% against 1.27%).
- Against the market: long side 1.84% a year (Sharpe 0.50), short side -0.53% (Sharpe -0.30; positive = its names lagged the market); long share 140%. Raw: long 9.66%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.18% | 0.18 | 0.25 |
| mid | 23% | 0.29% | 0.21 | 0.32 |
| high | 63% | 0.80% | 0.46 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.248% | 19.5% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.183% | 14.4% | 2517 |
| TTD@2016-09-21 | TTD | 0.133% | 10.5% | 1070 |
| SNTS@2004-04-01 |  | 0.115% | 9.1% | 377 |
| ILMN@2004-01-02 | ILMN | 0.113% | 8.9% | 2517 |
| SNX@2004-01-02 | SNX | 0.093% | 7.3% | 2517 |
| FB@2012-05-18 | FB | 0.089% | 7.0% | 2162 |
| CRM@2004-06-23 | CRM | 0.088% | 6.9% | 2517 |
| ANET@2014-06-06 | ANET | 0.086% | 6.8% | 1660 |
| DXCM@2005-04-14 | DXCM | 0.084% | 6.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00789 | 281.1% | 2.2181% | 17.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00793 | 61.6% | 0.4887% | 3.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00393 | -89.9% | -0.3536% | -2.8% | yes |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00762 | -44.2% | -0.3369% | -2.7% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00565 | 59.1% | 0.3337% | 2.6% |  |
| 2019-12-04 | ALLK@2018-07-19 | ALLK | 0.00679 | 43.6% | 0.2957% | 2.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00432 | 65.0% | 0.2806% | 2.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00408 | 67.6% | 0.2757% | 2.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00464 | 55.4% | 0.2571% | 2.0% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.00516 | -48.1% | -0.2482% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 473% of the gross P&L (32% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.81% against 0.86%).
- Against the market: long side 1.36% a year (Sharpe 0.32), short side -0.43% (Sharpe -0.20; positive = its names lagged the market); long share 146%. Raw: long 9.18%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.32% | 0.27 | 0.25 |
| mid | -34% | -0.29% | -0.17 | 0.32 |
| high | 97% | 0.83% | 0.44 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.274% | 32.0% | 2013 |
| TSLA@2010-06-29 | TSLA | 0.163% | 19.1% | 2516 |
| TTD@2016-09-21 | TTD | 0.152% | 17.8% | 1070 |
| VRTX@2004-01-02 | VRTX | 0.144% | 16.8% | 2516 |
| CIEN@2004-01-02 | CIEN | 0.113% | 13.2% | 2516 |
| ILMN@2004-01-02 | ILMN | 0.110% | 12.8% | 2516 |
| CYTK@2004-04-29 | CYTK | 0.108% | 12.7% | 1155 |
| VEEV@2013-10-16 | VEEV | 0.107% | 12.5% | 1825 |
| CRM@2004-06-23 | CRM | 0.104% | 12.1% | 2516 |
| BLUE@2013-06-19 | BLUE | 0.090% | 10.5% | 1867 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00832 | 281.1% | 2.3391% | 27.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00856 | -89.9% | -0.7691% | -9.0% | yes |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00907 | -60.0% | -0.5440% | -6.4% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00818 | 65.0% | 0.5317% | 6.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00562 | 92.4% | 0.5194% | 6.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00835 | 61.6% | 0.5147% | 6.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00860 | 55.4% | 0.4763% | 5.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00742 | 61.9% | 0.4594% | 5.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00780 | 52.6% | 0.4102% | 4.8% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00896 | -44.2% | -0.3963% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.16 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **70,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
