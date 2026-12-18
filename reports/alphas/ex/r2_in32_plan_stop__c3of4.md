# r2_in32_plan_stop__c3of4

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 3 of 4 months (variant a).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 19% / 69% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.12 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0066 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.84% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.25 |
| residual Sharpe after momentum and reversal | 0.39 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.39 |
| rank IC x 100 | -0.17 | -0.16 |
| IC t-stat | -1.12 | -1.25 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.79 |
| Sharpe, gross, best-net half-life | 0.55 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.39** | 0.36 | 0.01 | 0.39 |
| unsmoothed (h0) | 0.47 | 0.32 | 0.36 | -0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.22 | 0.06 | -0.02 | 0.06 | 0.56 | -0.02 | 0.50 | 0.02 | -0.43 | -0.41 | -0.38 | -0.39 | 0.39 | 0.58 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.47 | 0.32% | 0.65% | 5.2% |
| 2 | 0.17 | 0.46 | 0.44% | 0.50% | 4.0% |
| 5 | 0.21 | 0.47 | 0.54% | 0.43% | 3.4% |
| 10 | 0.22 | 0.47 | 0.58% | 0.39% | 3.1% |
| 20 | 0.25 | 0.48 | 0.64% | 0.35% | 2.8% |
| 40 | 0.30 | 0.52 | 0.79% | 0.32% | 2.5% |
| 60 | 0.34 | 0.55 | 0.87% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.22 | -0.21 | -0.20 | -0.18 | -0.18 | -0.19 | -0.21 | -0.21 | -0.20 | -0.20 | -0.21 | -0.21 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.01 | 0.72 | 0.46 | -0.00 | 1.01 | 0.72 |
| 2013 | -0.32 | 0.34 | -0.01 | 0.97 | 0.43 | 0.34 | -0.01 |
| 2014 | -0.10 | 1.31 | 1.05 | 1.09 | 0.69 | 1.31 | 1.05 |
| 2015 | -0.70 | 0.65 | 0.39 | 0.56 | 0.15 | 0.65 | 0.39 |
| 2016 | 0.68 | -1.72 | -1.94 | -1.34 | -1.71 | -1.72 | -1.94 |
| 2017 | -0.31 | 1.21 | 0.95 | 0.78 | 0.39 | 1.21 | 0.95 |
| 2018 | -0.53 | 1.75 | 1.53 | 1.17 | 0.82 | 1.75 | 1.53 |
| 2019 | -0.74 | -0.58 | -0.78 | -0.58 | -0.93 | -0.58 | -0.78 |
| 2020 | -0.47 | 1.98 | 1.83 | 1.85 | 1.64 | 1.98 | 1.83 |
| 2021 | 0.63 | -0.60 | -0.78 | -0.65 | -0.96 | -0.60 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 87% of the gross P&L (19% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.53% against 1.43%).
- Against the market: long side 1.84% a year (Sharpe 0.53), short side -0.38% (Sharpe -0.25; positive = its names lagged the market); long share 126%. Raw: long 9.68%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.41% | 0.45 | 0.26 |
| mid | 5% | 0.08% | 0.07 | 0.32 |
| high | 66% | 0.94% | 0.55 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.168% | 11.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.120% | 8.4% | 2014 |
| TTD@2016-09-21 | TTD | 0.098% | 6.9% | 1070 |
| CIEN@2004-01-02 | CIEN | 0.093% | 6.5% | 2517 |
| AMD@2004-01-02 | AMD | 0.092% | 6.4% | 1532 |
| VRTX@2004-01-02 | VRTX | 0.088% | 6.2% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.087% | 6.1% | 1300 |
| MPWR@2004-11-19 | MPWR | 0.085% | 6.0% | 2517 |
| TWST@2018-10-31 | TWST | 0.080% | 5.6% | 464 |
| FB@2012-05-18 | FB | 0.078% | 5.5% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00416 | 281.1% | 1.1694% | 8.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00327 | -85.4% | -0.2787% | -2.0% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00285 | 92.8% | 0.2642% | 1.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00417 | 61.6% | 0.2572% | 1.8% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00479 | 52.1% | 0.2494% | 1.7% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00457 | 52.6% | 0.2407% | 1.7% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00411 | 55.4% | 0.2278% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00075 | 295.4% | -0.2204% | -1.5% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00327 | 65.0% | 0.2123% | 1.5% |  |
| 2019-08-13 | BE@2018-07-25 | BE | 0.00488 | -42.5% | -0.2072% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 151% of the gross P&L (23% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.22% against 1.22%).
- Against the market: long side 1.50% a year (Sharpe 0.39), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 119%. Raw: long 9.33%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.25% | 0.24 | 0.25 |
| mid | -1% | -0.02% | -0.01 | 0.32 |
| high | 81% | 0.99% | 0.57 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.155% | 12.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.115% | 9.4% | 1532 |
| VRTX@2004-01-02 | VRTX | 0.104% | 8.5% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.098% | 8.1% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.098% | 8.0% | 2517 |
| Z@2011-07-20 | Z | 0.091% | 7.4% | 2391 |
| ICPT@2012-10-11 | ICPT | 0.087% | 7.1% | 2014 |
| VEEV@2013-10-16 | VEEV | 0.083% | 6.8% | 1826 |
| FIVN@2014-04-04 | FIVN | 0.078% | 6.4% | 1300 |
| CRM@2004-06-23 | CRM | 0.078% | 6.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00403 | 281.1% | 1.1330% | 9.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00449 | 92.8% | 0.4168% | 3.4% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01046 | -34.3% | -0.3586% | -2.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00433 | 72.9% | 0.3158% | 2.6% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | 0.00551 | 57.2% | 0.3152% | 2.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00368 | -85.4% | -0.3140% | -2.6% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00333 | 92.4% | 0.3077% | 2.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00484 | 55.4% | 0.2681% | 2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00289 | -92.8% | -0.2680% | -2.2% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00405 | 61.6% | 0.2494% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.13 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **69,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
