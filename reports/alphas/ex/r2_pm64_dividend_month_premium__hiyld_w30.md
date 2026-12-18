# r2_pm64_dividend_month_premium__hiyld_w30

Top-third yield payers, predicted ex-date 1-30 sessions ahead.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.20 / 1.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0055 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.28 | 1.21 |
| residual Sharpe after momentum and reversal | 1.20 | 1.23 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.24 |
| rank IC x 100 | 0.09 | 0.18 |
| IC t-stat | 0.95 | 1.96 |
| P&L t-stat, gross, unsmoothed | 4.02 | 3.72 |
| Sharpe, gross, best-net half-life | 1.20 | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.20** | 0.05 | 0.01 | 0.03 |
| unsmoothed (h0) | 1.28 | 1.20 | 0.05 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.04 | -0.03 | 0.02 | -0.01 | 0.19 | -0.02 | 0.07 | 0.04 | -0.07 | -0.10 | 0.00 | -0.08 | 0.07 | 0.05 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 1.28 | -0.29% | 1.67% | 13.3% |
| 2 | 0.01 | 1.20 | 0.01% | 1.31% | 10.4% |
| 5 | -0.08 | 1.01 | -0.11% | 1.26% | 10.0% |
| 10 | -0.26 | 0.79 | -0.38% | 1.29% | 10.2% |
| 20 | -0.32 | 0.60 | -0.53% | 1.25% | 9.9% |
| 40 | -0.20 | 0.53 | -0.38% | 1.11% | 8.8% |
| 60 | -0.14 | 0.47 | -0.28% | 1.00% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.06 | 0.02 | 0.05 | 0.11 | 0.05 | 0.11 | 0.06 | 0.03 | 0.01 | -0.03 | -0.08 | -0.09 | -0.12 | -0.13 | -0.11 | -0.13 | -0.13 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.43 | 0.67 | 2.43 | 0.67 | 2.24 | 0.84 |
| 2013 | 0.41 | 4.15 | 2.31 | 4.15 | 2.31 | 3.62 | 2.16 |
| 2014 | -0.16 | 0.80 | -1.14 | 0.80 | -1.14 | 0.65 | -0.89 |
| 2015 | -0.06 | 0.01 | -1.50 | 0.01 | -1.50 | -0.41 | -1.62 |
| 2016 | 0.39 | 0.20 | -1.25 | 0.20 | -1.25 | 0.58 | -0.62 |
| 2017 | -0.11 | 0.81 | -0.96 | 0.81 | -0.96 | 0.80 | -0.63 |
| 2018 | 0.06 | 0.01 | -1.56 | 0.01 | -1.56 | 0.34 | -0.89 |
| 2019 | -0.38 | 0.78 | -0.95 | 0.78 | -0.95 | 0.90 | -0.44 |
| 2020 | 0.10 | 2.27 | 1.34 | 2.27 | 1.34 | 2.31 | 1.57 |
| 2021 | 0.55 | 1.61 | 0.05 | 1.61 | 0.05 | 0.99 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: 67% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.65% against 1.64%).
- Against the market: long side 0.98% a year (Sharpe 0.32), short side 0.68% (Sharpe 0.21; positive = its names lagged the market); long share 59%. Raw: long 8.84%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.99% | 1.21 | 0.32 |
| mid | 13% | 0.22% | 0.26 | 0.30 |
| high | 26% | 0.43% | 0.55 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.103% | 6.3% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.077% | 4.7% | 1865 |
| IHP@2004-01-02 | DIN | -0.074% | -4.5% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.068% | -4.2% | 2517 |
| GES@2004-01-02 | GES | 0.065% | 4.0% | 2517 |
| CODI@2006-05-11 | CODI | 0.065% | 3.9% | 2411 |
| SSW@2005-08-09 | ATCO | 0.063% | 3.8% | 2517 |
| PER@2011-08-11 | PER | 0.061% | 3.7% | 796 |
| SEMG@2010-11-11 |  | -0.060% | -3.7% | 2013 |
| SFL@2004-06-17 | SFL | 0.060% | 3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00397 | 85.2% | 0.3381% | 2.1% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00415 | -58.4% | -0.2424% | -1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00271 | 83.0% | -0.2248% | -1.4% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00467 | -44.2% | -0.2065% | -1.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00320 | -59.5% | 0.1907% | 1.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00348 | -53.9% | -0.1876% | -1.1% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00346 | 50.4% | 0.1746% | 1.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00345 | -50.5% | -0.1739% | -1.1% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | 0.00500 | -34.4% | -0.1721% | -1.1% |  |
| 2020-03-19 | TRGP@2010-12-07 | TRGP | 0.00480 | 35.1% | 0.1686% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.05 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **58,774**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
