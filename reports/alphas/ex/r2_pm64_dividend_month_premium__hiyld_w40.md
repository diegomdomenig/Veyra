# r2_pm64_dividend_month_premium__hiyld_w40

Top-third yield payers, predicted ex-date 1-40 sessions ahead (the window's edge).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 23% / 12% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.57 |
| residual Sharpe after momentum and reversal | 0.74 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.62 |
| rank IC x 100 | 0.10 | 0.23 |
| IC t-stat | 0.95 | 2.47 |
| P&L t-stat, gross, unsmoothed | 2.53 | 1.82 |
| Sharpe, gross, best-net half-life | 0.41 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.74** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.79 | 0.74 | 0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.06 | -0.09 | 0.06 | 0.05 | 0.22 | -0.02 | 0.04 | 0.01 | 0.07 | -0.11 | -0.00 | -0.09 | 0.08 | 0.09 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.79 | -0.92% | 1.68% | 13.4% |
| 2 | -0.50 | 0.68 | -0.67% | 1.32% | 10.5% |
| 5 | -0.36 | 0.72 | -0.50% | 1.27% | 10.0% |
| 10 | -0.34 | 0.66 | -0.51% | 1.27% | 10.1% |
| 20 | -0.28 | 0.58 | -0.46% | 1.19% | 9.5% |
| 40 | -0.18 | 0.49 | -0.34% | 1.00% | 8.0% |
| 60 | -0.14 | 0.41 | -0.29% | 0.86% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.08 | 0.07 | 0.06 | 0.06 | 0.04 | 0.06 | 0.08 | 0.04 | 0.03 | 0.01 | -0.03 | -0.06 | -0.10 | -0.10 | -0.15 | -0.04 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.25 | 0.36 | 2.25 | 0.36 | 0.63 | -0.14 |
| 2013 | 0.28 | 2.82 | 0.91 | 2.82 | 0.91 | 2.00 | 1.28 |
| 2014 | 0.12 | 0.57 | -1.44 | 0.57 | -1.44 | 0.36 | -0.39 |
| 2015 | -0.13 | -0.53 | -2.09 | -0.53 | -2.09 | 0.90 | 0.29 |
| 2016 | 0.37 | 1.05 | -0.50 | 1.05 | -0.50 | 0.29 | -0.27 |
| 2017 | -0.07 | -0.29 | -2.06 | -0.29 | -2.06 | 0.13 | -0.61 |
| 2018 | 0.08 | -0.80 | -2.30 | -0.80 | -2.30 | 1.33 | 0.76 |
| 2019 | -0.52 | 0.02 | -1.61 | 0.02 | -1.61 | -0.32 | -0.89 |
| 2020 | 0.46 | 2.17 | 1.28 | 2.17 | 1.28 | 0.05 | -0.29 |
| 2021 | 0.09 | 0.43 | -1.13 | 0.43 | -1.13 | -0.47 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 7% of the gross P&L (23% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.05% against 1.02%).
- Against the market: long side 0.33% a year (Sharpe 0.11), short side 0.70% (Sharpe 0.23; positive = its names lagged the market); long share 32%. Raw: long 8.19%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.64% | 0.75 | 0.32 |
| mid | 22% | 0.22% | 0.25 | 0.30 |
| high | 15% | 0.15% | 0.19 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNSL@2005-07-22 | CNSL | 0.073% | 7.2% | 1865 |
| PLCE@2004-01-02 | PLCE | -0.065% | -6.4% | 2517 |
| SFL@2004-06-17 | SFL | 0.061% | 6.0% | 2517 |
| PER@2011-08-11 | PER | 0.056% | 5.5% | 796 |
| IBOC@2004-01-02 | IBOC | -0.056% | -5.5% | 2517 |
| CODI@2006-05-11 | CODI | 0.056% | 5.5% | 2411 |
| CVI@2007-10-23 | CVI | -0.056% | -5.5% | 2517 |
| IHP@2004-01-02 | DIN | -0.055% | -5.4% | 2517 |
| SUP@2004-01-02 | SUP | 0.055% | 5.4% | 1761 |
| LAZ@2005-05-05 | LAZ | 0.052% | 5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00325 | 85.2% | 0.2770% | 2.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00322 | 75.0% | -0.2411% | -2.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00347 | 66.2% | 0.2295% | 2.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00373 | -59.5% | 0.2220% | 2.2% |  |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.00487 | 36.9% | -0.1801% | -1.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00299 | -58.4% | -0.1745% | -1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00204 | 83.0% | 0.1695% | 1.7% |  |
| 2017-11-09 | OLG@2004-01-02 | BRS | -0.00375 | 44.4% | -0.1665% | -1.6% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00309 | -53.9% | -0.1663% | -1.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00326 | 50.4% | 0.1646% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.10 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **59,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
