# r2_in32_plan_stop__noiii

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); 4 of 5 months; without condition (iii) (variant b).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 216% / 24% / 85% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0061 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.34 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.34 |
| residual Sharpe after momentum and reversal | 0.39 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.36 |
| rank IC x 100 | -0.07 | -0.22 |
| IC t-stat | -0.42 | -1.74 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.07 |
| Sharpe, gross, best-net half-life | 0.52 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.39** | 0.25 | 0.01 | 0.19 |
| unsmoothed (h0) | 0.53 | 0.39 | 0.25 | 0.01 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.21 | 0.05 | -0.02 | 0.10 | 0.38 | -0.02 | 0.47 | -0.03 | -0.40 | -0.39 | -0.36 | -0.37 | 0.39 | 0.47 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.53 | 0.44% | 0.67% | 5.4% |
| 2 | 0.23 | 0.52 | 0.59% | 0.51% | 4.0% |
| 5 | 0.23 | 0.49 | 0.58% | 0.43% | 3.4% |
| 10 | 0.20 | 0.45 | 0.50% | 0.39% | 3.1% |
| 20 | 0.19 | 0.43 | 0.49% | 0.36% | 2.8% |
| 40 | 0.25 | 0.48 | 0.63% | 0.33% | 2.6% |
| 60 | 0.30 | 0.52 | 0.76% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.09 | -0.11 | -0.13 | -0.13 | -0.13 | -0.12 | -0.11 | -0.11 | -0.10 | -0.07 | -0.08 | -0.08 | -0.09 | -0.07 | -0.08 | -0.07 | -0.07 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.16 | -0.29 | 0.16 | -0.29 | -0.62 | -0.90 |
| 2013 | -0.08 | 1.59 | 1.06 | 1.59 | 1.06 | 1.17 | 0.82 |
| 2014 | 0.49 | 1.75 | 1.38 | 1.75 | 1.38 | 1.74 | 1.51 |
| 2015 | -0.41 | 0.88 | 0.43 | 0.88 | 0.43 | 0.54 | 0.25 |
| 2016 | 0.16 | -0.92 | -1.25 | -0.92 | -1.25 | -1.69 | -1.91 |
| 2017 | -0.35 | 0.47 | 0.06 | 0.47 | 0.06 | 0.82 | 0.55 |
| 2018 | -0.51 | 1.15 | 0.76 | 1.15 | 0.76 | 1.99 | 1.77 |
| 2019 | -0.64 | -0.08 | -0.42 | -0.08 | -0.42 | 0.09 | -0.14 |
| 2020 | -0.45 | 2.05 | 1.77 | 2.05 | 1.77 | 2.20 | 2.03 |
| 2021 | 0.84 | -1.12 | -1.41 | -1.12 | -1.41 | -1.03 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 216% of the gross P&L (24% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.44% against 1.37%).
- Against the market: long side 1.75% a year (Sharpe 0.47), short side -0.34% (Sharpe -0.18; positive = its names lagged the market); long share 124%. Raw: long 9.58%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.43% | 0.36 | 0.27 |
| mid | -26% | -0.36% | -0.28 | 0.32 |
| high | 95% | 1.30% | 0.75 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.171% | 12.5% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.150% | 10.9% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.145% | 10.6% | 2014 |
| ILMN@2004-01-02 | ILMN | 0.119% | 8.7% | 2517 |
| AMD@2004-01-02 | AMD | 0.117% | 8.5% | 1532 |
| CIEN@2004-01-02 | CIEN | 0.096% | 7.0% | 2517 |
| VEEV@2013-10-16 | VEEV | 0.093% | 6.8% | 1826 |
| CRM@2004-06-23 | CRM | 0.093% | 6.8% | 2517 |
| TTD@2016-09-21 | TTD | 0.092% | 6.7% | 1070 |
| Z@2011-07-20 | Z | 0.087% | 6.3% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00464 | 281.1% | 1.3051% | 9.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00473 | 92.8% | 0.4389% | 3.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00455 | -85.4% | -0.3886% | -2.8% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00519 | 72.9% | 0.3783% | 2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00377 | 92.4% | 0.3486% | 2.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.00490 | 61.9% | 0.3031% | 2.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00431 | 69.2% | 0.2984% | 2.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00526 | 55.4% | 0.2912% | 2.1% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.00570 | -50.9% | -0.2900% | -2.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00467 | 61.6% | 0.2877% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.08 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **69,988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
