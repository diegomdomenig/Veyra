# r2_pm64_dividend_month_premium__yq50

Main among the top-half yield regular payers only (others 0).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.62 |
| residual Sharpe after momentum and reversal | 0.90 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.64 |
| rank IC x 100 | 0.02 | -0.04 |
| IC t-stat | 0.21 | -0.43 |
| P&L t-stat, gross, unsmoothed | 2.58 | 2.01 |
| Sharpe, gross, best-net half-life | 0.14 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.81 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.90** | 0.03 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.86 | 0.90 | 0.03 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.17 | -0.01 | -0.02 | 0.11 | 0.48 | -0.08 | 0.30 | 0.05 | -0.36 | -0.28 | -0.21 | -0.23 | 0.31 | 0.35 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.86 | -1.10% | 1.81% | 14.4% |
| 2 | -0.83 | 0.65 | -0.95% | 1.44% | 11.4% |
| 5 | -0.93 | 0.47 | -1.09% | 1.38% | 11.0% |
| 10 | -1.04 | 0.29 | -1.26% | 1.36% | 10.8% |
| 20 | -1.02 | 0.14 | -1.35% | 1.29% | 10.2% |
| 40 | -0.73 | 0.16 | -1.14% | 1.14% | 9.0% |
| 60 | -0.60 | 0.14 | -1.03% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.03 | -0.01 | 0.01 | 0.02 | 0.03 | 0.03 | 0.03 | 0.05 | 0.02 | -0.00 | -0.04 | -0.00 | -0.05 | -0.05 | -0.02 | -0.04 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 3.71 | 1.53 | 3.71 | 1.53 | 0.22 | -0.73 |
| 2013 | 0.12 | 2.97 | 0.84 | 2.97 | 0.84 | 0.89 | -0.03 |
| 2014 | -0.48 | 0.47 | -1.93 | 0.47 | -1.93 | -1.88 | -3.08 |
| 2015 | -0.29 | -0.41 | -2.35 | -0.41 | -2.35 | 1.42 | 0.62 |
| 2016 | -0.19 | -0.14 | -2.00 | -0.14 | -2.00 | -1.29 | -2.15 |
| 2017 | 0.15 | -0.63 | -2.73 | -0.63 | -2.73 | 0.91 | -0.03 |
| 2018 | -0.16 | -0.37 | -2.28 | -0.37 | -2.28 | 1.26 | 0.39 |
| 2019 | -0.08 | 0.78 | -1.18 | 0.78 | -1.18 | 0.42 | -0.33 |
| 2020 | 0.71 | 2.09 | 0.90 | 2.09 | 0.90 | 0.36 | -0.09 |
| 2021 | 0.20 | 0.03 | -1.86 | 0.03 | -1.86 | -1.07 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 100% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 0.96% against 0.96%).
- Against the market: long side 0.58% a year (Sharpe 0.21), short side 0.39% (Sharpe 0.14; positive = its names lagged the market); long share 60%. Raw: long 8.44%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.56% | 0.76 | 0.31 |
| mid | -22% | -0.22% | -0.29 | 0.29 |
| high | 64% | 0.62% | 0.90 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.081% | 8.4% | 2411 |
| IHP@2004-01-02 | DIN | -0.077% | -8.0% | 2517 |
| SSW@2005-08-09 | ATCO | 0.070% | 7.3% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.060% | -6.3% | 2517 |
| CVI@2007-10-23 | CVI | -0.056% | -5.8% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.056% | 5.8% | 1865 |
| SABR@2014-04-17 | SABR | -0.054% | -5.6% | 1701 |
| SFL@2004-06-17 | SFL | 0.050% | 5.2% | 2517 |
| HAS@2004-01-02 | HAS | 0.047% | 4.9% | 2517 |
| OKE@2004-01-02 | OKE | 0.045% | 4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00382 | 85.2% | 0.3250% | 3.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00368 | 69.6% | 0.2565% | 2.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00399 | -58.4% | -0.2329% | -2.4% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00468 | -44.2% | -0.2068% | -2.2% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00412 | 48.1% | 0.1981% | 2.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00275 | 71.5% | 0.1965% | 2.0% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00332 | -50.5% | -0.1676% | -1.7% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00477 | -32.8% | -0.1565% | -1.6% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00441 | -33.9% | -0.1494% | -1.6% |  |
| 2020-03-24 | LNC@2004-01-02 | LNC | 0.00466 | 31.7% | 0.1478% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.03 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **58,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
