# r2_pm64_dividend_month_premium__yq80

Main among the top-fifth yield regular payers only (others 0).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.99 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 27% / 25% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0083 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.78 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.03 | 0.78 |
| residual Sharpe after momentum and reversal | 0.99 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.80 |
| rank IC x 100 | 0.14 | -0.00 |
| IC t-stat | 1.13 | -0.02 |
| P&L t-stat, gross, unsmoothed | 3.06 | 2.45 |
| Sharpe, gross, best-net half-life | 0.42 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.99** | 0.14 | -0.02 | 0.14 |
| unsmoothed (h0) | 1.03 | 0.99 | 0.14 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.17 | 0.04 | -0.05 | 0.03 | 0.58 | -0.02 | 0.41 | 0.11 | -0.62 | -0.36 | -0.28 | -0.29 | 0.35 | 0.63 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 1.03 | -0.21% | 1.68% | 13.3% |
| 2 | -0.13 | 0.76 | -0.23% | 1.32% | 10.5% |
| 5 | -0.29 | 0.51 | -0.54% | 1.24% | 9.8% |
| 10 | -0.41 | 0.27 | -0.84% | 1.14% | 9.1% |
| 20 | -0.32 | 0.22 | -0.72% | 0.95% | 7.6% |
| 40 | -0.03 | 0.36 | -0.07% | 0.70% | 5.6% |
| 60 | 0.09 | 0.42 | 0.23% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.12 | 0.13 | 0.07 | 0.02 | 0.08 | 0.11 | 0.11 | 0.04 | -0.10 | -0.10 | -0.17 | -0.14 | -0.11 | -0.14 | -0.17 | -0.21 | -0.25 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 3.05 | 1.53 | 3.05 | 1.53 | 0.75 | 0.23 |
| 2013 | 0.18 | 1.51 | 0.11 | 1.51 | 0.11 | 0.71 | 0.15 |
| 2014 | -0.25 | 0.90 | -0.51 | 0.90 | -0.51 | -0.80 | -1.34 |
| 2015 | -0.10 | 1.01 | -0.08 | 1.01 | -0.08 | 2.05 | 1.71 |
| 2016 | -0.04 | -0.80 | -2.01 | -0.80 | -2.01 | -1.19 | -1.55 |
| 2017 | 0.46 | 1.37 | -0.07 | 1.37 | -0.07 | 1.70 | 1.31 |
| 2018 | 0.02 | 0.20 | -0.98 | 0.20 | -0.98 | 0.72 | 0.32 |
| 2019 | -0.96 | 0.83 | -0.46 | 0.83 | -0.46 | 0.37 | 0.01 |
| 2020 | 0.32 | 2.02 | 1.31 | 2.02 | 1.31 | 0.54 | 0.34 |
| 2021 | 0.91 | 0.41 | -0.74 | 0.41 | -0.74 | -0.41 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: 32% of the gross P&L (27% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.72% against 1.72%).
- Against the market: long side 1.05% a year (Sharpe 0.34), short side 0.70% (Sharpe 0.20; positive = its names lagged the market); long share 60%. Raw: long 8.90%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.04% | 0.95 | 0.34 |
| mid | 12% | 0.21% | 0.20 | 0.31 |
| high | 28% | 0.48% | 0.46 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.131% | 7.6% | 2411 |
| CVI@2007-10-23 | CVI | -0.109% | -6.3% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.107% | 6.2% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.106% | 6.2% | 1865 |
| SSW@2005-08-09 | ATCO | 0.101% | 5.8% | 2517 |
| SFL@2004-06-17 | SFL | 0.093% | 5.4% | 2517 |
| PER@2011-08-11 | PER | 0.082% | 4.7% | 796 |
| GPS@2004-01-02 | GPS | -0.079% | -4.6% | 2517 |
| TUP@2004-01-02 | TUP | 0.070% | 4.0% | 2368 |
| IBOC@2004-01-02 | IBOC | -0.068% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00739 | 85.2% | 0.6294% | 3.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00653 | -58.4% | -0.3817% | -2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00335 | 83.0% | -0.2781% | -1.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00688 | -39.9% | -0.2744% | -1.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00514 | -50.5% | -0.2594% | -1.5% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.00770 | 33.5% | 0.2580% | 1.5% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00747 | -32.8% | -0.2452% | -1.4% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00597 | 38.6% | 0.2301% | 1.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00385 | -59.5% | 0.2291% | 1.3% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00658 | -33.9% | -0.2230% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.07 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **58,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
