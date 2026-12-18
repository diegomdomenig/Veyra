# r2_in32_plan_stop__h120

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 120); 4 of 5 months (variant d).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 19% / 66% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0059 / -2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / -0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.38 | 0.18 |
| residual Sharpe after momentum and reversal | 0.45 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.44 |
| rank IC x 100 | -0.15 | -0.17 |
| IC t-stat | -1.08 | -1.40 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.57 |
| Sharpe, gross, best-net half-life | 0.59 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.45** | 0.31 | 0.01 | 0.31 |
| unsmoothed (h0) | 0.38 | 0.17 | 0.33 | 0.02 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | 0.22 | 0.06 | -0.02 | 0.07 | 0.49 | -0.02 | 0.50 | 0.00 | -0.42 | -0.40 | -0.39 | -0.37 | 0.39 | 0.54 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.38 | 0.24% | 0.47% | 3.7% |
| 2 | 0.15 | 0.40 | 0.38% | 0.39% | 3.1% |
| 5 | 0.18 | 0.42 | 0.47% | 0.35% | 2.7% |
| 10 | 0.22 | 0.45 | 0.55% | 0.32% | 2.6% |
| 20 | 0.28 | 0.50 | 0.70% | 0.31% | 2.4% |
| 40 | 0.35 | 0.57 | 0.88% | 0.29% | 2.3% |
| 60 | 0.37 | 0.59 | 0.94% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.17 | -0.16 | -0.17 | -0.18 | -0.17 | -0.17 | -0.16 | -0.15 | -0.14 | -0.15 | -0.15 | -0.16 | -0.16 | -0.14 | -0.14 | -0.15 | -0.14 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.99 | 0.71 | 0.29 | -0.09 | 0.99 | 0.71 |
| 2013 | -0.53 | 0.39 | 0.05 | 0.30 | -0.16 | 0.39 | 0.05 |
| 2014 | -0.02 | 1.36 | 1.10 | 1.01 | 0.65 | 1.36 | 1.10 |
| 2015 | -0.49 | 0.62 | 0.36 | 0.27 | -0.05 | 0.62 | 0.36 |
| 2016 | 0.32 | -2.01 | -2.23 | -1.73 | -2.02 | -2.01 | -2.23 |
| 2017 | -0.28 | 1.30 | 1.04 | 1.26 | 0.93 | 1.30 | 1.04 |
| 2018 | -0.24 | 1.96 | 1.75 | 1.35 | 1.07 | 1.96 | 1.75 |
| 2019 | -0.66 | -0.28 | -0.49 | -0.32 | -0.60 | -0.28 | -0.49 |
| 2020 | -0.31 | 2.35 | 2.19 | 2.28 | 2.07 | 2.35 | 2.19 |
| 2021 | 0.72 | -0.91 | -1.08 | -1.17 | -1.40 | -0.91 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 123% of the gross P&L (19% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.59% against 1.47%).
- Against the market: long side 2.02% a year (Sharpe 0.59), short side -0.53% (Sharpe -0.33; positive = its names lagged the market); long share 136%. Raw: long 9.87%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.37% | 0.42 | 0.26 |
| mid | 8% | 0.12% | 0.11 | 0.32 |
| high | 67% | 0.98% | 0.58 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.191% | 12.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.121% | 8.2% | 2014 |
| TTD@2016-09-21 | TTD | 0.093% | 6.3% | 1070 |
| CRM@2004-06-23 | CRM | 0.089% | 6.1% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.085% | 5.7% | 2517 |
| FB@2012-05-18 | FB | 0.082% | 5.6% | 2162 |
| VEEV@2013-10-16 | VEEV | 0.079% | 5.4% | 1826 |
| VRTX@2004-01-02 | VRTX | 0.079% | 5.4% | 2517 |
| RNG@2013-09-27 | RNG | 0.079% | 5.4% | 1616 |
| NOW@2012-06-29 | NOW | 0.078% | 5.3% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00380 | 281.1% | 1.0673% | 7.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00463 | 55.4% | 0.2564% | 1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00270 | 92.4% | 0.2496% | 1.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00380 | 61.6% | 0.2344% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2324% | -1.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00241 | 92.8% | 0.2238% | 1.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00336 | 65.0% | 0.2183% | 1.5% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00413 | 52.6% | 0.2175% | 1.5% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00417 | 52.1% | 0.2172% | 1.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00276 | 78.7% | 0.2171% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 172% of the gross P&L (22% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.02% against 0.96%).
- Against the market: long side 1.36% a year (Sharpe 0.37), short side -0.37% (Sharpe -0.22; positive = its names lagged the market); long share 138%. Raw: long 9.20%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.35% | 0.38 | 0.26 |
| mid | -28% | -0.26% | -0.23 | 0.32 |
| high | 91% | 0.87% | 0.50 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.167% | 17.4% | 2517 |
| TTD@2016-09-21 | TTD | 0.103% | 10.7% | 1070 |
| AMD@2004-01-02 | AMD | 0.091% | 9.5% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.083% | 8.7% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.083% | 8.6% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.082% | 8.5% | 1826 |
| ANET@2014-06-06 | ANET | 0.077% | 8.1% | 1660 |
| FIVN@2014-04-04 | FIVN | 0.075% | 7.8% | 1300 |
| CRM@2004-06-23 | CRM | 0.075% | 7.8% | 2517 |
| FB@2012-05-18 | FB | 0.072% | 7.5% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00326 | 281.1% | 0.9173% | 9.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00466 | 92.8% | 0.4322% | 4.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00480 | 72.9% | 0.3498% | 3.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00387 | -85.4% | -0.3305% | -3.5% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00310 | 92.4% | 0.2863% | 3.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00491 | 55.4% | 0.2715% | 2.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00294 | -89.9% | -0.2639% | -2.8% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00492 | 52.6% | 0.2588% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00275 | -92.8% | -0.2547% | -2.7% | yes |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.00723 | -34.3% | -0.2480% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.16 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **70,184**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
