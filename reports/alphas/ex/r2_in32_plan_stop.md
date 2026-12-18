# r2_in32_plan_stop

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months.

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 21% / 84% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0051 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / -0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.19 |
| residual Sharpe after momentum and reversal | 0.37 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.37 |
| rank IC x 100 | -0.20 | -0.21 |
| IC t-stat | -1.15 | -1.46 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.59 |
| Sharpe, gross, best-net half-life | 0.53 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.37** | 0.34 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.37 | 0.19 | 0.35 | 0.00 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.22 | 0.06 | -0.02 | 0.06 | 0.50 | -0.03 | 0.48 | 0.00 | -0.41 | -0.39 | -0.38 | -0.37 | 0.38 | 0.52 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.37 | 0.11% | 0.69% | 5.4% |
| 2 | 0.09 | 0.37 | 0.27% | 0.52% | 4.1% |
| 5 | 0.13 | 0.38 | 0.37% | 0.44% | 3.5% |
| 10 | 0.15 | 0.38 | 0.42% | 0.40% | 3.1% |
| 20 | 0.20 | 0.42 | 0.54% | 0.36% | 2.9% |
| 40 | 0.28 | 0.50 | 0.78% | 0.33% | 2.6% |
| 60 | 0.33 | 0.53 | 0.89% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.21 | -0.22 | -0.23 | -0.25 | -0.25 | -0.26 | -0.25 | -0.24 | -0.24 | -0.25 | -0.24 | -0.24 | -0.25 | -0.26 | -0.25 | -0.26 | -0.25 | -0.24 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.79 | 0.52 | -0.08 | -0.52 | 0.79 | 0.52 |
| 2013 | -0.18 | 0.67 | 0.34 | 1.04 | 0.55 | 0.67 | 0.34 |
| 2014 | 0.01 | 1.36 | 1.13 | 1.35 | 1.00 | 1.36 | 1.13 |
| 2015 | -0.70 | 0.21 | -0.04 | 0.05 | -0.34 | 0.21 | -0.04 |
| 2016 | 0.57 | -1.91 | -2.13 | -1.06 | -1.40 | -1.91 | -2.13 |
| 2017 | -0.34 | 1.04 | 0.79 | 0.81 | 0.46 | 1.04 | 0.79 |
| 2018 | -0.62 | 1.83 | 1.63 | 1.06 | 0.72 | 1.83 | 1.63 |
| 2019 | -0.94 | -0.17 | -0.37 | -0.52 | -0.84 | -0.17 | -0.37 |
| 2020 | -0.57 | 2.26 | 2.10 | 2.04 | 1.80 | 2.26 | 2.10 |
| 2021 | 0.69 | -0.98 | -1.14 | -1.10 | -1.37 | -0.98 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 148% of the gross P&L (21% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.51% against 1.45%).
- Against the market: long side 2.04% a year (Sharpe 0.54), short side -0.56% (Sharpe -0.32; positive = its names lagged the market); long share 138%. Raw: long 9.87%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.51% | 0.54 | 0.26 |
| mid | -6% | -0.09% | -0.07 | 0.31 |
| high | 71% | 1.02% | 0.54 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.217% | 15.0% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.164% | 11.3% | 2014 |
| AMD@2004-01-02 | AMD | 0.114% | 7.9% | 1532 |
| TTD@2016-09-21 | TTD | 0.114% | 7.9% | 1070 |
| FB@2012-05-18 | FB | 0.112% | 7.8% | 2162 |
| CRM@2004-06-23 | CRM | 0.101% | 7.0% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.100% | 6.9% | 1300 |
| VRTX@2004-01-02 | VRTX | 0.100% | 6.9% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.098% | 6.8% | 1826 |
| CIEN@2004-01-02 | CIEN | 0.097% | 6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00578 | 281.1% | 1.6252% | 11.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00390 | 92.8% | 0.3622% | 2.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00580 | 61.6% | 0.3570% | 2.5% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00649 | 52.6% | 0.3415% | 2.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00629 | 52.1% | 0.3277% | 2.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00520 | 55.4% | 0.2878% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2480% | -1.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00287 | -85.4% | -0.2450% | -1.7% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2394% | -1.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00359 | 65.0% | 0.2330% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 266% of the gross P&L (27% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.05% against 1.05%).
- Against the market: long side 1.41% a year (Sharpe 0.34), short side -0.31% (Sharpe -0.16; positive = its names lagged the market); long share 129%. Raw: long 9.23%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.52% | 0.46 | 0.25 |
| mid | -54% | -0.57% | -0.40 | 0.31 |
| high | 105% | 1.10% | 0.56 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.201% | 19.1% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.159% | 15.1% | 2517 |
| AMD@2004-01-02 | AMD | 0.148% | 14.0% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.118% | 11.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.118% | 11.2% | 2014 |
| VEEV@2013-10-16 | VEEV | 0.116% | 11.1% | 1826 |
| TTD@2016-09-21 | TTD | 0.114% | 10.8% | 1070 |
| Z@2011-07-20 | Z | 0.110% | 10.5% | 2391 |
| CRM@2004-06-23 | CRM | 0.109% | 10.4% | 2517 |
| ANET@2014-06-06 | ANET | 0.107% | 10.1% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00549 | 281.1% | 1.5435% | 14.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00688 | 92.8% | 0.6383% | 6.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00648 | 72.9% | 0.4719% | 4.5% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01307 | -34.3% | -0.4482% | -4.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00513 | -85.4% | -0.4381% | -4.2% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00437 | 92.4% | 0.4038% | 3.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00388 | -92.8% | -0.3598% | -3.4% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00648 | 52.6% | 0.3411% | 3.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00551 | 61.6% | 0.3397% | 3.2% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00540 | 61.9% | 0.3341% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.15 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **69,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
