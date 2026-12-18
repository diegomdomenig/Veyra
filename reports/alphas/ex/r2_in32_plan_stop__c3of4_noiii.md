# r2_in32_plan_stop__c3of4_noiii

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 3 of 4 months; without condition (iii).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 20% / 64% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0060 / -2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.38 |
| residual Sharpe after momentum and reversal | 0.48 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.38 |
| rank IC x 100 | -0.03 | -0.14 |
| IC t-stat | -0.21 | -1.24 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.20 |
| Sharpe, gross, best-net half-life | 0.55 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.48** | 0.26 | -0.00 | 0.25 |
| unsmoothed (h0) | 0.60 | 0.48 | 0.26 | -0.00 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.23 | 0.04 | -0.02 | 0.10 | 0.42 | -0.02 | 0.49 | -0.02 | -0.43 | -0.42 | -0.37 | -0.40 | 0.40 | 0.52 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.60 | 0.53% | 0.64% | 5.1% |
| 2 | 0.27 | 0.59 | 0.64% | 0.49% | 3.9% |
| 5 | 0.28 | 0.56 | 0.65% | 0.42% | 3.3% |
| 10 | 0.26 | 0.53 | 0.60% | 0.38% | 3.0% |
| 20 | 0.25 | 0.50 | 0.58% | 0.35% | 2.8% |
| 40 | 0.28 | 0.52 | 0.67% | 0.32% | 2.5% |
| 60 | 0.32 | 0.55 | 0.77% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.05 | -0.07 | -0.08 | -0.10 | -0.09 | -0.09 | -0.08 | -0.07 | -0.05 | -0.03 | -0.05 | -0.05 | -0.05 | -0.04 | -0.04 | -0.03 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.36 | -0.13 | 0.36 | -0.13 | -0.47 | -0.77 |
| 2013 | -0.27 | 1.47 | 0.86 | 1.47 | 0.86 | 0.70 | 0.32 |
| 2014 | 0.39 | 1.51 | 1.09 | 1.51 | 1.09 | 1.60 | 1.32 |
| 2015 | -0.41 | 0.84 | 0.38 | 0.84 | 0.38 | 0.95 | 0.64 |
| 2016 | 0.36 | -0.83 | -1.18 | -0.83 | -1.18 | -1.54 | -1.76 |
| 2017 | -0.29 | 0.88 | 0.47 | 0.88 | 0.47 | 1.25 | 0.97 |
| 2018 | -0.41 | 1.36 | 0.96 | 1.36 | 0.96 | 1.91 | 1.66 |
| 2019 | -0.54 | -0.21 | -0.58 | -0.21 | -0.58 | -0.34 | -0.57 |
| 2020 | -0.26 | 1.99 | 1.73 | 1.99 | 1.73 | 2.17 | 2.00 |
| 2021 | 0.79 | -0.87 | -1.20 | -0.87 | -1.20 | -0.70 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 125% of the gross P&L (20% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.44% against 1.42%).
- Against the market: long side 1.69% a year (Sharpe 0.49), short side -0.24% (Sharpe -0.14; positive = its names lagged the market); long share 116%. Raw: long 9.53%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.20% | 0.18 | 0.27 |
| mid | 13% | 0.18% | 0.16 | 0.32 |
| high | 73% | 1.04% | 0.70 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.136% | 9.6% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.124% | 8.7% | 2014 |
| ILMN@2004-01-02 | ILMN | 0.098% | 6.9% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.097% | 6.8% | 2517 |
| AMD@2004-01-02 | AMD | 0.091% | 6.4% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.086% | 6.0% | 2517 |
| Z@2011-07-20 | Z | 0.072% | 5.0% | 2391 |
| EXAS@2004-01-02 | EXAS | 0.072% | 5.0% | 2517 |
| CRM@2004-06-23 | CRM | 0.068% | 4.8% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.066% | 4.6% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00350 | 281.1% | 0.9841% | 6.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00277 | 168.1% | 0.4653% | 3.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00341 | -85.4% | -0.2907% | -2.0% | yes |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00312 | 92.8% | 0.2896% | 2.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00295 | 92.4% | 0.2722% | 1.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00447 | 55.4% | 0.2475% | 1.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00338 | 72.9% | 0.2464% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2358% | -1.7% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | 0.00399 | -58.1% | -0.2320% | -1.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00334 | 69.2% | 0.2313% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.01 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **70,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
