# r2_pm64_dividend_month_premium__small

Main within the less liquid half of the regular payers.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 626% / 12% / 354% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.53 |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -2.48 |
| annual return, net of 5 bps | -2.06% |
| daily turnover | 8.4% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | -0.12 |
| residual Sharpe after momentum and reversal | 0.08 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.13 |
| rank IC x 100 | -0.04 | -0.06 |
| IC t-stat | -0.42 | -0.70 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.38 |
| Sharpe, gross, best-net half-life | -0.39 | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 | -1.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.08** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.06 | 0.08 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | 0.00 | -0.07 | 0.05 | 0.00 | 0.00 | -0.15 | -0.02 | -0.02 | 0.01 | 0.04 | 0.03 | 0.01 | 0.04 | 0.05 | -1.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.53 | 0.06 | -2.44% | 2.28% | 18.1% |
| 2 | -1.31 | -0.12 | -2.10% | 1.66% | 13.2% |
| 5 | -1.34 | -0.22 | -2.10% | 1.51% | 12.0% |
| 10 | -1.33 | -0.24 | -2.06% | 1.44% | 11.4% |
| 20 | -1.28 | -0.28 | -2.05% | 1.35% | 10.7% |
| 40 | -1.15 | -0.33 | -2.04% | 1.19% | 9.5% |
| 60 | -1.09 | -0.39 | -2.06% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 | -0.09 | -0.12 | -0.10 | -0.08 | -0.07 | -0.06 | -0.03 | -0.04 | -0.00 | -0.02 | -0.04 | -0.07 | -0.08 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.95 | -0.85 | 0.95 | -0.85 | -1.18 | -1.93 |
| 2013 | -0.42 | -1.07 | -2.87 | -1.07 | -2.87 | -1.35 | -2.17 |
| 2014 | -0.03 | 0.77 | -1.44 | 0.77 | -1.44 | -1.50 | -2.45 |
| 2015 | -0.05 | 1.26 | -0.27 | 1.26 | -0.27 | 2.10 | 1.28 |
| 2016 | -0.38 | 0.46 | -1.02 | 0.46 | -1.02 | 0.53 | -0.20 |
| 2017 | 0.05 | -1.11 | -2.81 | -1.11 | -2.81 | -0.37 | -1.14 |
| 2018 | -0.03 | -0.38 | -1.91 | -0.38 | -1.91 | 0.61 | -0.19 |
| 2019 | 0.25 | 0.26 | -1.42 | 0.26 | -1.42 | -1.66 | -2.42 |
| 2020 | 0.39 | -0.29 | -1.38 | -0.29 | -1.38 | -0.89 | -1.31 |
| 2021 | -0.20 | -0.06 | -1.99 | -0.06 | -1.99 | -0.08 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 626% of the gross P&L (12% of the absolute contributions); top 10 names: 354%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.10%).
- Against the market: long side 0.21% a year (Sharpe 0.06), short side -0.11% (Sharpe -0.03; positive = its names lagged the market); long share 206%. Raw: long 8.09%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 255% | 0.25% | 0.17 | 0.68 |
| mid | -155% | -0.15% | -0.14 | 0.32 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.158% | 163.5% | 2411 |
| SSW@2005-08-09 | ATCO | 0.142% | 146.9% | 2517 |
| TK@2004-01-02 | TK | 0.114% | 117.4% | 1576 |
| PLT@2004-01-02 | PLT | -0.106% | -109.3% | 2267 |
| CNSL@2005-07-22 | CNSL | 0.094% | 97.1% | 1865 |
| SFL@2004-06-17 | SFL | 0.082% | 84.6% | 2517 |
| IHP@2004-01-02 | DIN | -0.075% | -77.5% | 1660 |
| PLAY@2014-10-10 | PLAY | 0.073% | 75.8% | 28 |
| METH@2004-01-09 | MEI | -0.071% | -73.0% | 2054 |
| ABCB@2004-01-02 | ABCB | -0.069% | -71.7% | 1509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.00421 | 124.5% | -0.5243% | -54.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00597 | 85.2% | 0.5086% | 52.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00564 | 76.6% | 0.4318% | 44.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00667 | 62.9% | 0.4201% | 43.4% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00734 | 57.1% | 0.4193% | 43.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00859 | 48.1% | 0.4138% | 42.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00674 | -58.4% | -0.3941% | -40.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00464 | 69.6% | 0.3233% | 33.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00426 | 71.5% | 0.3045% | 31.5% |  |
| 2020-03-18 | SKYW@2004-01-02 | SKYW | 0.00633 | -44.8% | -0.2834% | -29.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.19 | nan |

## Trials

Trials in this window, every evaluation counted: **57,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
