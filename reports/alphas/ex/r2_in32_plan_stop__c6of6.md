# r2_in32_plan_stop__c6of6

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 6 of 6 months (variant a).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 316% / 28% / 124% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0025 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / -0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.12 |
| residual Sharpe after momentum and reversal | 0.28 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.34 |
| rank IC x 100 | -0.23 | -0.26 |
| IC t-stat | -1.11 | -1.53 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.37 |
| Sharpe, gross, best-net half-life | 0.43 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.28** | 0.30 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.30 | 0.16 | 0.35 | -0.03 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.22 | 0.04 | -0.04 | 0.08 | 0.43 | -0.02 | 0.43 | -0.01 | -0.37 | -0.34 | -0.36 | -0.34 | 0.35 | 0.42 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.30 | -0.13% | 0.87% | 6.9% |
| 2 | 0.03 | 0.28 | 0.09% | 0.60% | 4.8% |
| 5 | 0.10 | 0.34 | 0.33% | 0.51% | 4.1% |
| 10 | 0.16 | 0.38 | 0.51% | 0.46% | 3.7% |
| 20 | 0.18 | 0.39 | 0.54% | 0.41% | 3.2% |
| 40 | 0.22 | 0.43 | 0.62% | 0.35% | 2.8% |
| 60 | 0.22 | 0.43 | 0.62% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.21 | -0.17 | -0.14 | -0.16 | -0.25 | -0.26 | -0.22 | -0.25 | -0.22 | -0.23 | -0.23 | -0.27 | -0.26 | -0.26 | -0.24 | -0.25 | -0.25 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.84 | 0.60 | -0.37 | -0.86 | 0.84 | 0.60 |
| 2013 | 0.10 | 0.27 | 0.00 | 0.74 | 0.34 | 0.27 | 0.00 |
| 2014 | -0.35 | 0.27 | 0.02 | -0.07 | -0.43 | 0.27 | 0.02 |
| 2015 | -0.67 | -0.39 | -0.63 | 0.09 | -0.28 | -0.39 | -0.63 |
| 2016 | 0.16 | -1.99 | -2.20 | -1.21 | -1.58 | -1.99 | -2.20 |
| 2017 | -0.36 | 1.61 | 1.33 | 1.06 | 0.69 | 1.61 | 1.33 |
| 2018 | -0.79 | 1.92 | 1.71 | 1.29 | 0.96 | 1.92 | 1.71 |
| 2019 | -0.89 | 0.33 | 0.13 | 0.36 | 0.03 | 0.33 | 0.13 |
| 2020 | -0.90 | 1.80 | 1.65 | 1.15 | 0.90 | 1.80 | 1.65 |
| 2021 | 1.09 | -0.63 | -0.81 | -0.32 | -0.58 | -0.63 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 316% of the gross P&L (28% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.46% against 1.20%).
- Against the market: long side 1.91% a year (Sharpe 0.47), short side -0.66% (Sharpe -0.34; positive = its names lagged the market); long share 153%. Raw: long 9.73%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.20% | 0.17 | 0.25 |
| mid | -19% | -0.23% | -0.17 | 0.31 |
| high | 102% | 1.23% | 0.59 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | 0.238% | 19.8% | 1070 |
| FB@2012-05-18 | FB | 0.225% | 18.7% | 2162 |
| CRM@2004-06-23 | CRM | 0.160% | 13.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.155% | 12.9% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.152% | 12.7% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.119% | 9.9% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.113% | 9.5% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.113% | 9.4% | 2412 |
| FIVN@2014-04-04 | FIVN | 0.108% | 9.0% | 1300 |
| RNG@2013-09-27 | RNG | 0.106% | 8.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00966 | 55.4% | 0.5345% | 4.5% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.01065 | -48.1% | -0.5124% | -4.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00462 | 92.4% | 0.4271% | 3.6% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00912 | -43.6% | -0.3980% | -3.3% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00605 | -61.9% | -0.3748% | -3.1% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.01346 | -27.8% | -0.3738% | -3.1% |  |
| 2019-10-10 | FSCT@2017-10-27 | FSCT | 0.00995 | -37.3% | -0.3713% | -3.1% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01204 | 29.6% | 0.3564% | 3.0% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | 0.00819 | 42.9% | 0.3512% | 2.9% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00602 | -58.1% | -0.3496% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 590% of the gross P&L (40% of the absolute contributions); top 10 names: 145%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.07% against 0.99%).
- Against the market: long side 1.53% a year (Sharpe 0.32), short side -0.49% (Sharpe -0.23; positive = its names lagged the market); long share 147%. Raw: long 8.89%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.33% | -0.22 | 0.24 |
| mid | 73% | 0.72% | 0.39 | 0.31 |
| high | 61% | 0.60% | 0.24 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | 0.256% | 26.0% | 1061 |
| FB@2012-05-18 | FB | 0.184% | 18.7% | 2143 |
| VRTX@2004-01-02 | VRTX | 0.176% | 17.9% | 2433 |
| CRM@2004-06-23 | CRM | 0.170% | 17.3% | 2433 |
| CYTK@2004-04-29 | CYTK | 0.163% | 16.6% | 1146 |
| GHDX@2005-09-29 |  | 0.158% | 16.0% | 1910 |
| ANET@2014-06-06 | ANET | 0.155% | 15.8% | 1645 |
| PANW@2012-07-20 | PANW | 0.153% | 15.6% | 2105 |
| RMD@2004-01-02 | RMD | 0.151% | 15.4% | 2433 |
| SOLR@2008-07-24 |  | -0.143% | -14.5% | 449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01219 | 72.9% | 0.8884% | 9.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00860 | -92.8% | -0.7981% | -8.1% | yes |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01236 | 61.9% | 0.7651% | 7.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00811 | 92.4% | 0.7496% | 7.6% |  |
| 2020-05-11 | CYTK@2004-04-29 | CYTK | 0.02247 | 33.2% | 0.7468% | 7.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01318 | 55.4% | 0.7298% | 7.4% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.01486 | -44.2% | -0.6573% | -6.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.01187 | 51.2% | 0.6083% | 6.2% |  |
| 2018-05-11 | TTD@2016-09-21 | TTD | 0.01368 | 43.4% | 0.5937% | 6.0% |  |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.01004 | 58.0% | 0.5827% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.11 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **69,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
