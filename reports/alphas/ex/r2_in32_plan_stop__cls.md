# r2_in32_plan_stop__cls

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; the stake also counts convertible class shares reported as derivatives (IN27's __cls).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 21% / 83% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0052 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.21 |
| residual Sharpe after momentum and reversal | 0.39 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.39 |
| rank IC x 100 | -0.19 | -0.20 |
| IC t-stat | -1.10 | -1.44 |
| P&L t-stat, gross, unsmoothed | 1.25 | 0.69 |
| Sharpe, gross, best-net half-life | 0.55 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.39** | 0.35 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.40 | 0.23 | 0.35 | 0.00 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | 0.22 | 0.06 | -0.03 | 0.06 | 0.51 | -0.03 | 0.49 | 0.00 | -0.41 | -0.39 | -0.38 | -0.37 | 0.38 | 0.52 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.40 | 0.22% | 0.69% | 5.4% |
| 2 | 0.13 | 0.40 | 0.36% | 0.52% | 4.1% |
| 5 | 0.16 | 0.41 | 0.46% | 0.44% | 3.5% |
| 10 | 0.18 | 0.41 | 0.50% | 0.40% | 3.1% |
| 20 | 0.22 | 0.44 | 0.61% | 0.36% | 2.9% |
| 40 | 0.30 | 0.51 | 0.84% | 0.33% | 2.6% |
| 60 | 0.35 | 0.55 | 0.95% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.21 | -0.21 | -0.22 | -0.24 | -0.24 | -0.25 | -0.24 | -0.24 | -0.24 | -0.24 | -0.23 | -0.24 | -0.24 | -0.25 | -0.25 | -0.25 | -0.24 | -0.24 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.80 | 0.52 | -0.05 | -0.48 | 0.80 | 0.52 |
| 2013 | -0.18 | 0.78 | 0.45 | 1.15 | 0.65 | 0.78 | 0.45 |
| 2014 | 0.03 | 1.30 | 1.08 | 1.42 | 1.07 | 1.30 | 1.08 |
| 2015 | -0.69 | 0.23 | -0.03 | 0.08 | -0.31 | 0.23 | -0.03 |
| 2016 | 0.58 | -1.87 | -2.09 | -1.04 | -1.39 | -1.87 | -2.09 |
| 2017 | -0.34 | 1.19 | 0.94 | 0.92 | 0.56 | 1.19 | 0.94 |
| 2018 | -0.59 | 1.80 | 1.60 | 1.02 | 0.68 | 1.80 | 1.60 |
| 2019 | -0.94 | -0.09 | -0.29 | -0.46 | -0.77 | -0.09 | -0.29 |
| 2020 | -0.55 | 2.24 | 2.08 | 2.05 | 1.81 | 2.24 | 2.08 |
| 2021 | 0.69 | -0.99 | -1.16 | -1.08 | -1.34 | -0.99 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 150% of the gross P&L (21% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.58% against 1.51%).
- Against the market: long side 2.10% a year (Sharpe 0.56), short side -0.55% (Sharpe -0.32; positive = its names lagged the market); long share 136%. Raw: long 9.93%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.51% | 0.54 | 0.26 |
| mid | -3% | -0.05% | -0.04 | 0.31 |
| high | 70% | 1.06% | 0.55 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.214% | 14.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.164% | 10.8% | 2014 |
| TTD@2016-09-21 | TTD | 0.139% | 9.2% | 1070 |
| VEEV@2013-10-16 | VEEV | 0.115% | 7.6% | 1826 |
| AMD@2004-01-02 | AMD | 0.112% | 7.4% | 1532 |
| FB@2012-05-18 | FB | 0.112% | 7.4% | 2162 |
| CRM@2004-06-23 | CRM | 0.100% | 6.6% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.099% | 6.5% | 2517 |
| FIVN@2014-04-04 | FIVN | 0.099% | 6.5% | 1300 |
| CIEN@2004-01-02 | CIEN | 0.096% | 6.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00578 | 281.1% | 1.6235% | 10.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00389 | 92.8% | 0.3611% | 2.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00579 | 61.6% | 0.3566% | 2.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00648 | 52.6% | 0.3407% | 2.3% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00629 | 52.1% | 0.3277% | 2.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00520 | 55.4% | 0.2878% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00085 | 295.4% | -0.2518% | -1.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00285 | -85.4% | -0.2430% | -1.6% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00120 | 199.7% | -0.2394% | -1.6% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.00506 | -46.0% | -0.2327% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 246% of the gross P&L (27% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.14% against 1.15%).
- Against the market: long side 1.50% a year (Sharpe 0.36), short side -0.30% (Sharpe -0.15; positive = its names lagged the market); long share 125%. Raw: long 9.32%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.52% | 0.46 | 0.25 |
| mid | -43% | -0.49% | -0.35 | 0.31 |
| high | 98% | 1.13% | 0.56 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.199% | 17.3% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.158% | 13.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.147% | 12.7% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.118% | 10.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.116% | 10.0% | 2014 |
| VEEV@2013-10-16 | VEEV | 0.114% | 9.9% | 1826 |
| TTD@2016-09-21 | TTD | 0.111% | 9.6% | 1070 |
| Z@2011-07-20 | Z | 0.109% | 9.4% | 2391 |
| CRM@2004-06-23 | CRM | 0.107% | 9.3% | 2517 |
| ANET@2014-06-06 | ANET | 0.107% | 9.3% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00543 | 281.1% | 1.5266% | 13.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00688 | 92.8% | 0.6383% | 5.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00648 | 72.9% | 0.4719% | 4.1% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.01307 | -34.3% | -0.4482% | -3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00513 | -85.4% | -0.4381% | -3.8% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00436 | 92.4% | 0.4033% | 3.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00384 | -92.8% | -0.3559% | -3.1% | yes |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00648 | 52.6% | 0.3411% | 3.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00545 | 61.6% | 0.3360% | 2.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00540 | 61.9% | 0.3341% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.14 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **70,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
