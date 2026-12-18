# r2_pm64_dividend_month_premium__hiyld_w30_k4

Top-third yield payers, 4-30 sessions before the predicted ex-date (doubt clause on the 30-session window).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.15 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.26 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 23% / 12% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0059 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.11 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.08 | 0.99 |
| residual Sharpe after momentum and reversal | 1.15 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.15 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 1.87 | 2.40 |
| P&L t-stat, gross, unsmoothed | 3.38 | 3.00 |
| Sharpe, gross, best-net half-life | 1.22 | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.22 | **1.15** | 0.06 | 0.01 | 0.04 |
| unsmoothed (h0) | 1.08 | 1.00 | 0.05 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.05 | -0.04 | 0.02 | -0.02 | 0.18 | -0.02 | 0.08 | 0.03 | -0.07 | -0.11 | -0.01 | -0.09 | 0.07 | 0.05 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 1.08 | -0.58% | 1.71% | 13.6% |
| 2 | 0.02 | 1.22 | 0.03% | 1.33% | 10.5% |
| 5 | -0.00 | 1.10 | -0.01% | 1.28% | 10.1% |
| 10 | -0.17 | 0.89 | -0.25% | 1.31% | 10.4% |
| 20 | -0.23 | 0.70 | -0.38% | 1.27% | 10.0% |
| 40 | -0.12 | 0.60 | -0.23% | 1.13% | 8.9% |
| 60 | -0.07 | 0.54 | -0.14% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.08 | 0.07 | 0.05 | 0.11 | 0.02 | 0.06 | 0.06 | 0.05 | 0.05 | -0.00 | -0.04 | -0.05 | -0.09 | -0.10 | -0.06 | -0.14 | -0.08 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.41 | 0.96 | 2.15 | 0.33 | 2.41 | 0.96 |
| 2013 | 0.47 | 3.67 | 2.23 | 3.67 | 1.86 | 3.67 | 2.23 |
| 2014 | 0.12 | 0.99 | -0.50 | 1.66 | -0.22 | 0.99 | -0.50 |
| 2015 | 0.02 | -0.25 | -1.44 | 0.37 | -1.14 | -0.25 | -1.44 |
| 2016 | 0.49 | 0.59 | -0.66 | 0.34 | -1.20 | 0.59 | -0.66 |
| 2017 | -0.06 | 0.28 | -1.11 | -0.24 | -2.01 | 0.28 | -1.11 |
| 2018 | 0.21 | -0.06 | -1.29 | -0.47 | -2.03 | -0.06 | -1.29 |
| 2019 | -0.42 | 0.61 | -0.73 | 0.08 | -1.64 | 0.61 | -0.73 |
| 2020 | 0.07 | 2.41 | 1.65 | 1.85 | 0.88 | 2.41 | 1.65 |
| 2021 | 0.70 | 1.53 | 0.32 | 1.75 | 0.06 | 1.53 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.22

- Top 1% of name-days: 59% of the gross P&L (23% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.63% against 1.61%).
- Against the market: long side 1.01% a year (Sharpe 0.34), short side 0.61% (Sharpe 0.19; positive = its names lagged the market); long share 63%. Raw: long 8.88%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.89% | 1.06 | 0.32 |
| mid | 18% | 0.28% | 0.32 | 0.30 |
| high | 27% | 0.43% | 0.55 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.109% | 6.8% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.086% | 5.4% | 1865 |
| PLCE@2004-01-02 | PLCE | -0.074% | -4.6% | 2517 |
| CODI@2006-05-11 | CODI | 0.074% | 4.6% | 2411 |
| GES@2004-01-02 | GES | 0.071% | 4.4% | 2517 |
| SEMG@2010-11-11 |  | -0.067% | -4.1% | 2013 |
| IBOC@2004-01-02 | IBOC | -0.067% | -4.1% | 2517 |
| SSW@2005-08-09 | ATCO | 0.063% | 3.9% | 2517 |
| IHP@2004-01-02 | DIN | -0.062% | -3.9% | 2517 |
| CHKR@2011-11-11 | CHKR | 0.059% | 3.6% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00465 | 85.2% | 0.3959% | 2.5% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00466 | -58.4% | -0.2721% | -1.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00284 | 83.0% | -0.2358% | -1.5% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00506 | -44.2% | -0.2236% | -1.4% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00397 | 48.1% | 0.1913% | 1.2% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00476 | 38.6% | 0.1837% | 1.1% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00548 | -32.8% | -0.1797% | -1.1% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00505 | -33.9% | -0.1712% | -1.1% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00286 | -59.5% | 0.1701% | 1.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00222 | 75.0% | -0.1667% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.08

- Top 1% of name-days: 78% of the gross P&L (22% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.40% against 1.39%).
- Against the market: long side 0.88% a year (Sharpe 0.29), short side 0.53% (Sharpe 0.17; positive = its names lagged the market); long share 62%. Raw: long 8.74%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.79% | 0.96 | 0.32 |
| mid | 25% | 0.34% | 0.40 | 0.30 |
| high | 18% | 0.26% | 0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.081% | 5.8% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.080% | -5.8% | 2517 |
| CY@2004-01-02 |  | 0.070% | 5.1% | 2096 |
| CNSL@2005-07-22 | CNSL | 0.069% | 5.0% | 1865 |
| IHP@2004-01-02 | DIN | -0.067% | -4.8% | 2517 |
| SEMG@2010-11-11 |  | -0.065% | -4.7% | 2013 |
| GES@2004-01-02 | GES | 0.065% | 4.7% | 2517 |
| CHKR@2011-11-11 | CHKR | 0.064% | 4.6% | 669 |
| SSW@2005-08-09 | ATCO | 0.063% | 4.6% | 2517 |
| SFL@2004-06-17 | SFL | 0.061% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00433 | 85.2% | 0.3686% | 2.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00428 | -58.4% | -0.2501% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00255 | 83.0% | -0.2112% | -1.5% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00474 | -44.2% | -0.2096% | -1.5% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00375 | -53.9% | -0.2019% | -1.5% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00379 | 50.4% | 0.1911% | 1.4% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00465 | 38.6% | 0.1793% | 1.3% |  |
| 2014-09-26 | JNS@2004-01-02 | JNS | 0.00408 | 43.0% | 0.1754% | 1.3% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | 0.00507 | -34.4% | -0.1745% | -1.3% |  |
| 2020-03-19 | TRGP@2010-12-07 | TRGP | 0.00487 | 35.1% | 0.1709% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **59,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
