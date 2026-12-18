# r2_pm64_dividend_month_premium__hiyld_exitpre

Top-third yield payers, out the day before the predicted ex-date (2-20 ahead).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 23% / 14% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.77 |
| residual Sharpe after momentum and reversal | 0.88 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.81 |
| rank IC x 100 | 0.16 | 0.10 |
| IC t-stat | 1.54 | 1.05 |
| P&L t-stat, gross, unsmoothed | 2.78 | 2.42 |
| Sharpe, gross, best-net half-life | 0.30 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.88** | 0.07 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.93 | 0.88 | 0.07 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.19 | 0.02 | -0.04 | 0.08 | 0.57 | -0.09 | 0.38 | 0.08 | -0.53 | -0.35 | -0.26 | -0.28 | 0.35 | 0.55 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.93 | -0.81% | 1.78% | 14.1% |
| 2 | -0.40 | 0.82 | -0.55% | 1.41% | 11.2% |
| 5 | -0.56 | 0.56 | -0.79% | 1.34% | 10.7% |
| 10 | -0.69 | 0.32 | -1.05% | 1.29% | 10.3% |
| 20 | -0.61 | 0.21 | -1.05% | 1.16% | 9.2% |
| 40 | -0.31 | 0.28 | -0.63% | 0.94% | 7.5% |
| 60 | -0.19 | 0.30 | -0.40% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.06 | 0.05 | 0.09 | 0.06 | 0.09 | 0.04 | 0.12 | 0.05 | 0.01 | -0.01 | -0.08 | -0.04 | -0.01 | -0.05 | -0.00 | -0.08 | -0.06 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 3.90 | 2.05 | 3.90 | 2.05 | 0.51 | -0.22 |
| 2013 | 0.30 | 2.80 | 0.89 | 2.80 | 0.89 | 0.84 | 0.12 |
| 2014 | -0.06 | 0.91 | -1.03 | 0.91 | -1.03 | -0.45 | -1.27 |
| 2015 | -0.19 | -0.87 | -2.45 | -0.87 | -2.45 | 0.80 | 0.27 |
| 2016 | -0.09 | -0.97 | -2.53 | -0.97 | -2.53 | -1.91 | -2.43 |
| 2017 | 0.25 | -0.17 | -1.98 | -0.17 | -1.98 | 1.51 | 0.91 |
| 2018 | 0.17 | -0.41 | -1.95 | -0.41 | -1.95 | 1.05 | 0.47 |
| 2019 | -0.36 | 0.84 | -0.76 | 0.84 | -0.76 | 0.63 | 0.12 |
| 2020 | 0.44 | 2.30 | 1.30 | 2.30 | 1.30 | 0.59 | 0.30 |
| 2021 | 0.63 | 1.08 | -0.49 | 1.08 | -0.49 | -0.29 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 71% of the gross P&L (23% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.26% against 1.22%).
- Against the market: long side 0.78% a year (Sharpe 0.26), short side 0.46% (Sharpe 0.15; positive = its names lagged the market); long share 63%. Raw: long 8.64%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.61% | 0.72 | 0.32 |
| mid | 6% | 0.07% | 0.08 | 0.30 |
| high | 44% | 0.54% | 0.69 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CODI@2006-05-11 | CODI | 0.101% | 8.3% | 2411 |
| IHP@2004-01-02 | DIN | -0.092% | -7.5% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.085% | 7.0% | 2517 |
| SSW@2005-08-09 | ATCO | 0.080% | 6.5% | 2517 |
| CVI@2007-10-23 | CVI | -0.078% | -6.4% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.076% | 6.2% | 1865 |
| SFL@2004-06-17 | SFL | 0.075% | 6.1% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.073% | -6.0% | 2517 |
| GES@2004-01-02 | GES | 0.059% | 4.8% | 2517 |
| IBOC@2004-01-02 | IBOC | -0.058% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00484 | 85.2% | 0.4124% | 3.4% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00520 | -58.4% | -0.3040% | -2.5% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00598 | -44.2% | -0.2645% | -2.2% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00528 | 48.1% | 0.2544% | 2.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00411 | -50.5% | -0.2074% | -1.7% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | 0.00630 | -32.8% | -0.2067% | -1.7% |  |
| 2020-03-18 | XHR@2015-02-04 | XHR | 0.00580 | -33.9% | -0.1966% | -1.6% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.00489 | -39.9% | -0.1951% | -1.6% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | 0.00491 | 38.6% | 0.1894% | 1.5% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00315 | -57.0% | -0.1793% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.12 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **58,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
