# r2_pm64_dividend_month_premium__hiyld

Main among the top-third yield regular payers only (others 0).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 23% / 19% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0062 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.95 |
| residual Sharpe after momentum and reversal | 1.04 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.98 |
| rank IC x 100 | 0.16 | 0.10 |
| IC t-stat | 1.59 | 1.09 |
| P&L t-stat, gross, unsmoothed | 3.26 | 2.99 |
| Sharpe, gross, best-net half-life | 0.29 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.38 |
| best-net half-life | 60 | 0 |
| style R² | 0.53 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.04** | 0.07 | -0.01 | 0.06 |
| unsmoothed (h0) | 1.09 | 1.04 | 0.07 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.18 | 0.01 | -0.04 | 0.08 | 0.56 | -0.09 | 0.37 | 0.08 | -0.51 | -0.35 | -0.25 | -0.28 | 0.34 | 0.53 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 1.09 | -0.57% | 1.76% | 13.9% |
| 2 | -0.40 | 0.81 | -0.54% | 1.40% | 11.1% |
| 5 | -0.58 | 0.54 | -0.82% | 1.33% | 10.6% |
| 10 | -0.71 | 0.30 | -1.08% | 1.29% | 10.2% |
| 20 | -0.64 | 0.19 | -1.09% | 1.17% | 9.3% |
| 40 | -0.34 | 0.27 | -0.68% | 0.96% | 7.6% |
| 60 | -0.21 | 0.29 | -0.46% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.09 | 0.05 | 0.07 | 0.10 | 0.10 | 0.08 | 0.09 | 0.05 | 0.01 | -0.01 | -0.08 | -0.04 | -0.04 | -0.02 | -0.03 | -0.06 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 4.07 | 2.26 | 4.07 | 2.26 | 0.43 | -0.32 |
| 2013 | 0.25 | 2.80 | 0.93 | 2.80 | 0.93 | 0.78 | 0.05 |
| 2014 | -0.09 | 0.84 | -1.12 | 0.84 | -1.12 | -0.46 | -1.30 |
| 2015 | -0.14 | -0.67 | -2.26 | -0.67 | -2.26 | 0.81 | 0.28 |
| 2016 | -0.20 | -0.58 | -2.06 | -0.58 | -2.06 | -1.86 | -2.39 |
| 2017 | 0.22 | 0.04 | -1.81 | 0.04 | -1.81 | 1.49 | 0.87 |
| 2018 | 0.22 | -0.05 | -1.62 | -0.05 | -1.62 | 1.17 | 0.57 |
| 2019 | -0.29 | 1.04 | -0.54 | 1.04 | -0.54 | 0.58 | 0.06 |
| 2020 | 0.47 | 2.53 | 1.57 | 2.53 | 1.57 | 0.54 | 0.25 |
| 2021 | 0.66 | 0.84 | -0.73 | 0.84 | -0.73 | -0.33 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 66% of the gross P&L (23% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.46% against 1.44%).
- Against the market: long side 0.90% a year (Sharpe 0.30), short side 0.55% (Sharpe 0.17; positive = its names lagged the market); long share 62%. Raw: long 8.76%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.73% | 0.86 | 0.32 |
| mid | 10% | 0.15% | 0.17 | 0.30 |
| high | 39% | 0.56% | 0.72 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.101% | -7.0% | 2517 |
| CODI@2006-05-11 | CODI | 0.100% | 6.9% | 2411 |
| TRGP@2010-12-07 | TRGP | 0.097% | 6.8% | 2517 |
| SSW@2005-08-09 | ATCO | 0.089% | 6.2% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.078% | -5.4% | 2517 |
| CVI@2007-10-23 | CVI | -0.077% | -5.4% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.073% | 5.0% | 1865 |
| SFL@2004-06-17 | SFL | 0.066% | 4.6% | 2517 |
| GES@2004-01-02 | GES | 0.053% | 3.7% | 2517 |
| PER@2011-08-11 | PER | 0.053% | 3.7% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00484 | 85.2% | 0.4124% | 2.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00511 | -58.4% | -0.2983% | -2.1% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00591 | -44.2% | -0.2611% | -1.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00517 | 48.1% | 0.2489% | 1.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00411 | -50.5% | -0.2073% | -1.4% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00622 | -32.8% | -0.2041% | -1.4% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00489 | -39.9% | -0.1951% | -1.4% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00573 | -33.9% | -0.1940% | -1.4% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00479 | 38.6% | 0.1848% | 1.3% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.00526 | 33.5% | 0.1762% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.14 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **57,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
