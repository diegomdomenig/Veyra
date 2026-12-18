# r2_pm64_dividend_month_premium__hiyld_small

Top-third yield payers, less liquid half only.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 13% / 61% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -2.93 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 14.3% |
| cost-model cost a year | 10.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 1.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.83 |
| residual Sharpe after momentum and reversal | 0.98 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.87 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 1.64 | 1.16 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.75 |
| Sharpe, gross, best-net half-life | 0.77 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.01 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.98** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.96 | 0.98 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.01 | 0.06 | -0.09 | 0.01 | 0.03 | 0.06 | -0.01 | -0.01 | 0.03 | -0.00 | -0.00 | 0.02 | 0.03 | 0.02 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.96 | -0.03% | 2.60% | 20.7% |
| 2 | 0.05 | 0.77 | 0.14% | 1.80% | 14.3% |
| 5 | -0.18 | 0.48 | -0.50% | 1.58% | 12.5% |
| 10 | -0.45 | 0.18 | -1.23% | 1.46% | 11.5% |
| 20 | -0.64 | -0.06 | -1.72% | 1.31% | 10.4% |
| 40 | -0.64 | -0.14 | -1.75% | 1.13% | 9.0% |
| 60 | -0.59 | -0.14 | -1.66% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.06 | 0.05 | 0.02 | -0.03 | -0.04 | -0.01 | -0.00 | 0.01 | -0.01 | -0.01 | -0.00 | 0.01 | -0.02 | -0.02 | -0.07 | -0.06 | -0.07 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 3.17 | 1.98 | 3.17 | 1.98 | 2.82 | 1.96 |
| 2013 | -0.01 | 0.54 | -0.64 | 0.54 | -0.64 | 0.43 | -0.44 |
| 2014 | 0.01 | 1.77 | 0.37 | 1.77 | 0.37 | 1.58 | 0.58 |
| 2015 | -0.16 | 0.48 | -0.50 | 0.48 | -0.50 | 0.33 | -0.43 |
| 2016 | -0.02 | 0.83 | -0.05 | 0.83 | -0.05 | 0.54 | -0.13 |
| 2017 | -0.02 | 0.64 | -0.39 | 0.64 | -0.39 | 0.87 | 0.10 |
| 2018 | 0.01 | 0.57 | -0.38 | 0.57 | -0.38 | 0.49 | -0.22 |
| 2019 | 0.35 | 1.35 | 0.30 | 1.35 | 0.30 | 0.72 | -0.04 |
| 2020 | 0.49 | 1.02 | 0.43 | 1.02 | 0.43 | 0.93 | 0.49 |
| 2021 | 0.03 | -0.08 | -1.50 | -0.08 | -1.50 | -0.72 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 92% of the gross P&L (13% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.84% against 2.83%).
- Against the market: long side 1.53% a year (Sharpe 0.30), short side 1.30% (Sharpe 0.27; positive = its names lagged the market); long share 54%. Raw: long 9.40%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 2.23% | 0.80 | 0.69 |
| mid | 21% | 0.60% | 0.30 | 0.31 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SSW@2005-08-09 | ATCO | 0.401% | 14.2% | 2517 |
| CODI@2006-05-11 | CODI | 0.378% | 13.4% | 2295 |
| TK@2004-01-02 | TK | 0.261% | 9.2% | 1075 |
| CNSL@2005-07-22 | CNSL | 0.254% | 9.0% | 1865 |
| SFL@2004-06-17 | SFL | 0.239% | 8.5% | 2517 |
| EV@2004-01-02 | EV | 0.190% | 6.7% | 222 |
| PER@2011-08-11 | PER | 0.184% | 6.5% | 795 |
| IHP@2004-01-02 | DIN | -0.175% | -6.2% | 1090 |
| WABC@2004-01-02 | WABC | -0.172% | -6.1% | 2015 |
| CTR@2004-01-02 | CATO | 0.154% | 5.4% | 1870 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.02601 | 85.2% | 2.2156% | 7.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.01987 | -58.4% | -1.1611% | -4.1% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.03278 | -32.8% | -1.0760% | -3.8% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.02431 | -44.2% | -1.0748% | -3.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.02110 | 48.1% | 1.0160% | 3.6% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.02581 | -33.9% | -0.8744% | -3.1% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.02518 | 33.5% | 0.8442% | 3.0% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.01182 | 66.0% | -0.7799% | -2.8% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.01918 | -39.9% | -0.7653% | -2.7% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.02266 | -31.4% | -0.7122% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.04 | nan |

## Trials

Trials in this window, every evaluation counted: **58,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
