# r2_in32_plan_stop__vsrun

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; traded only in firms with a plan runner on the roster checked in the last 60 sessions (stops against runners who kept selling).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 566% / 18% / 642% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.39% / -2.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.01 |
| residual Sharpe after momentum and reversal | -0.01 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.00 |
| rank IC x 100 | -0.06 | -0.03 |
| IC t-stat | -1.15 | -0.62 |
| P&L t-stat, gross, unsmoothed | 0.05 | -0.04 |
| Sharpe, gross, best-net half-life | 0.09 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **-0.01** | 0.15 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.01 | -0.07 | 0.14 | 0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.03 | 0.03 | -0.02 | -0.02 | 0.20 | -0.02 | 0.12 | 0.04 | -0.07 | -0.11 | -0.09 | -0.08 | 0.07 | 0.05 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.01 | -1.00% | 0.79% | 6.3% |
| 2 | -0.33 | -0.03 | -1.01% | 0.68% | 5.4% |
| 5 | -0.29 | -0.01 | -0.88% | 0.60% | 4.8% |
| 10 | -0.26 | 0.01 | -0.77% | 0.54% | 4.3% |
| 20 | -0.23 | 0.02 | -0.67% | 0.48% | 3.8% |
| 40 | -0.16 | 0.07 | -0.47% | 0.43% | 3.4% |
| 60 | -0.13 | 0.09 | -0.39% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.08 | -0.08 | -0.07 | -0.06 | -0.06 | -0.05 | -0.03 | 0.00 | -0.01 | -0.00 | -0.01 | -0.01 | 0.00 | 0.00 | -0.00 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 2.17 | 1.93 | -0.34 | -0.71 | 2.17 | 1.93 |
| 2013 | -0.06 | -0.54 | -0.81 | 0.13 | -0.22 | -0.54 | -0.81 |
| 2014 | -0.06 | 1.07 | 0.94 | 1.09 | 0.83 | 1.07 | 0.94 |
| 2015 | -0.21 | -1.18 | -1.45 | -1.12 | -1.52 | -1.18 | -1.45 |
| 2016 | 0.19 | -0.50 | -0.72 | 0.69 | 0.36 | -0.50 | -0.72 |
| 2017 | 0.14 | 0.69 | 0.44 | 0.62 | 0.24 | 0.69 | 0.44 |
| 2018 | -0.21 | -1.22 | -1.48 | -1.06 | -1.45 | -1.22 | -1.48 |
| 2019 | -0.08 | 0.22 | -0.03 | 0.29 | -0.05 | 0.22 | -0.03 |
| 2020 | -0.25 | 0.85 | 0.63 | 0.25 | -0.04 | 0.85 | 0.63 |
| 2021 | 0.04 | -1.57 | -1.79 | -1.08 | -1.40 | -1.57 | -1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 566% of the gross P&L (18% of the absolute contributions); top 10 names: 642%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.09% against 0.26%).
- Against the market: long side 2.39% a year (Sharpe 0.47), short side -2.09% (Sharpe -0.47; positive = its names lagged the market); long share 802%. Raw: long 10.21%, short -9.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.04% | -0.03 | 0.23 |
| mid | 27% | 0.07% | 0.03 | 0.33 |
| high | 89% | 0.23% | 0.14 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.466% | 182.7% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.230% | 90.0% | 2517 |
| AMD@2004-01-02 | AMD | 0.188% | 73.7% | 1317 |
| TWST@2018-10-31 | TWST | 0.167% | 65.3% | 464 |
| N@2007-12-20 |  | 0.158% | 62.1% | 1238 |
| FLT@2010-12-15 | FLT | 0.146% | 57.4% | 2476 |
| TTD@2016-09-21 | TTD | 0.144% | 56.5% | 1070 |
| TWLO@2016-06-23 | TWLO | -0.143% | -55.9% | 1126 |
| KITE@2014-06-20 |  | 0.141% | 55.2% | 540 |
| FB@2012-05-18 | FB | 0.140% | 54.7% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01444 | 281.1% | 4.0589% | 159.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01431 | 61.6% | 0.8814% | 34.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00643 | 110.5% | -0.7101% | -27.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00883 | 74.3% | -0.6559% | -25.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.01254 | -48.6% | 0.6090% | 23.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00633 | 92.8% | 0.5870% | 23.0% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01058 | 52.6% | 0.5568% | 21.8% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00985 | 52.1% | 0.5131% | 20.1% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00849 | 55.4% | 0.4702% | 18.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00550 | -85.4% | -0.4693% | -18.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 2071% of the gross P&L (11% of the absolute contributions); top 10 names: 3062%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.21% against 0.05%).
- Against the market: long side 1.96% a year (Sharpe 0.36), short side -1.86% (Sharpe -0.40; positive = its names lagged the market); long share 2001%. Raw: long 9.78%, short -9.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | 0.07% | 0.04 | 0.22 |
| mid | -1338% | -0.62% | -0.29 | 0.33 |
| high | 1289% | 0.60% | 0.30 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.273% | 590.8% | 1104 |
| VRTX@2004-01-02 | VRTX | 0.202% | 436.0% | 2160 |
| Z@2011-07-20 | Z | 0.175% | 377.7% | 1921 |
| TSLA@2010-06-29 | TSLA | 0.172% | 370.9% | 1498 |
| CIEN@2004-01-02 | CIEN | 0.159% | 342.9% | 2517 |
| N@2007-12-20 |  | 0.158% | 340.8% | 1238 |
| MNTA@2004-06-22 |  | -0.155% | -335.9% | 1056 |
| TTD@2016-09-21 | TTD | 0.155% | 335.2% | 1070 |
| ANET@2014-06-06 | ANET | 0.143% | 308.4% | 1570 |
| HDP@2014-12-12 |  | 0.136% | 295.2% | 727 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00906 | 281.1% | 2.5469% | 551.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01206 | -85.4% | -1.0296% | -223.0% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00983 | 92.4% | 0.9081% | 196.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01057 | 72.9% | 0.7704% | 166.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00828 | -92.8% | -0.7678% | -166.3% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00816 | 92.8% | 0.7570% | 163.9% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01805 | -34.3% | -0.6187% | -134.0% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | 0.00989 | 57.8% | 0.5721% | 123.9% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00903 | 61.6% | 0.5566% | 120.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00863 | 61.9% | 0.5344% | 115.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.18 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **70,226**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
