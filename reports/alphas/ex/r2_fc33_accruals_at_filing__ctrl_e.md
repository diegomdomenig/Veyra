# r2_fc33_accruals_at_filing__ctrl_e

Control on the main's book: the same quarter's eps_sue (plain earnings drift from the 10-Q), held 20 sessions.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 23% / -5% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.90 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.46 |
| residual Sharpe after momentum and reversal | 0.26 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.48 |
| rank IC x 100 | 0.31 | 0.35 |
| IC t-stat | 5.03 | 4.92 |
| P&L t-stat, gross, unsmoothed | 1.14 | 1.42 |
| Sharpe, gross, best-net half-life | 0.01 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.26** | 0.25 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.37 | 0.26 | 0.25 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | -0.03 | 0.03 | -0.02 | -0.05 | 0.59 | -0.03 | 0.19 | 0.21 | -0.23 | -0.25 | 0.02 | -0.12 | 0.31 | 0.49 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.37 | -2.68% | 3.54% | 28.1% |
| 2 | -0.56 | 0.30 | -1.53% | 2.09% | 16.6% |
| 5 | -0.53 | 0.22 | -1.09% | 1.30% | 10.3% |
| 10 | -0.49 | 0.11 | -0.87% | 0.81% | 6.4% |
| 20 | -0.44 | 0.00 | -0.78% | 0.54% | 4.3% |
| 40 | -0.37 | -0.00 | -0.68% | 0.42% | 3.4% |
| 60 | -0.33 | 0.01 | -0.62% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.27 | 0.27 | 0.24 | 0.21 | 0.22 | 0.19 | 0.15 | 0.18 | 0.17 | 0.18 | 0.15 | 0.17 | 0.19 | 0.16 | 0.17 | 0.20 | 0.19 | 0.19 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.25 | -0.57 | 1.25 | -0.57 | 1.07 | 0.68 |
| 2013 | 0.06 | -1.46 | -2.90 | -1.46 | -2.90 | -1.89 | -2.48 |
| 2014 | 0.40 | -0.12 | -1.88 | -0.12 | -1.88 | 0.41 | -0.19 |
| 2015 | 0.83 | 1.82 | 0.31 | 1.82 | 0.31 | 1.33 | 0.98 |
| 2016 | 0.35 | 1.07 | -0.47 | 1.07 | -0.47 | -1.28 | -1.64 |
| 2017 | 0.66 | 1.56 | 0.14 | 1.56 | 0.14 | 0.62 | 0.22 |
| 2018 | 0.15 | -0.66 | -2.19 | -0.66 | -2.19 | -0.49 | -0.92 |
| 2019 | -0.00 | -0.88 | -2.16 | -0.88 | -2.16 | -1.66 | -2.09 |
| 2020 | -0.14 | -0.14 | -0.93 | -0.14 | -0.93 | -0.45 | -0.66 |
| 2021 | 0.46 | 1.97 | 0.81 | 1.97 | 0.81 | 1.80 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -13% of the gross P&L (23% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.13% against 1.09%).
- Against the market: long side 0.39% a year (Sharpe 0.15), short side 0.67% (Sharpe 0.25; positive = its names lagged the market); long share 37%. Raw: long 7.39%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.32% | 0.17 | 0.27 |
| mid | 10% | 0.11% | 0.06 | 0.30 |
| high | 61% | 0.67% | 0.37 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.185% | -16.9% | 711 |
| JCP@2004-01-02 | JCP | 0.179% | 16.4% | 406 |
| SFIX@2017-11-17 | SFIX | -0.175% | -16.0% | 171 |
| PVH@2004-01-02 | PVH | -0.134% | -12.3% | 735 |
| GCO@2004-01-02 | GCO | 0.134% | 12.3% | 714 |
| FRED@2004-01-02 | FRED | 0.132% | 12.0% | 252 |
| GWRE@2012-01-25 | GWRE | -0.122% | -11.1% | 611 |
| SHLM@2004-01-02 | SHLM | 0.118% | 10.8% | 378 |
| RAD@2004-01-02 | RAD | 0.117% | 10.7% | 334 |
| PIR@2004-01-02 | PIR | -0.116% | -10.6% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.07059 | -19.2% | -1.3587% | -12.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04041 | 27.8% | -1.1226% | -10.3% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.02218 | -26.4% | -0.5849% | -5.4% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.02472 | -22.8% | 0.5639% | 5.2% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02035 | 27.1% | 0.5525% | 5.1% |  |
| 2016-01-26 | GBX@2004-01-02 | GBX | 0.06706 | 7.7% | 0.5154% | 4.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00689 | 72.9% | -0.5023% | -4.6% |  |
| 2020-04-22 | LTD@2004-01-02 | LB | -0.03225 | -15.5% | 0.5001% | 4.6% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.01739 | 28.6% | -0.4975% | -4.6% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.02173 | -22.4% | 0.4867% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.35 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **81,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
