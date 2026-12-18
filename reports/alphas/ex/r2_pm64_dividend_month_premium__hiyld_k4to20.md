# r2_pm64_dividend_month_premium__hiyld_k4to20

Top-third yield payers, 4-20 sessions before the predicted ex-date.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 23% / 11% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0060 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.75 |
| residual Sharpe after momentum and reversal | 0.86 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.78 |
| rank IC x 100 | 0.20 | 0.10 |
| IC t-stat | 1.95 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.30 |
| Sharpe, gross, best-net half-life | 0.35 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.86** | 0.09 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.91 | 0.86 | 0.09 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.19 | 0.02 | -0.05 | 0.07 | 0.59 | -0.10 | 0.40 | 0.09 | -0.57 | -0.36 | -0.27 | -0.29 | 0.36 | 0.60 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.91 | -0.89% | 1.85% | 14.7% |
| 2 | -0.36 | 0.87 | -0.50% | 1.46% | 11.6% |
| 5 | -0.47 | 0.65 | -0.68% | 1.37% | 10.9% |
| 10 | -0.59 | 0.40 | -0.92% | 1.29% | 10.2% |
| 20 | -0.50 | 0.28 | -0.88% | 1.13% | 9.0% |
| 40 | -0.22 | 0.34 | -0.45% | 0.89% | 7.1% |
| 60 | -0.10 | 0.35 | -0.22% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.17 | 0.10 | 0.05 | 0.06 | 0.07 | 0.09 | 0.04 | 0.07 | 0.03 | 0.02 | -0.00 | -0.05 | -0.01 | 0.01 | 0.00 | 0.01 | -0.08 | -0.02 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 3.98 | 2.07 | 3.98 | 2.07 | 0.70 | -0.01 |
| 2013 | 0.25 | 2.54 | 0.66 | 2.54 | 0.66 | 1.01 | 0.32 |
| 2014 | 0.10 | 1.83 | -0.16 | 1.83 | -0.16 | -0.31 | -1.09 |
| 2015 | -0.14 | -0.25 | -1.85 | -0.25 | -1.85 | 0.80 | 0.31 |
| 2016 | -0.11 | -0.52 | -2.13 | -0.52 | -2.13 | -2.01 | -2.50 |
| 2017 | 0.38 | -1.05 | -2.88 | -1.05 | -2.88 | 1.43 | 0.87 |
| 2018 | 0.22 | -0.49 | -2.07 | -0.49 | -2.07 | 0.93 | 0.39 |
| 2019 | -0.34 | 0.39 | -1.22 | 0.39 | -1.22 | 0.80 | 0.32 |
| 2020 | 0.38 | 2.01 | 0.99 | 2.01 | 0.99 | 0.72 | 0.46 |
| 2021 | 0.68 | 1.00 | -0.65 | 1.00 | -0.65 | -0.20 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 70% of the gross P&L (23% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.24% against 1.22%).
- Against the market: long side 0.83% a year (Sharpe 0.28), short side 0.40% (Sharpe 0.13; positive = its names lagged the market); long share 68%. Raw: long 8.69%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.53% | 0.63 | 0.32 |
| mid | 26% | 0.32% | 0.35 | 0.30 |
| high | 30% | 0.37% | 0.47 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.096% | -7.8% | 2517 |
| CODI@2006-05-11 | CODI | 0.094% | 7.7% | 2411 |
| PLCE@2004-01-02 | PLCE | -0.094% | -7.7% | 2517 |
| SSW@2005-08-09 | ATCO | 0.093% | 7.6% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.076% | 6.2% | 2517 |
| CVI@2007-10-23 | CVI | -0.074% | -6.1% | 2517 |
| SFL@2004-06-17 | SFL | 0.067% | 5.5% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.067% | 5.5% | 1865 |
| DTC@2004-01-02 |  | -0.064% | -5.3% | 2496 |
| UNM@2004-01-02 | UNM | 0.060% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00531 | 85.2% | 0.4524% | 3.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00536 | -58.4% | -0.3134% | -2.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00565 | 48.1% | 0.2720% | 2.2% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00605 | -44.2% | -0.2676% | -2.2% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00642 | -32.8% | -0.2106% | -1.7% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00511 | -39.9% | -0.2040% | -1.7% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00517 | 38.6% | 0.1992% | 1.6% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00585 | -33.9% | -0.1983% | -1.6% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00330 | -57.0% | -0.1879% | -1.5% |  |
| 2020-03-24 | DRI@2004-01-02 | DRI | 0.00577 | 31.3% | 0.1807% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.16 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **58,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
