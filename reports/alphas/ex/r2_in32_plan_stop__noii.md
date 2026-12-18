# r2_in32_plan_stop__noii

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; without condition (ii) (roster still required).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 21% / 67% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0053 / -1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.21% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.30% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.25 |
| residual Sharpe after momentum and reversal | 0.49 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.45 |
| rank IC x 100 | -0.14 | -0.19 |
| IC t-stat | -0.82 | -1.34 |
| P&L t-stat, gross, unsmoothed | 1.40 | 0.81 |
| Sharpe, gross, best-net half-life | 0.63 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.49** | 0.36 | 0.01 | 0.33 |
| unsmoothed (h0) | 0.45 | 0.28 | 0.36 | 0.01 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.23 | 0.06 | -0.02 | 0.07 | 0.52 | -0.03 | 0.49 | -0.01 | -0.41 | -0.40 | -0.39 | -0.38 | 0.38 | 0.54 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.45 | 0.36% | 0.68% | 5.4% |
| 2 | 0.18 | 0.45 | 0.52% | 0.52% | 4.1% |
| 5 | 0.22 | 0.46 | 0.63% | 0.44% | 3.5% |
| 10 | 0.24 | 0.47 | 0.68% | 0.40% | 3.1% |
| 20 | 0.29 | 0.51 | 0.83% | 0.36% | 2.9% |
| 40 | 0.39 | 0.59 | 1.08% | 0.33% | 2.6% |
| 60 | 0.43 | 0.63 | 1.21% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.16 | -0.17 | -0.17 | -0.19 | -0.20 | -0.21 | -0.21 | -0.20 | -0.19 | -0.20 | -0.18 | -0.19 | -0.20 | -0.20 | -0.19 | -0.20 | -0.19 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.45 | 0.18 | -0.22 | -0.65 | 0.45 | 0.18 |
| 2013 | -0.18 | 1.27 | 0.96 | 1.28 | 0.79 | 1.27 | 0.96 |
| 2014 | 0.19 | 1.79 | 1.58 | 1.71 | 1.36 | 1.79 | 1.58 |
| 2015 | -0.61 | 0.28 | 0.04 | -0.14 | -0.51 | 0.28 | 0.04 |
| 2016 | 0.60 | -1.86 | -2.08 | -1.13 | -1.47 | -1.86 | -2.08 |
| 2017 | -0.29 | 1.32 | 1.07 | 0.99 | 0.64 | 1.32 | 1.07 |
| 2018 | -0.61 | 1.84 | 1.65 | 1.14 | 0.80 | 1.84 | 1.65 |
| 2019 | -0.84 | -0.11 | -0.31 | -0.44 | -0.75 | -0.11 | -0.31 |
| 2020 | -0.57 | 2.26 | 2.11 | 2.07 | 1.83 | 2.26 | 2.11 |
| 2021 | 0.72 | -0.91 | -1.08 | -0.83 | -1.09 | -0.91 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 127% of the gross P&L (21% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.87% against 1.77%).
- Against the market: long side 2.30% a year (Sharpe 0.60), short side -0.49% (Sharpe -0.28; positive = its names lagged the market); long share 127%. Raw: long 10.13%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.49% | 0.52 | 0.26 |
| mid | 10% | 0.17% | 0.14 | 0.32 |
| high | 62% | 1.11% | 0.58 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.206% | 11.6% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.151% | 8.5% | 2014 |
| TTD@2016-09-21 | TTD | 0.131% | 7.4% | 1070 |
| VEEV@2013-10-16 | VEEV | 0.109% | 6.2% | 1826 |
| AMD@2004-01-02 | AMD | 0.105% | 5.9% | 1532 |
| FB@2012-05-18 | FB | 0.104% | 5.9% | 2162 |
| CRM@2004-06-23 | CRM | 0.099% | 5.6% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.094% | 5.3% | 1300 |
| VRTX@2004-01-02 | VRTX | 0.091% | 5.2% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.091% | 5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00534 | 281.1% | 1.5012% | 8.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00756 | -48.6% | -0.3670% | -2.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00367 | 92.8% | 0.3404% | 1.9% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00628 | 52.6% | 0.3305% | 1.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00535 | 61.6% | 0.3297% | 1.9% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00594 | 52.1% | 0.3098% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00095 | 295.4% | -0.2819% | -1.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00481 | 55.4% | 0.2662% | 1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00118 | 199.7% | -0.2358% | -1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00244 | 92.4% | 0.2254% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 209% of the gross P&L (27% of the absolute contributions); top 10 names: 92%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.26% against 1.30%).
- Against the market: long side 1.65% a year (Sharpe 0.39), short side -0.29% (Sharpe -0.15; positive = its names lagged the market); long share 122%. Raw: long 9.46%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.54% | 0.48 | 0.25 |
| mid | -25% | -0.33% | -0.23 | 0.32 |
| high | 83% | 1.08% | 0.55 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.185% | 14.3% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.144% | 11.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.138% | 10.6% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.112% | 8.6% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.108% | 8.3% | 1826 |
| CRM@2004-06-23 | CRM | 0.106% | 8.2% | 2517 |
| Z@2011-07-20 | Z | 0.103% | 8.0% | 2391 |
| TTD@2016-09-21 | TTD | 0.103% | 7.9% | 1070 |
| ICPT@2012-10-11 | ICPT | 0.103% | 7.9% | 2014 |
| ANET@2014-06-06 | ANET | 0.099% | 7.6% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00500 | 281.1% | 1.4049% | 10.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00678 | 92.8% | 0.6291% | 4.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00635 | 72.9% | 0.4629% | 3.6% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01274 | -34.3% | -0.4367% | -3.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00472 | -85.4% | -0.4032% | -3.1% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00465 | 78.7% | 0.3663% | 2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00389 | 92.4% | 0.3594% | 2.8% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00633 | 52.6% | 0.3331% | 2.6% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00503 | 64.0% | 0.3220% | 2.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00347 | -92.8% | -0.3215% | -2.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.09 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **70,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
