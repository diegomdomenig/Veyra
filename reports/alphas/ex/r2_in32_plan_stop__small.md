# r2_in32_plan_stop__small

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 279% / 28% / 113% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0076 / -1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.21 |
| residual Sharpe after momentum and reversal | 0.35 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.31 |
| rank IC x 100 | 0.15 | 0.26 |
| IC t-stat | 1.25 | 1.89 |
| P&L t-stat, gross, unsmoothed | 1.13 | 0.68 |
| Sharpe, gross, best-net half-life | 0.48 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.35** | 0.30 | -0.00 | 0.17 |
| unsmoothed (h0) | 0.36 | 0.28 | 0.29 | -0.04 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.15 | 0.02 | 0.00 | 0.07 | 0.37 | -0.00 | 0.32 | 0.02 | -0.26 | -0.28 | -0.26 | -0.24 | 0.26 | 0.24 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.36 | 0.20% | 0.96% | 7.6% |
| 2 | 0.12 | 0.36 | 0.48% | 0.66% | 5.3% |
| 5 | 0.18 | 0.40 | 0.70% | 0.55% | 4.4% |
| 10 | 0.20 | 0.40 | 0.73% | 0.48% | 3.8% |
| 20 | 0.22 | 0.41 | 0.80% | 0.42% | 3.4% |
| 40 | 0.27 | 0.46 | 0.92% | 0.37% | 3.0% |
| 60 | 0.29 | 0.48 | 0.97% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.16 | 0.16 | 0.20 | 0.20 | 0.22 | 0.22 | 0.20 | 0.20 | 0.18 | 0.19 | 0.18 | 0.16 | 0.18 | 0.19 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.27 | 1.04 | 0.51 | 0.16 | 1.27 | 1.04 |
| 2013 | -0.09 | 1.09 | 0.83 | 0.23 | -0.18 | 1.09 | 0.83 |
| 2014 | 0.60 | 1.02 | 0.88 | 1.09 | 0.84 | 1.02 | 0.88 |
| 2015 | -0.31 | -0.63 | -0.83 | -0.57 | -0.90 | -0.63 | -0.83 |
| 2016 | -0.15 | -1.10 | -1.31 | -0.39 | -0.69 | -1.10 | -1.31 |
| 2017 | 0.32 | 1.15 | 0.94 | 0.85 | 0.53 | 1.15 | 0.94 |
| 2018 | -0.19 | 1.00 | 0.82 | 0.24 | -0.08 | 1.00 | 0.82 |
| 2019 | -0.04 | -0.54 | -0.73 | -0.60 | -0.92 | -0.54 | -0.73 |
| 2020 | 0.10 | 1.75 | 1.60 | 1.86 | 1.61 | 1.75 | 1.60 |
| 2021 | 0.60 | -0.56 | -0.73 | -0.23 | -0.55 | -0.56 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 279% of the gross P&L (28% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.41% against 1.57%).
- Against the market: long side 2.03% a year (Sharpe 0.50), short side -0.44% (Sharpe -0.22; positive = its names lagged the market); long share 128%. Raw: long 9.88%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.10% | 0.49 | 0.59 |
| mid | 34% | 0.53% | 0.23 | 0.39 |
| high | -4% | -0.06% | -0.26 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.364% | 23.1% | 2013 |
| TWST@2018-10-31 | TWST | 0.262% | 16.6% | 463 |
| FIVN@2014-04-04 | FIVN | 0.160% | 10.2% | 1299 |
| ENSG@2007-11-09 | ENSG | 0.156% | 9.9% | 2517 |
| VCYT@2013-10-30 | VCYT | 0.151% | 9.6% | 694 |
| GSHD@2018-04-27 | GSHD | 0.143% | 9.1% | 609 |
| TRUP@2014-07-18 | TRUP | 0.140% | 8.9% | 945 |
| MLNX@2007-02-08 |  | 0.138% | 8.8% | 2096 |
| MDSO@2009-06-25 |  | 0.135% | 8.6% | 1972 |
| COI@2004-01-02 | CCOI | 0.134% | 8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01100 | 281.1% | 3.0917% | 19.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00941 | 92.8% | 0.8732% | 5.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.01398 | 52.1% | 0.7286% | 4.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01147 | 61.6% | 0.7067% | 4.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00671 | -89.9% | -0.6031% | -3.8% | yes |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.01310 | -46.0% | -0.6029% | -3.8% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01133 | 52.6% | 0.5960% | 3.8% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00875 | 65.0% | 0.5686% | 3.6% |  |
| 2018-11-12 | APTI@2016-09-23 | APTI | 0.01096 | 51.5% | 0.5644% | 3.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00586 | 92.4% | 0.5419% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 350% of the gross P&L (33% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.12% against 1.42%).
- Against the market: long side 1.20% a year (Sharpe 0.26), short side 0.21% (Sharpe 0.09; positive = its names lagged the market); long share 85%. Raw: long 9.08%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 1.49% | 0.50 | 0.61 |
| mid | -5% | -0.07% | -0.02 | 0.39 |
| high | -0% | -0.00% | -0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.423% | 29.9% | 297 |
| VCYT@2013-10-30 | VCYT | 0.341% | 24.1% | 621 |
| CYTK@2004-04-29 | CYTK | 0.241% | 17.1% | 1089 |
| HDP@2014-12-12 |  | 0.203% | 14.4% | 760 |
| NMBL@2013-12-13 | NMBL | -0.187% | -13.2% | 581 |
| ELF@2016-09-22 | ELF | 0.171% | 12.1% | 1069 |
| TWST@2018-10-31 | TWST | 0.165% | 11.7% | 143 |
| APLS@2017-11-09 | APLS | 0.164% | 11.6% | 465 |
| HTWR@2009-02-25 | HTWR | 0.160% | 11.3% | 992 |
| AFFY@2006-12-15 | AFFY | -0.160% | -11.3% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01198 | 281.1% | 3.3670% | 23.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01578 | 92.8% | 1.4636% | 10.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01471 | -85.4% | -1.2552% | -8.9% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.02095 | 52.6% | 1.1024% | 7.8% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.02949 | -34.3% | -1.0109% | -7.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01004 | 92.4% | 0.9281% | 6.6% |  |
| 2020-05-11 | CYTK@2004-04-29 | CYTK | 0.02698 | 33.2% | 0.8966% | 6.3% |  |
| 2017-08-08 | FGEN@2014-11-14 | FGEN | 0.01700 | 48.2% | 0.8195% | 5.8% |  |
| 2019-11-07 | COLL@2015-05-07 | COLL | 0.02560 | 31.4% | 0.8036% | 5.7% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | 0.01808 | 42.9% | 0.7753% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.13 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **70,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
