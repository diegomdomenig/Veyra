# r2_pm64_dividend_month_premium__hiyld_w30_yld

Top-third yield payers, window 1-30 sessions, scaled by the yield.

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 23% / 19% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.16 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.32 | 1.23 |
| residual Sharpe after momentum and reversal | 1.24 | 1.24 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.26 |
| rank IC x 100 | 0.24 | 0.19 |
| IC t-stat | 2.41 | 2.00 |
| P&L t-stat, gross, unsmoothed | 4.16 | 3.79 |
| Sharpe, gross, best-net half-life | 1.24 | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.32 | **1.24** | 0.06 | 0.01 | 0.04 |
| unsmoothed (h0) | 1.32 | 1.24 | 0.06 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.06 | -0.02 | 0.00 | 0.00 | 0.21 | -0.02 | 0.08 | 0.04 | -0.07 | -0.11 | -0.01 | -0.08 | 0.08 | 0.06 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 1.32 | -0.20% | 1.68% | 13.3% |
| 2 | 0.08 | 1.24 | 0.11% | 1.30% | 10.3% |
| 5 | -0.02 | 1.04 | -0.02% | 1.25% | 9.9% |
| 10 | -0.20 | 0.79 | -0.31% | 1.27% | 10.1% |
| 20 | -0.28 | 0.58 | -0.48% | 1.21% | 9.6% |
| 40 | -0.19 | 0.47 | -0.38% | 1.03% | 8.2% |
| 60 | -0.15 | 0.40 | -0.32% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.21 | 0.17 | 0.16 | 0.18 | 0.23 | 0.16 | 0.21 | 0.17 | 0.14 | 0.10 | 0.06 | 0.02 | 0.03 | -0.02 | -0.05 | -0.04 | -0.07 | -0.06 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 2.24 | 0.51 | 2.24 | 0.51 | 2.04 | 0.67 |
| 2013 | 0.55 | 4.11 | 2.34 | 4.11 | 2.34 | 3.55 | 2.14 |
| 2014 | 0.06 | 1.26 | -0.64 | 1.26 | -0.64 | 1.00 | -0.50 |
| 2015 | 0.09 | 0.05 | -1.43 | 0.05 | -1.43 | -0.37 | -1.54 |
| 2016 | 0.53 | -0.05 | -1.45 | -0.05 | -1.45 | 0.27 | -0.88 |
| 2017 | 0.17 | 0.85 | -0.88 | 0.85 | -0.88 | 0.87 | -0.53 |
| 2018 | 0.11 | 0.09 | -1.44 | 0.09 | -1.44 | 0.48 | -0.71 |
| 2019 | -0.35 | 0.64 | -1.07 | 0.64 | -1.07 | 0.79 | -0.53 |
| 2020 | 0.23 | 2.51 | 1.59 | 2.51 | 1.59 | 2.58 | 1.85 |
| 2021 | 0.71 | 1.67 | 0.16 | 1.67 | 0.16 | 1.06 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.32

- Top 1% of name-days: 54% of the gross P&L (23% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 1.75% against 1.73%).
- Against the market: long side 1.01% a year (Sharpe 0.33), short side 0.74% (Sharpe 0.23; positive = its names lagged the market); long share 58%. Raw: long 8.87%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.00% | 1.17 | 0.32 |
| mid | 15% | 0.25% | 0.29 | 0.30 |
| high | 28% | 0.48% | 0.61 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.105% | 6.1% | 2517 |
| CNSL@2005-07-22 | CNSL | 0.080% | 4.6% | 1865 |
| SEMG@2010-11-11 |  | -0.072% | -4.2% | 2013 |
| SSW@2005-08-09 | ATCO | 0.071% | 4.1% | 2517 |
| GES@2004-01-02 | GES | 0.070% | 4.1% | 2517 |
| CODI@2006-05-11 | CODI | 0.070% | 4.1% | 2411 |
| IHP@2004-01-02 | DIN | -0.070% | -4.1% | 2517 |
| PLCE@2004-01-02 | PLCE | -0.068% | -3.9% | 2517 |
| SFL@2004-06-17 | SFL | 0.067% | 3.9% | 2517 |
| PER@2011-08-11 | PER | 0.067% | 3.9% | 796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00397 | 85.2% | 0.3383% | 2.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00426 | -58.4% | -0.2488% | -1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00280 | 83.0% | -0.2326% | -1.3% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.00468 | -44.2% | -0.2068% | -1.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00332 | -59.5% | 0.1978% | 1.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.00370 | -50.5% | -0.1868% | -1.1% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00364 | 50.4% | 0.1836% | 1.1% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | 0.00330 | 53.2% | 0.1758% | 1.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00234 | 75.0% | -0.1751% | -1.0% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | 0.00501 | -34.4% | -0.1723% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **59,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
