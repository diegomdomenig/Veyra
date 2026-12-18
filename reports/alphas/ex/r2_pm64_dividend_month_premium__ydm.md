# r2_pm64_dividend_month_premium__ydm

All regular payers, yield-graded without a cut: Y x (in the 20-session window - share of payers in it).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 18% / 8% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.50 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.21 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.45 |
| residual Sharpe after momentum and reversal | 0.72 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.46 |
| rank IC x 100 | -0.15 | -0.13 |
| IC t-stat | -1.50 | -1.29 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.50 |
| Sharpe, gross, best-net half-life | 0.38 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.72** | 0.06 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.76 | 0.72 | 0.06 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.12 | -0.00 | -0.00 | 0.02 | 0.53 | -0.01 | 0.34 | 0.09 | -0.55 | -0.32 | -0.25 | -0.25 | 0.32 | 0.51 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | 0.76 | -1.28% | 1.83% | 14.5% |
| 2 | -1.00 | 0.54 | -1.11% | 1.45% | 11.5% |
| 5 | -1.04 | 0.38 | -1.20% | 1.39% | 11.1% |
| 10 | -1.01 | 0.27 | -1.29% | 1.38% | 10.9% |
| 20 | -0.78 | 0.24 | -1.18% | 1.30% | 10.3% |
| 40 | -0.37 | 0.36 | -0.69% | 1.10% | 8.8% |
| 60 | -0.20 | 0.38 | -0.41% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.20 | -0.24 | -0.22 | -0.22 | -0.23 | -0.21 | -0.21 | -0.20 | -0.20 | -0.21 | -0.22 | -0.22 | -0.23 | -0.26 | -0.25 | -0.28 | -0.28 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 3.35 | 1.04 | 3.35 | 1.04 | 1.13 | 0.32 |
| 2013 | -0.11 | 1.91 | -0.42 | 1.91 | -0.42 | 0.47 | -0.34 |
| 2014 | -0.63 | 1.19 | -1.39 | 1.19 | -1.39 | -0.76 | -1.63 |
| 2015 | -0.34 | -0.07 | -2.16 | -0.07 | -2.16 | 1.42 | 0.73 |
| 2016 | -0.35 | -0.47 | -2.43 | -0.47 | -2.43 | -0.32 | -0.98 |
| 2017 | 0.11 | -0.12 | -2.32 | -0.12 | -2.32 | 1.12 | 0.40 |
| 2018 | -0.21 | -0.35 | -2.29 | -0.35 | -2.29 | 1.27 | 0.61 |
| 2019 | -0.16 | 0.34 | -1.78 | 0.34 | -1.78 | 0.03 | -0.66 |
| 2020 | 0.75 | 1.89 | 0.62 | 1.89 | 0.62 | 0.49 | 0.17 |
| 2021 | -0.30 | 0.02 | -2.04 | 0.02 | -2.04 | -0.60 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 83% of the gross P&L (18% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.78% against 0.80%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side 0.41% (Sharpe 0.16; positive = its names lagged the market); long share 50%. Raw: long 8.27%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.59% | 0.84 | 0.31 |
| mid | -20% | -0.16% | -0.23 | 0.30 |
| high | 46% | 0.37% | 0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHP@2004-01-02 | DIN | -0.092% | -11.5% | 2517 |
| CVI@2007-10-23 | CVI | -0.080% | -10.0% | 2517 |
| CODI@2006-05-11 | CODI | 0.066% | 8.3% | 2411 |
| SSW@2005-08-09 | ATCO | 0.063% | 7.8% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.061% | 7.6% | 1865 |
| SABR@2014-04-17 | SABR | -0.060% | -7.5% | 1701 |
| TRGP@2010-12-07 | TRGP | 0.052% | 6.4% | 2517 |
| PER@2011-08-11 | PER | 0.049% | 6.1% | 796 |
| SFL@2004-06-17 | SFL | 0.048% | 6.0% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.039% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00295 | 85.2% | 0.2509% | 3.1% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00325 | -58.4% | -0.1899% | -2.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00386 | 48.1% | 0.1856% | 2.3% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00260 | 69.6% | 0.1810% | 2.3% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00355 | -44.2% | -0.1568% | -2.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00242 | 62.4% | -0.1511% | -1.9% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00297 | -50.5% | -0.1498% | -1.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00193 | 76.6% | 0.1477% | 1.8% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00211 | -59.5% | 0.1257% | 1.6% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | -0.00244 | 50.7% | -0.1239% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.23 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **59,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
