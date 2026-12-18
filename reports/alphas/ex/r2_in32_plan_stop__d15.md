# r2_in32_plan_stop__d15

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 15th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; check date D = the 15th session (late filers have more time to show up).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 21% / 82% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0076 / -2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / -0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.18 |
| residual Sharpe after momentum and reversal | 0.36 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.38 |
| rank IC x 100 | -0.23 | -0.25 |
| IC t-stat | -1.37 | -1.74 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.57 |
| Sharpe, gross, best-net half-life | 0.53 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.36** | 0.35 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.38 | 0.18 | 0.36 | 0.02 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.22 | 0.05 | -0.02 | 0.06 | 0.51 | -0.04 | 0.49 | 0.01 | -0.41 | -0.38 | -0.37 | -0.37 | 0.39 | 0.52 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.38 | 0.15% | 0.69% | 5.5% |
| 2 | 0.13 | 0.40 | 0.37% | 0.52% | 4.1% |
| 5 | 0.15 | 0.40 | 0.44% | 0.44% | 3.5% |
| 10 | 0.16 | 0.39 | 0.46% | 0.40% | 3.2% |
| 20 | 0.19 | 0.41 | 0.54% | 0.36% | 2.9% |
| 40 | 0.28 | 0.49 | 0.79% | 0.33% | 2.6% |
| 60 | 0.33 | 0.53 | 0.91% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.22 | -0.23 | -0.22 | -0.21 | -0.24 | -0.25 | -0.26 | -0.25 | -0.24 | -0.23 | -0.23 | -0.22 | -0.23 | -0.23 | -0.23 | -0.19 | -0.17 | -0.18 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.84 | 0.56 | -0.02 | -0.45 | 0.84 | 0.56 |
| 2013 | -0.15 | 0.59 | 0.25 | 1.39 | 0.89 | 0.59 | 0.25 |
| 2014 | -0.16 | 1.27 | 1.05 | 0.73 | 0.34 | 1.27 | 1.05 |
| 2015 | -0.61 | 0.39 | 0.13 | 0.23 | -0.17 | 0.39 | 0.13 |
| 2016 | 0.41 | -2.16 | -2.38 | -1.67 | -2.03 | -2.16 | -2.38 |
| 2017 | -0.44 | 0.99 | 0.73 | 1.23 | 0.86 | 0.99 | 0.73 |
| 2018 | -0.66 | 2.03 | 1.83 | 1.24 | 0.90 | 2.03 | 1.83 |
| 2019 | -0.93 | -0.38 | -0.58 | -0.46 | -0.78 | -0.38 | -0.58 |
| 2020 | -0.72 | 2.25 | 2.10 | 2.02 | 1.78 | 2.25 | 2.10 |
| 2021 | 0.79 | -0.82 | -0.98 | -0.94 | -1.21 | -0.82 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 152% of the gross P&L (21% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.56% against 1.47%).
- Against the market: long side 2.09% a year (Sharpe 0.55), short side -0.59% (Sharpe -0.34; positive = its names lagged the market); long share 139%. Raw: long 9.92%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.52% | 0.56 | 0.25 |
| mid | 4% | 0.06% | 0.05 | 0.32 |
| high | 61% | 0.89% | 0.46 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.216% | 14.7% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.162% | 11.0% | 2014 |
| AMD@2004-01-02 | AMD | 0.118% | 8.1% | 1532 |
| TTD@2016-09-21 | TTD | 0.115% | 7.8% | 1070 |
| FB@2012-05-18 | FB | 0.108% | 7.4% | 2162 |
| FIVN@2014-04-04 | FIVN | 0.099% | 6.8% | 1300 |
| VRTX@2004-01-02 | VRTX | 0.099% | 6.8% | 2517 |
| CRM@2004-06-23 | CRM | 0.096% | 6.6% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.094% | 6.4% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.091% | 6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00571 | 281.1% | 1.6039% | 10.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00571 | 61.6% | 0.3516% | 2.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00637 | 52.6% | 0.3351% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00352 | 92.8% | 0.3269% | 2.2% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00605 | 52.1% | 0.3153% | 2.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00502 | 55.4% | 0.2779% | 1.9% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.00561 | -46.0% | -0.2582% | -1.8% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00433 | 59.1% | 0.2559% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2462% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2386% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 280% of the gross P&L (27% of the absolute contributions); top 10 names: 122%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.14% against 1.10%).
- Against the market: long side 1.52% a year (Sharpe 0.37), short side -0.37% (Sharpe -0.19; positive = its names lagged the market); long share 132%. Raw: long 9.34%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.62% | 0.55 | 0.25 |
| mid | -58% | -0.63% | -0.46 | 0.32 |
| high | 101% | 1.11% | 0.55 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.206% | 18.8% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.177% | 16.1% | 2517 |
| TTD@2016-09-21 | TTD | 0.172% | 15.7% | 1070 |
| AMD@2004-01-02 | AMD | 0.158% | 14.4% | 1532 |
| VEEV@2013-10-16 | VEEV | 0.124% | 11.3% | 1826 |
| CRM@2004-06-23 | CRM | 0.118% | 10.8% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.105% | 9.6% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.097% | 8.9% | 1300 |
| ICPT@2012-10-11 | ICPT | 0.092% | 8.4% | 2014 |
| Z@2011-07-20 | Z | 0.092% | 8.3% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00428 | 281.1% | 1.2033% | 11.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00716 | 92.8% | 0.6638% | 6.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00544 | 92.4% | 0.5028% | 4.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00647 | 72.9% | 0.4713% | 4.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00519 | -85.4% | -0.4433% | -4.0% | yes |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00641 | -60.0% | -0.3845% | -3.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00404 | -92.8% | -0.3751% | -3.4% | yes |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00812 | -44.2% | -0.3592% | -3.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00558 | 61.9% | 0.3454% | 3.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00616 | 55.4% | 0.3413% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.19 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **69,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
