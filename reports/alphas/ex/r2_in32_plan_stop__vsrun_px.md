# r2_in32_plan_stop__vsrun_px

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; traded only in firms with a plan runner on the roster passing (ii) and (iii) checked in the last 60 sessions (stops against runners with the same screens who kept selling).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.03 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 592% / 11% / 695% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -1.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 52% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / -1.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.07 |
| residual Sharpe after momentum and reversal | 0.01 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | -0.03 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -1.61 | -1.43 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.23 |
| Sharpe, gross, best-net half-life | 0.04 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.17 |
| best-net half-life | 5 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.01** | 0.07 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.01 | 0.07 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.03 | 0.03 | -0.01 | 0.02 | 0.08 | -0.05 | 0.04 | 0.01 | -0.03 | -0.04 | -0.05 | -0.05 | 0.05 | 0.01 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.06 | -0.87% | 0.82% | 6.5% |
| 2 | -0.27 | 0.02 | -0.89% | 0.70% | 5.6% |
| 5 | -0.24 | 0.04 | -0.76% | 0.62% | 5.0% |
| 10 | -0.25 | 0.01 | -0.77% | 0.56% | 4.5% |
| 20 | -0.29 | -0.04 | -0.87% | 0.49% | 3.9% |
| 40 | -0.27 | -0.04 | -0.81% | 0.43% | 3.4% |
| 60 | -0.25 | -0.03 | -0.75% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.06 | -0.05 | -0.03 | -0.04 | -0.03 | -0.05 | -0.03 | -0.03 | -0.03 | -0.04 | -0.04 | -0.06 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.50 | -0.84 | -0.50 | -0.84 | -0.38 | -0.66 |
| 2013 | -0.11 | 0.24 | -0.10 | 0.24 | -0.10 | 0.33 | 0.04 |
| 2014 | -0.00 | 1.48 | 1.20 | 1.48 | 1.20 | 1.24 | 1.01 |
| 2015 | -0.30 | -1.38 | -1.75 | -1.38 | -1.75 | -1.24 | -1.56 |
| 2016 | 0.16 | 1.07 | 0.74 | 1.07 | 0.74 | 0.94 | 0.67 |
| 2017 | 0.03 | 0.42 | 0.05 | 0.42 | 0.05 | 0.49 | 0.19 |
| 2018 | -0.11 | -0.70 | -1.08 | -0.70 | -1.08 | -0.63 | -0.95 |
| 2019 | 0.07 | 0.86 | 0.54 | 0.86 | 0.54 | 0.84 | 0.56 |
| 2020 | -0.16 | -0.20 | -0.50 | -0.20 | -0.50 | -0.18 | -0.44 |
| 2021 | -0.08 | -1.16 | -1.48 | -1.16 | -1.48 | -1.51 | -1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 592% of the gross P&L (11% of the absolute contributions); top 10 names: 695%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against 0.20%).
- Against the market: long side 1.94% a year (Sharpe 0.34), short side -1.68% (Sharpe -0.32; positive = its names lagged the market); long share 743%. Raw: long 9.76%, short -9.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 143% | 0.29% | 0.16 | 0.21 |
| mid | -424% | -0.87% | -0.38 | 0.33 |
| high | 380% | 0.78% | 0.38 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.306% | 149.8% | 763 |
| VRTX@2004-01-02 | VRTX | 0.209% | 102.1% | 2065 |
| N@2007-12-20 |  | 0.161% | 78.6% | 1124 |
| HDP@2014-12-12 | HDP | 0.156% | 76.3% | 640 |
| TTD@2016-09-21 | TTD | 0.153% | 74.8% | 1067 |
| AMD@2004-01-02 | AMD | 0.151% | 73.7% | 1138 |
| Z@2011-07-20 | Z | 0.148% | 72.2% | 1545 |
| CIEN@2004-01-02 | CIEN | 0.147% | 71.7% | 2488 |
| DXCM@2005-04-14 | DXCM | -0.146% | -71.3% | 2357 |
| ANET@2014-06-06 | ANET | 0.138% | 67.4% | 1534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00838 | 281.1% | 2.3551% | 115.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01285 | -85.4% | -1.0965% | -53.7% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01083 | 92.4% | 1.0009% | 49.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00983 | -92.8% | -0.9117% | -44.7% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00730 | 110.5% | -0.8070% | -39.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01093 | 72.9% | 0.7963% | 39.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00738 | 92.8% | 0.6848% | 33.5% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01955 | -34.3% | -0.6701% | -32.8% |  |
| 2020-05-11 | CYTK@2004-04-29 | CYTK | 0.01897 | 33.2% | 0.6305% | 30.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.01174 | 51.2% | 0.6015% | 29.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.19 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **70,373**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
