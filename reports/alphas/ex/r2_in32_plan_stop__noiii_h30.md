# r2_in32_plan_stop__noiii_h30

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 30); 4 of 5 months; without condition (iii).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.71 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 257% / 29% / 71% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0057 / -1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.56 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.56 |
| residual Sharpe after momentum and reversal | 0.58 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.55 |
| rank IC x 100 | -0.13 | -0.21 |
| IC t-stat | -0.71 | -1.37 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.73 |
| Sharpe, gross, best-net half-life | 0.67 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.28 |
| best-net half-life | 5 | 5 |
| style R² | 0.33 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.67 | **0.58** | 0.25 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.67 | 0.58 | 0.25 | -0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.24 | 0.01 | -0.01 | 0.09 | 0.36 | 0.01 | 0.37 | -0.04 | -0.32 | -0.33 | -0.30 | -0.32 | 0.31 | 0.33 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.67 | 0.84% | 0.90% | 7.1% |
| 2 | 0.32 | 0.66 | 0.93% | 0.75% | 5.9% |
| 5 | 0.36 | 0.67 | 1.03% | 0.62% | 5.0% |
| 10 | 0.34 | 0.62 | 0.94% | 0.52% | 4.1% |
| 20 | 0.29 | 0.54 | 0.78% | 0.43% | 3.4% |
| 40 | 0.30 | 0.53 | 0.79% | 0.36% | 2.9% |
| 60 | 0.33 | 0.55 | 0.86% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.13 | -0.16 | -0.16 | -0.18 | -0.19 | -0.19 | -0.19 | -0.16 | -0.14 | -0.11 | -0.09 | -0.08 | -0.12 | -0.11 | -0.08 | -0.08 | -0.07 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.53 | 0.15 | 0.09 | -0.37 | 0.53 | 0.15 |
| 2013 | -0.16 | 1.24 | 0.80 | 1.21 | 0.69 | 1.24 | 0.80 |
| 2014 | 0.38 | 1.68 | 1.39 | 1.50 | 1.14 | 1.68 | 1.39 |
| 2015 | -0.38 | 1.20 | 0.82 | 1.04 | 0.58 | 1.20 | 0.82 |
| 2016 | -0.05 | -0.91 | -1.20 | -0.74 | -1.09 | -0.91 | -1.20 |
| 2017 | -0.26 | 0.50 | 0.15 | 0.40 | -0.03 | 0.50 | 0.15 |
| 2018 | -0.92 | 1.00 | 0.68 | 0.77 | 0.35 | 1.00 | 0.68 |
| 2019 | -0.72 | 0.67 | 0.38 | 0.84 | 0.49 | 0.67 | 0.38 |
| 2020 | -0.57 | 2.46 | 2.20 | 2.68 | 2.36 | 2.46 | 2.20 |
| 2021 | 1.08 | -1.33 | -1.59 | -1.14 | -1.49 | -1.33 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.67

- Top 1% of name-days: 257% of the gross P&L (29% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.91% against 1.91%).
- Against the market: long side 2.29% a year (Sharpe 0.57), short side -0.34% (Sharpe -0.18; positive = its names lagged the market); long share 117%. Raw: long 10.11%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.43% | 0.31 | 0.27 |
| mid | -0% | -0.00% | -0.00 | 0.32 |
| high | 78% | 1.49% | 0.80 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.232% | 12.2% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.171% | 9.0% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.166% | 8.7% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.151% | 7.9% | 2517 |
| AMD@2004-01-02 | AMD | 0.120% | 6.3% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.108% | 5.6% | 2517 |
| TTD@2016-09-21 | TTD | 0.103% | 5.4% | 1070 |
| BLUE@2013-06-19 | BLUE | 0.100% | 5.3% | 1868 |
| HDP@2014-12-12 |  | 0.100% | 5.2% | 797 |
| PANW@2012-07-20 | PANW | 0.099% | 5.2% | 2120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00666 | 281.1% | 1.8719% | 9.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00915 | 72.9% | 0.6666% | 3.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00651 | 92.8% | 0.6040% | 3.2% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00952 | -55.8% | -0.5310% | -2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00540 | 92.4% | 0.4992% | 2.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00945 | 52.6% | 0.4972% | 2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00530 | -92.8% | -0.4915% | -2.6% | yes |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00920 | -50.9% | -0.4683% | -2.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00739 | 61.9% | 0.4572% | 2.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00677 | 61.6% | 0.4169% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 254% of the gross P&L (31% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.95% against 1.98%).
- Against the market: long side 2.42% a year (Sharpe 0.58), short side -0.39% (Sharpe -0.20; positive = its names lagged the market); long share 119%. Raw: long 10.25%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.34% | 0.22 | 0.27 |
| mid | 4% | 0.08% | 0.05 | 0.32 |
| high | 79% | 1.57% | 0.81 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.237% | 12.0% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.171% | 8.6% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.156% | 7.9% | 2517 |
| HDP@2014-12-12 |  | 0.125% | 6.3% | 797 |
| CIEN@2004-01-02 | CIEN | 0.124% | 6.2% | 2517 |
| AMD@2004-01-02 | AMD | 0.122% | 6.2% | 1532 |
| TLRY@2018-07-19 | TLRY | 0.116% | 5.9% | 588 |
| BLUE@2013-06-19 | BLUE | 0.106% | 5.4% | 1868 |
| SWKS@2004-01-02 | SWKS | 0.105% | 5.3% | 2517 |
| HTWR@2009-02-25 |  | 0.102% | 5.2% | 1175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00708 | 281.1% | 1.9905% | 10.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01024 | 92.8% | 0.9502% | 4.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01126 | 72.9% | 0.8200% | 4.1% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.01120 | -55.8% | -0.6245% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00669 | -92.8% | -0.6206% | -3.1% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01113 | 52.6% | 0.5858% | 3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00575 | -85.4% | -0.4907% | -2.5% | yes |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00952 | -50.9% | -0.4848% | -2.4% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00830 | 57.8% | 0.4803% | 2.4% |  |
| 2012-11-02 | ACTV@2011-05-25 | ACTV | 0.01081 | -41.7% | -0.4504% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.17 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **70,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
