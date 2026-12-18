# r2_pm64_dividend_month_premium__ctrl_yield

Control: annualised dividend yield level of the regular payers (non-payers 0).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.28 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -119% / 15% / -28% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / -0.51% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.27 | -0.04 |
| residual Sharpe after momentum and reversal | 0.01 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | 0.01 |
| rank IC x 100 | -0.05 | 0.48 |
| IC t-stat | -0.52 | 3.10 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.12 |
| Sharpe, gross, best-net half-life | -0.27 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.82 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.27 | **0.01** | -0.43 | -0.01 | 0.50 |
| unsmoothed (h0) | -0.27 | 0.01 | -0.43 | -0.01 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.16 | -0.30 | -0.06 | 0.07 | -0.12 | -0.62 | 0.02 | -0.48 | -0.04 | 0.71 | 0.44 | 0.42 | 0.37 | -0.41 | 0.82 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.27 | -1.32% | 0.34% | 2.7% |
| 2 | -0.48 | -0.29 | -1.32% | 0.28% | 2.2% |
| 5 | -0.49 | -0.30 | -1.34% | 0.26% | 2.1% |
| 10 | -0.51 | -0.32 | -1.37% | 0.25% | 2.0% |
| 20 | -0.54 | -0.35 | -1.44% | 0.25% | 1.9% |
| 40 | -0.58 | -0.39 | -1.51% | 0.24% | 1.9% |
| 60 | -0.61 | -0.41 | -1.55% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -0.30 | -0.72 | -0.30 | -0.72 | -0.30 | -0.72 |
| 2013 | -0.03 | -0.45 | -0.87 | -0.45 | -0.87 | -0.45 | -0.87 |
| 2014 | 0.46 | -0.11 | -0.52 | -0.11 | -0.52 | -0.11 | -0.52 |
| 2015 | -0.12 | -1.02 | -1.26 | -1.02 | -1.26 | -1.02 | -1.26 |
| 2016 | 1.05 | 2.33 | 2.11 | 2.33 | 2.11 | 2.33 | 2.11 |
| 2017 | -0.35 | -1.33 | -1.58 | -1.33 | -1.58 | -1.33 | -1.58 |
| 2018 | -0.26 | -0.33 | -0.59 | -0.33 | -0.59 | -0.33 | -0.59 |
| 2019 | -0.03 | -0.29 | -0.50 | -0.29 | -0.50 | -0.29 | -0.50 |
| 2020 | -0.98 | -1.27 | -1.40 | -1.27 | -1.40 | -1.27 | -1.40 |
| 2021 | -0.33 | 0.39 | 0.18 | 0.39 | 0.18 | 0.39 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.27

- Top 1% of name-days: -119% of the gross P&L (15% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.75% against -0.74%).
- Against the market: long side -0.25% a year (Sharpe -0.09), short side -0.51% (Sharpe -0.57; positive = its names lagged the market); long share 33%. Raw: long 7.62%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.11% | -0.11 | 0.34 |
| mid | 68% | -0.50% | -0.45 | 0.32 |
| high | 17% | -0.13% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTAI@2015-05-15 | FTAI | 0.058% | -7.9% | 442 |
| HEES@2006-01-31 | HEES | 0.057% | -7.8% | 2412 |
| IHP@2004-01-02 | DIN | 0.055% | -7.4% | 2517 |
| TUP@2004-01-02 | TUP | -0.054% | 7.3% | 2368 |
| PETS@2004-01-23 | PETS | 0.047% | -6.4% | 2517 |
| SABR@2014-04-17 | SABR | 0.046% | -6.3% | 1701 |
| NFLX@2004-01-02 | NFLX | -0.046% | 6.3% | 2517 |
| OLN@2004-01-02 | OLN | 0.046% | -6.2% | 2517 |
| SIVB@2004-01-02 | SIVB | -0.045% | 6.1% | 2517 |
| MDC@2004-01-02 | MDC | 0.045% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00326 | 62.4% | 0.2035% | -2.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00217 | 83.0% | 0.1797% | -2.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00297 | -59.5% | -0.1769% | 2.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00187 | 85.2% | 0.1596% | -2.2% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00213 | 73.1% | 0.1555% | -2.1% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00256 | 60.5% | 0.1551% | -2.1% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | 0.00253 | 58.4% | 0.1478% | -2.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00249 | -58.4% | -0.1452% | 2.0% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00271 | 53.2% | 0.1444% | -2.0% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00230 | -57.0% | -0.1311% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.05 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **58,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
