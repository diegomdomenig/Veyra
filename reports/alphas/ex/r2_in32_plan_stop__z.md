# r2_in32_plan_stop__z

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; z transform (owners and decay size the bet).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 22% / 85% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.17% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.23 |
| residual Sharpe after momentum and reversal | 0.40 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.39 |
| rank IC x 100 | -0.21 | -0.20 |
| IC t-stat | -1.26 | -1.41 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.74 |
| Sharpe, gross, best-net half-life | 0.56 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.40** | 0.36 | 0.02 | 0.33 |
| unsmoothed (h0) | 0.41 | 0.27 | 0.37 | -0.01 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.21 | 0.06 | -0.03 | 0.06 | 0.51 | -0.03 | 0.48 | 0.01 | -0.40 | -0.38 | -0.37 | -0.36 | 0.37 | 0.51 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.41 | 0.40% | 0.61% | 4.9% |
| 2 | 0.14 | 0.40 | 0.43% | 0.54% | 4.3% |
| 5 | 0.17 | 0.42 | 0.51% | 0.48% | 3.8% |
| 10 | 0.20 | 0.43 | 0.59% | 0.43% | 3.4% |
| 20 | 0.25 | 0.47 | 0.72% | 0.38% | 3.0% |
| 40 | 0.33 | 0.53 | 0.93% | 0.34% | 2.7% |
| 60 | 0.36 | 0.56 | 1.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.23 | -0.23 | -0.25 | -0.26 | -0.25 | -0.25 | -0.24 | -0.24 | -0.24 | -0.22 | -0.22 | -0.24 | -0.26 | -0.24 | -0.24 | -0.25 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.90 | 0.62 | -0.27 | -0.66 | 0.90 | 0.62 |
| 2013 | -0.32 | 0.61 | 0.28 | 0.87 | 0.45 | 0.61 | 0.28 |
| 2014 | -0.05 | 1.43 | 1.24 | 1.35 | 1.07 | 1.43 | 1.24 |
| 2015 | -0.71 | 0.14 | -0.11 | 0.11 | -0.23 | 0.14 | -0.11 |
| 2016 | 0.50 | -1.77 | -1.98 | -0.92 | -1.20 | -1.77 | -1.98 |
| 2017 | -0.24 | 1.10 | 0.84 | 1.02 | 0.71 | 1.10 | 0.84 |
| 2018 | -0.80 | 1.73 | 1.53 | 1.10 | 0.80 | 1.73 | 1.53 |
| 2019 | -0.92 | -0.13 | -0.33 | -0.39 | -0.66 | -0.13 | -0.33 |
| 2020 | -0.49 | 2.23 | 2.08 | 2.17 | 1.96 | 2.23 | 2.08 |
| 2021 | 0.75 | -1.00 | -1.17 | -1.20 | -1.44 | -1.00 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 151% of the gross P&L (22% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.61% against 1.59%).
- Against the market: long side 2.17% a year (Sharpe 0.56), short side -0.55% (Sharpe -0.31; positive = its names lagged the market); long share 134%. Raw: long 10.00%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.53% | 0.53 | 0.26 |
| mid | -3% | -0.04% | -0.03 | 0.32 |
| high | 70% | 1.11% | 0.57 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.234% | 14.8% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.201% | 12.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.142% | 8.9% | 1532 |
| FB@2012-05-18 | FB | 0.129% | 8.2% | 2162 |
| TTD@2016-09-21 | TTD | 0.120% | 7.6% | 1070 |
| CRM@2004-06-23 | CRM | 0.113% | 7.1% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.113% | 7.1% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.103% | 6.5% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.100% | 6.3% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.097% | 6.1% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00767 | 281.1% | 2.1553% | 13.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00768 | 61.6% | 0.4731% | 3.0% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00723 | 52.1% | 0.3770% | 2.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00694 | 52.6% | 0.3650% | 2.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00392 | 92.8% | 0.3637% | 2.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00377 | -85.4% | -0.3218% | -2.0% | yes |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00575 | 55.4% | 0.3185% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00089 | 295.4% | -0.2618% | -1.7% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.00537 | -46.0% | -0.2472% | -1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00264 | 92.4% | 0.2441% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 303% of the gross P&L (30% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.18% against 1.26%).
- Against the market: long side 1.60% a year (Sharpe 0.37), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share 122%. Raw: long 9.42%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.39% | 0.32 | 0.25 |
| mid | -22% | -0.28% | -0.18 | 0.31 |
| high | 91% | 1.15% | 0.55 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.179% | 14.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.174% | 13.8% | 2014 |
| VRTX@2004-01-02 | VRTX | 0.167% | 13.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.156% | 12.4% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.139% | 11.0% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.119% | 9.5% | 1826 |
| CRM@2004-06-23 | CRM | 0.119% | 9.5% | 2517 |
| FB@2012-05-18 | FB | 0.113% | 9.0% | 2162 |
| ANET@2014-06-06 | ANET | 0.112% | 8.9% | 1660 |
| TTD@2016-09-21 | TTD | 0.112% | 8.9% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00643 | 281.1% | 1.8076% | 14.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00958 | 92.8% | 0.8888% | 7.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00923 | 72.9% | 0.6726% | 5.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00691 | -85.4% | -0.5901% | -4.7% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00601 | 92.4% | 0.5550% | 4.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00587 | -92.8% | -0.5445% | -4.3% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00875 | 52.6% | 0.4606% | 3.7% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01340 | -34.3% | -0.4594% | -3.7% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00724 | 61.9% | 0.4481% | 3.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00715 | 57.8% | 0.4137% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.17 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **70,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
