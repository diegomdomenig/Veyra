# r2_in32_plan_stop__d3

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 3rd session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; check date D = the 3rd session (earlier, more late filings missed).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 22% / 85% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0086 / -2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / -0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.16 |
| residual Sharpe after momentum and reversal | 0.36 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.38 |
| rank IC x 100 | -0.19 | -0.22 |
| IC t-stat | -1.15 | -1.49 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.52 |
| Sharpe, gross, best-net half-life | 0.53 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.36** | 0.34 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.33 | 0.13 | 0.36 | 0.01 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.22 | 0.05 | -0.02 | 0.06 | 0.51 | -0.04 | 0.49 | 0.00 | -0.41 | -0.39 | -0.37 | -0.37 | 0.37 | 0.52 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.33 | 0.02% | 0.69% | 5.5% |
| 2 | 0.09 | 0.36 | 0.27% | 0.52% | 4.1% |
| 5 | 0.14 | 0.39 | 0.41% | 0.44% | 3.5% |
| 10 | 0.17 | 0.40 | 0.47% | 0.40% | 3.1% |
| 20 | 0.21 | 0.43 | 0.57% | 0.36% | 2.8% |
| 40 | 0.28 | 0.49 | 0.78% | 0.33% | 2.6% |
| 60 | 0.33 | 0.53 | 0.89% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.22 | -0.19 | -0.20 | -0.22 | -0.22 | -0.25 | -0.26 | -0.27 | -0.27 | -0.28 | -0.26 | -0.26 | -0.27 | -0.27 | -0.25 | -0.26 | -0.25 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.88 | 0.60 | 0.44 | 0.00 | 0.88 | 0.60 |
| 2013 | -0.12 | 0.84 | 0.51 | 1.14 | 0.61 | 0.84 | 0.51 |
| 2014 | -0.09 | 1.61 | 1.39 | 1.03 | 0.67 | 1.61 | 1.39 |
| 2015 | -0.62 | 0.27 | 0.02 | 0.21 | -0.15 | 0.27 | 0.02 |
| 2016 | 0.55 | -1.85 | -2.06 | -1.35 | -1.66 | -1.85 | -2.06 |
| 2017 | -0.34 | 1.14 | 0.89 | 0.77 | 0.40 | 1.14 | 0.89 |
| 2018 | -0.79 | 1.75 | 1.55 | 1.32 | 0.97 | 1.75 | 1.55 |
| 2019 | -0.93 | -0.50 | -0.70 | -0.89 | -1.20 | -0.50 | -0.70 |
| 2020 | -0.61 | 2.27 | 2.12 | 1.92 | 1.67 | 2.27 | 2.12 |
| 2021 | 0.81 | -1.03 | -1.20 | -0.87 | -1.13 | -1.03 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: 139% of the gross P&L (22% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.55% against 1.45%).
- Against the market: long side 2.03% a year (Sharpe 0.54), short side -0.53% (Sharpe -0.31; positive = its names lagged the market); long share 136%. Raw: long 9.85%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.50% | 0.52 | 0.25 |
| mid | -7% | -0.10% | -0.08 | 0.32 |
| high | 72% | 1.05% | 0.55 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.214% | 14.8% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.161% | 11.1% | 2014 |
| AMD@2004-01-02 | AMD | 0.138% | 9.5% | 1532 |
| FB@2012-05-18 | FB | 0.117% | 8.0% | 2162 |
| TTD@2016-09-21 | TTD | 0.115% | 7.9% | 1070 |
| VRTX@2004-01-02 | VRTX | 0.106% | 7.3% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.101% | 7.0% | 1300 |
| CRM@2004-06-23 | CRM | 0.096% | 6.6% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.094% | 6.5% | 2517 |
| CIEN@2004-01-02 | CIEN | 0.093% | 6.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00558 | 281.1% | 1.5694% | 10.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00383 | 92.8% | 0.3551% | 2.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00558 | 61.6% | 0.3441% | 2.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00647 | 52.6% | 0.3403% | 2.3% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00647 | 52.1% | 0.3374% | 2.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00549 | 55.4% | 0.3039% | 2.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00306 | -85.4% | -0.2614% | -1.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2435% | -1.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00246 | 92.4% | 0.2278% | 1.6% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00506 | -44.2% | -0.2239% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 281% of the gross P&L (28% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.07% against 0.96%).
- Against the market: long side 1.39% a year (Sharpe 0.33), short side -0.36% (Sharpe -0.18; positive = its names lagged the market); long share 135%. Raw: long 9.19%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.17% | 0.15 | 0.25 |
| mid | -17% | -0.16% | -0.12 | 0.32 |
| high | 99% | 0.95% | 0.48 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.190% | 19.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.177% | 18.3% | 1532 |
| VRTX@2004-01-02 | VRTX | 0.157% | 16.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.119% | 12.3% | 2014 |
| TTD@2016-09-21 | TTD | 0.117% | 12.2% | 1070 |
| CRM@2004-06-23 | CRM | 0.109% | 11.3% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.107% | 11.1% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.099% | 10.3% | 1300 |
| BLUE@2013-06-19 | BLUE | 0.099% | 10.2% | 1868 |
| VEEV@2013-10-16 | VEEV | 0.098% | 10.2% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00437 | 281.1% | 1.2286% | 12.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00648 | 92.8% | 0.6008% | 6.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00664 | 72.9% | 0.4838% | 5.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00534 | -85.4% | -0.4560% | -4.7% | yes |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00877 | -50.9% | -0.4464% | -4.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00831 | 52.6% | 0.4371% | 4.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00684 | -60.0% | -0.4102% | -4.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00439 | 92.4% | 0.4054% | 4.2% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00726 | -53.5% | -0.3886% | -4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00389 | -92.8% | -0.3609% | -3.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.11 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **70,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
