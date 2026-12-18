# r2_pm64_dividend_month_premium__yld

Main scaled by the last dividend's yield (dividend / close before its ex-date): +Y in the window, payers balance.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 277% / 16% / 46% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | -1.24 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / -0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.28 |
| residual Sharpe after momentum and reversal | 0.45 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.27 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.10 | -0.64 |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.92 |
| Sharpe, gross, best-net half-life | -0.44 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.19 | -1.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.45** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.45 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | 0.11 | -0.08 | 0.06 | 0.28 | -0.11 | -0.01 | -0.14 | -0.09 | 0.28 | 0.06 | -0.03 | 0.02 | 0.04 | 0.20 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.41 | -1.64% | 1.79% | 14.2% |
| 2 | -1.47 | 0.22 | -1.45% | 1.41% | 11.2% |
| 5 | -1.50 | 0.09 | -1.50% | 1.34% | 10.6% |
| 10 | -1.54 | -0.05 | -1.59% | 1.29% | 10.2% |
| 20 | -1.48 | -0.25 | -1.65% | 1.12% | 8.9% |
| 40 | -1.27 | -0.36 | -1.52% | 0.83% | 6.6% |
| 60 | -1.19 | -0.44 | -1.45% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.04 | -0.12 | -0.15 | -0.13 | -0.12 | -0.13 | -0.12 | -0.13 | -0.11 | -0.12 | -0.12 | -0.10 | -0.13 | -0.15 | -0.15 | -0.15 | -0.15 | -0.16 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 2.62 | 0.19 | 2.62 | 0.19 | -0.10 | -0.92 |
| 2013 | 0.19 | 1.90 | -0.71 | 1.90 | -0.71 | 0.37 | -0.62 |
| 2014 | -0.33 | 1.34 | -1.49 | 1.34 | -1.49 | -0.06 | -0.98 |
| 2015 | -0.25 | -1.12 | -3.30 | -1.12 | -3.30 | -1.55 | -2.41 |
| 2016 | -0.31 | -0.02 | -2.02 | -0.02 | -2.02 | 0.19 | -0.57 |
| 2017 | 0.10 | -1.08 | -3.30 | -1.08 | -3.30 | -1.05 | -2.00 |
| 2018 | 0.05 | -0.43 | -2.56 | -0.43 | -2.56 | 2.15 | 1.36 |
| 2019 | -0.03 | -0.39 | -2.64 | -0.39 | -2.64 | -1.19 | -1.92 |
| 2020 | 0.96 | 1.74 | 0.25 | 1.74 | 0.25 | -0.64 | -1.16 |
| 2021 | -0.39 | -0.24 | -2.47 | -0.24 | -2.47 | -2.09 | -2.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 277% of the gross P&L (16% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.37% against 0.39%).
- Against the market: long side 0.25% a year (Sharpe 0.11), short side 0.15% (Sharpe 0.07; positive = its names lagged the market); long share 63%. Raw: long 8.12%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.22% | 0.36 | 0.30 |
| mid | -61% | -0.24% | -0.39 | 0.30 |
| high | 105% | 0.41% | 0.67 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.064% | 16.4% | 2411 |
| SSW@2005-08-09 | ATCO | 0.056% | 14.4% | 2517 |
| IHP@2004-01-02 | DIN | -0.052% | -13.2% | 2517 |
| SFL@2004-06-17 | SFL | 0.044% | 11.2% | 2517 |
| CVI@2007-10-23 | CVI | -0.042% | -10.7% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.039% | 10.0% | 1865 |
| PLCE@2004-01-02 | PLCE | -0.036% | -9.1% | 2517 |
| HAS@2004-01-02 | HAS | 0.035% | 9.0% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.035% | 9.0% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.034% | 8.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00283 | 85.2% | 0.2412% | 6.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00260 | 69.6% | 0.1811% | 4.6% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00308 | -58.4% | -0.1802% | -4.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00361 | 48.1% | 0.1736% | 4.4% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00351 | -44.2% | -0.1552% | -4.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00201 | 76.6% | 0.1538% | 3.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00284 | -50.5% | -0.1433% | -3.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00178 | 71.5% | 0.1271% | 3.2% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00213 | 57.1% | 0.1215% | 3.1% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00305 | 38.6% | 0.1178% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.14 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **57,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
