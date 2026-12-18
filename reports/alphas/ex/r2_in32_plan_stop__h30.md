# r2_in32_plan_stop__h30

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 30); 4 of 5 months (variant d).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 153% / 23% / 88% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.19% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.37 |
| residual Sharpe after momentum and reversal | 0.42 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.38 |
| rank IC x 100 | -0.30 | -0.19 |
| IC t-stat | -1.57 | -1.15 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.18 |
| Sharpe, gross, best-net half-life | 0.57 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.42** | 0.37 | 0.01 | 0.33 |
| unsmoothed (h0) | 0.52 | 0.41 | 0.36 | -0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.22 | 0.06 | -0.03 | 0.05 | 0.51 | -0.03 | 0.46 | 0.01 | -0.39 | -0.38 | -0.37 | -0.36 | 0.36 | 0.50 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.52 | 0.54% | 0.92% | 7.3% |
| 2 | 0.15 | 0.46 | 0.49% | 0.78% | 6.2% |
| 5 | 0.18 | 0.46 | 0.56% | 0.65% | 5.1% |
| 10 | 0.21 | 0.47 | 0.65% | 0.53% | 4.2% |
| 20 | 0.26 | 0.49 | 0.77% | 0.43% | 3.4% |
| 40 | 0.34 | 0.55 | 0.98% | 0.36% | 2.9% |
| 60 | 0.37 | 0.57 | 1.08% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.30 | -0.31 | -0.30 | -0.33 | -0.33 | -0.32 | -0.34 | -0.32 | -0.28 | -0.25 | -0.25 | -0.23 | -0.26 | -0.22 | -0.20 | -0.20 | -0.21 | -0.20 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.81 | 0.52 | -1.19 | -1.63 | 0.81 | 0.52 |
| 2013 | -0.25 | 0.91 | 0.56 | 1.40 | 0.90 | 0.91 | 0.56 |
| 2014 | -0.16 | 1.35 | 1.18 | 1.31 | 0.99 | 1.35 | 1.18 |
| 2015 | -0.56 | 0.29 | 0.03 | 0.03 | -0.37 | 0.29 | 0.03 |
| 2016 | 0.26 | -1.77 | -1.99 | -0.53 | -0.88 | -1.77 | -1.99 |
| 2017 | -0.34 | 1.00 | 0.74 | 0.72 | 0.33 | 1.00 | 0.74 |
| 2018 | -1.07 | 1.72 | 1.51 | 1.11 | 0.74 | 1.72 | 1.51 |
| 2019 | -1.00 | -0.05 | -0.25 | 0.15 | -0.19 | -0.05 | -0.25 |
| 2020 | -0.69 | 2.20 | 2.05 | 2.54 | 2.27 | 2.20 | 2.05 |
| 2021 | 0.84 | -1.04 | -1.21 | -1.02 | -1.34 | -1.04 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 153% of the gross P&L (23% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.62% against 1.67%).
- Against the market: long side 2.19% a year (Sharpe 0.55), short side -0.48% (Sharpe -0.27; positive = its names lagged the market); long share 128%. Raw: long 10.01%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.56% | 0.55 | 0.25 |
| mid | -2% | -0.03% | -0.02 | 0.32 |
| high | 68% | 1.13% | 0.58 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.286% | 17.2% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.219% | 13.2% | 2517 |
| FB@2012-05-18 | FB | 0.139% | 8.4% | 2162 |
| VRTX@2004-01-02 | VRTX | 0.136% | 8.2% | 2517 |
| TTD@2016-09-21 | TTD | 0.131% | 7.9% | 1070 |
| AMD@2004-01-02 | AMD | 0.121% | 7.2% | 1532 |
| TWST@2018-10-31 | TWST | 0.117% | 7.0% | 464 |
| CRM@2004-06-23 | CRM | 0.111% | 6.6% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.107% | 6.4% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.101% | 6.1% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00925 | 281.1% | 2.6010% | 15.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00928 | 61.6% | 0.5718% | 3.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00470 | 92.8% | 0.4361% | 2.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00699 | 52.6% | 0.3678% | 2.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00659 | 55.4% | 0.3650% | 2.2% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.01073 | -27.8% | -0.2978% | -1.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00344 | -85.4% | -0.2938% | -1.8% | yes |
| 2016-07-19 | SCLN@2004-01-02 | SCLN | 0.01367 | -20.8% | -0.2844% | -1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00296 | 92.4% | 0.2736% | 1.6% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.00897 | -30.0% | -0.2690% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 294% of the gross P&L (35% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.48% against 1.71%).
- Against the market: long side 2.00% a year (Sharpe 0.43), short side -0.23% (Sharpe -0.11; positive = its names lagged the market); long share 113%. Raw: long 9.63%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.53% | 0.36 | 0.25 |
| mid | -0% | -0.00% | -0.00 | 0.31 |
| high | 69% | 1.18% | 0.53 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.278% | 16.3% | 2005 |
| TSLA@2010-06-29 | TSLA | 0.182% | 10.6% | 2508 |
| ARIA@2004-01-02 |  | 0.152% | 8.9% | 1248 |
| AMD@2004-01-02 | AMD | 0.145% | 8.5% | 1532 |
| TTD@2016-09-21 | TTD | 0.137% | 8.0% | 1070 |
| HDP@2014-12-12 |  | 0.128% | 7.5% | 788 |
| HTWR@2009-02-25 |  | 0.127% | 7.4% | 1166 |
| TLRY@2018-07-19 | TLRY | 0.125% | 7.3% | 588 |
| ANET@2014-06-06 | ANET | 0.123% | 7.2% | 1651 |
| P@2011-06-15 |  | 0.120% | 7.0% | 1626 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00874 | 281.1% | 2.4564% | 14.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01358 | 92.8% | 1.2593% | 7.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01475 | 72.9% | 1.0749% | 6.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00892 | -92.8% | -0.8274% | -4.8% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01416 | 52.6% | 0.7450% | 4.4% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.01387 | -53.5% | -0.7423% | -4.3% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01938 | -34.3% | -0.6645% | -3.9% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00948 | 57.8% | 0.5485% | 3.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00633 | -85.4% | -0.5403% | -3.2% | yes |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00877 | 61.6% | 0.5401% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.28 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **70,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
