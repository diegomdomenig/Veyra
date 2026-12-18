# r2_pm64_dividend_month_premium__hiyld_yld

Top-third yield payers, scaled by the yield (+Y in the window, payers balance).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.09 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.16 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 23% / 18% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.97 |
| residual Sharpe after momentum and reversal | 1.09 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.16 | 1.00 |
| rank IC x 100 | 0.21 | 0.11 |
| IC t-stat | 1.99 | 1.17 |
| P&L t-stat, gross, unsmoothed | 3.41 | 3.07 |
| Sharpe, gross, best-net half-life | 0.31 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.36 |
| best-net half-life | 60 | 0 |
| style R² | 0.56 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **1.09** | 0.08 | -0.01 | 0.07 |
| unsmoothed (h0) | 1.13 | 1.09 | 0.08 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.19 | 0.02 | -0.04 | 0.09 | 0.58 | -0.10 | 0.38 | 0.09 | -0.53 | -0.35 | -0.26 | -0.29 | 0.35 | 0.56 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 1.13 | -0.51% | 1.76% | 14.0% |
| 2 | -0.35 | 0.85 | -0.47% | 1.39% | 11.0% |
| 5 | -0.52 | 0.57 | -0.75% | 1.32% | 10.5% |
| 10 | -0.65 | 0.33 | -1.00% | 1.27% | 10.0% |
| 20 | -0.56 | 0.23 | -0.98% | 1.13% | 9.0% |
| 40 | -0.28 | 0.29 | -0.56% | 0.90% | 7.1% |
| 60 | -0.15 | 0.31 | -0.33% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.17 | 0.13 | 0.08 | 0.10 | 0.11 | 0.12 | 0.09 | 0.10 | 0.07 | 0.02 | -0.00 | -0.06 | -0.03 | -0.03 | -0.02 | -0.05 | -0.08 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 4.10 | 2.29 | 4.10 | 2.29 | 0.35 | -0.37 |
| 2013 | 0.30 | 2.83 | 0.98 | 2.83 | 0.98 | 0.76 | 0.06 |
| 2014 | -0.04 | 1.06 | -0.90 | 1.06 | -0.90 | -0.20 | -0.99 |
| 2015 | -0.08 | -0.56 | -2.14 | -0.56 | -2.14 | 0.92 | 0.41 |
| 2016 | -0.16 | -0.70 | -2.19 | -0.70 | -2.19 | -2.09 | -2.59 |
| 2017 | 0.36 | 0.15 | -1.70 | 0.15 | -1.70 | 1.56 | 0.98 |
| 2018 | 0.22 | -0.02 | -1.60 | -0.02 | -1.60 | 1.16 | 0.60 |
| 2019 | -0.28 | 1.10 | -0.48 | 1.10 | -0.48 | 0.67 | 0.19 |
| 2020 | 0.50 | 2.57 | 1.60 | 2.57 | 1.60 | 0.62 | 0.34 |
| 2021 | 0.70 | 0.90 | -0.67 | 0.90 | -0.67 | -0.31 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 60% of the gross P&L (23% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 1.53% against 1.50%).
- Against the market: long side 0.90% a year (Sharpe 0.30), short side 0.62% (Sharpe 0.19; positive = its names lagged the market); long share 59%. Raw: long 8.76%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.73% | 0.86 | 0.32 |
| mid | 11% | 0.17% | 0.19 | 0.30 |
| high | 40% | 0.60% | 0.78 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.099% | -6.6% | 2517 |
| CODI@2006-05-11 | CODI | 0.099% | 6.6% | 2411 |
| TRGP@2010-12-07 | TRGP | 0.097% | 6.5% | 2517 |
| SSW@2005-08-09 | ATCO | 0.091% | 6.1% | 2517 |
| CVI@2007-10-23 | CVI | -0.081% | -5.4% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.079% | -5.2% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.073% | 4.8% | 1865 |
| SFL@2004-06-17 | SFL | 0.069% | 4.6% | 2517 |
| PER@2011-08-11 | PER | 0.054% | 3.6% | 796 |
| GES@2004-01-02 | GES | 0.052% | 3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00484 | 85.2% | 0.4121% | 2.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00511 | -58.4% | -0.2984% | -2.0% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00583 | -44.2% | -0.2579% | -1.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00512 | 48.1% | 0.2464% | 1.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00427 | -50.5% | -0.2158% | -1.4% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00614 | -32.8% | -0.2017% | -1.3% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00485 | -39.9% | -0.1935% | -1.3% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00566 | -33.9% | -0.1916% | -1.3% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00324 | -57.0% | -0.1844% | -1.2% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00462 | 38.6% | 0.1782% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **58,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
