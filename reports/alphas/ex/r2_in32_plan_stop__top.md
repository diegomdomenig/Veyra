# r2_in32_plan_stop__top

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; CEO, CFO, COO, president or chair only, x = 1; score DEC(x, 60); 4 of 5 months.

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 312% / 28% / 124% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0033 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -0.74% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.23 | 0.11 |
| residual Sharpe after momentum and reversal | 0.27 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.28 |
| rank IC x 100 | -0.38 | -0.36 |
| IC t-stat | -1.93 | -2.18 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.36 |
| Sharpe, gross, best-net half-life | 0.42 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.27** | 0.32 | -0.00 | 0.25 |
| unsmoothed (h0) | 0.23 | 0.07 | 0.35 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.16 | 0.05 | -0.04 | 0.03 | 0.45 | -0.01 | 0.43 | 0.02 | -0.33 | -0.33 | -0.32 | -0.31 | 0.32 | 0.39 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.23 | -0.25% | 0.77% | 6.1% |
| 2 | -0.01 | 0.23 | -0.03% | 0.57% | 4.5% |
| 5 | 0.03 | 0.25 | 0.09% | 0.48% | 3.8% |
| 10 | 0.05 | 0.26 | 0.16% | 0.43% | 3.4% |
| 20 | 0.11 | 0.31 | 0.35% | 0.38% | 3.0% |
| 40 | 0.20 | 0.40 | 0.60% | 0.34% | 2.7% |
| 60 | 0.22 | 0.42 | 0.65% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.41 | -0.40 | -0.41 | -0.42 | -0.43 | -0.42 | -0.41 | -0.40 | -0.37 | -0.42 | -0.40 | -0.44 | -0.43 | -0.45 | -0.43 | -0.43 | -0.43 | -0.42 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.48 | 0.24 | -0.90 | -1.26 | 0.48 | 0.24 |
| 2013 | -0.46 | -0.51 | -0.81 | -0.54 | -0.96 | -0.51 | -0.81 |
| 2014 | 0.03 | 1.59 | 1.44 | 1.29 | 1.04 | 1.59 | 1.44 |
| 2015 | -1.43 | -0.04 | -0.31 | -0.92 | -1.30 | -0.04 | -0.31 |
| 2016 | 0.74 | -0.85 | -1.06 | -0.32 | -0.68 | -0.85 | -1.06 |
| 2017 | -0.75 | 0.81 | 0.57 | 1.41 | 1.10 | 0.81 | 0.57 |
| 2018 | -0.69 | 0.97 | 0.76 | 0.01 | -0.33 | 0.97 | 0.76 |
| 2019 | -1.15 | -0.48 | -0.69 | 0.01 | -0.29 | -0.48 | -0.69 |
| 2020 | -0.61 | 2.15 | 2.00 | 1.94 | 1.72 | 2.15 | 2.00 |
| 2021 | 0.67 | -1.11 | -1.27 | -1.02 | -1.28 | -1.11 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: 312% of the gross P&L (28% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.25% against 1.22%).
- Against the market: long side 2.01% a year (Sharpe 0.49), short side -0.74% (Sharpe -0.38; positive = its names lagged the market); long share 158%. Raw: long 9.83%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.50% | 0.43 | 0.26 |
| mid | 7% | 0.08% | 0.05 | 0.32 |
| high | 53% | 0.64% | 0.35 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.346% | 28.3% | 2014 |
| AMD@2004-01-02 | AMD | 0.238% | 19.4% | 1532 |
| MPWR@2004-11-19 | MPWR | 0.141% | 11.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.136% | 11.1% | 2517 |
| CRM@2004-06-23 | CRM | 0.125% | 10.2% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.116% | 9.4% | 2078 |
| GSHD@2018-04-27 | GSHD | 0.108% | 8.8% | 610 |
| FIRE@2007-03-09 |  | 0.105% | 8.5% | 462 |
| TTD@2016-09-21 | TTD | 0.104% | 8.5% | 1070 |
| N@2007-12-20 |  | 0.103% | 8.4% | 1238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01053 | 281.1% | 2.9609% | 24.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01054 | 61.6% | 0.6491% | 5.3% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.01159 | 52.1% | 0.6042% | 4.9% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.01203 | -46.0% | -0.5536% | -4.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00732 | 65.0% | 0.4755% | 3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00544 | -85.4% | -0.4646% | -3.8% | yes |
| 2012-02-22 | FIRE@2007-03-09 | FIRE | 0.01544 | 26.1% | 0.4036% | 3.3% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.00787 | -49.4% | -0.3892% | -3.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00413 | -89.9% | -0.3709% | -3.0% | yes |
| 2012-07-23 | PEET@2004-01-02 | PEET | 0.01256 | 27.8% | 0.3492% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 704% of the gross P&L (38% of the absolute contributions); top 10 names: 210%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.74% against 0.77%).
- Against the market: long side 1.39% a year (Sharpe 0.30), short side -0.55% (Sharpe -0.27; positive = its names lagged the market); long share 166%. Raw: long 9.17%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.36% | 0.23 | 0.26 |
| mid | -70% | -0.54% | -0.28 | 0.32 |
| high | 123% | 0.95% | 0.42 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.342% | 44.2% | 2011 |
| TSLA@2010-06-29 | TSLA | 0.236% | 30.6% | 2514 |
| AMD@2004-01-02 | AMD | 0.215% | 27.9% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.180% | 23.3% | 2514 |
| CYTK@2004-04-29 | CYTK | 0.177% | 22.9% | 1155 |
| Z@2011-07-20 | Z | 0.175% | 22.7% | 2388 |
| TTD@2016-09-21 | TTD | 0.175% | 22.6% | 1070 |
| SOLR@2008-07-24 |  | -0.165% | -21.3% | 506 |
| CRM@2004-06-23 | CRM | 0.145% | 18.7% | 2514 |
| ANET@2014-06-06 | ANET | 0.144% | 18.6% | 1657 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00936 | 281.1% | 2.6321% | 34.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01406 | 72.9% | 1.0245% | 13.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00964 | 92.4% | 0.8912% | 11.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00925 | -92.8% | -0.8576% | -11.1% | yes |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.02254 | -34.3% | -0.7727% | -10.0% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | 0.01524 | -49.4% | -0.7537% | -9.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00868 | -85.4% | -0.7408% | -9.6% | yes |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.01671 | -44.2% | -0.7391% | -9.6% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.01273 | -53.5% | -0.6815% | -8.8% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | 0.01300 | 48.2% | 0.6266% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.25 | -0.58 |

## Trials

Trials in this window, every evaluation counted: **70,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
