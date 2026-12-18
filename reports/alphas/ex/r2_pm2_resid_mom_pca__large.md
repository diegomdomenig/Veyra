# r2_pm2_resid_mom_pca__large

Main, only the more liquid half of the universe.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.07 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.42 | 0.05 |
| residual Sharpe after momentum and reversal | 0.19 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.06 |
| rank IC x 100 | 0.54 | 0.46 |
| IC t-stat | 4.61 | 3.28 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.16 |
| Sharpe, gross, best-net half-life | 0.39 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.04 |
| best-net half-life | 10 | 40 |
| style R² | 0.81 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.19** | 0.80 | 0.00 | 0.82 |
| unsmoothed (h0) | 0.42 | 0.19 | 0.80 | 0.00 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.22 | -0.01 | -0.04 | -0.01 | 0.87 | -0.04 | 0.35 | 0.16 | -0.33 | -0.33 | -0.28 | -0.28 | 0.30 | 0.81 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.42 | 0.20% | 1.26% | 10.0% |
| 2 | 0.19 | 0.41 | 0.76% | 0.62% | 4.9% |
| 5 | 0.22 | 0.40 | 0.87% | 0.46% | 3.7% |
| 10 | 0.23 | 0.39 | 0.89% | 0.38% | 3.0% |
| 20 | 0.23 | 0.38 | 0.87% | 0.33% | 2.6% |
| 40 | 0.22 | 0.37 | 0.84% | 0.30% | 2.4% |
| 60 | 0.22 | 0.36 | 0.82% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.52 | 0.51 | 0.48 | 0.48 | 0.49 | 0.49 | 0.49 | 0.48 | 0.47 | 0.49 | 0.48 | 0.48 | 0.47 | 0.46 | 0.48 | 0.47 | 0.47 | 0.46 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.44 | 0.02 | 0.44 | 0.02 | 0.39 | 0.22 |
| 2013 | 0.46 | 0.85 | 0.26 | 0.85 | 0.26 | 0.67 | 0.43 |
| 2014 | 0.37 | 0.45 | -0.11 | 0.45 | -0.11 | 0.14 | -0.09 |
| 2015 | 1.29 | 1.51 | 1.13 | 1.51 | 1.13 | 1.52 | 1.36 |
| 2016 | -0.09 | -0.81 | -1.21 | -0.81 | -1.21 | -0.83 | -1.01 |
| 2017 | 0.75 | 1.29 | 0.82 | 1.29 | 0.82 | 1.17 | 0.98 |
| 2018 | 0.68 | 0.55 | 0.17 | 0.55 | 0.17 | 0.42 | 0.25 |
| 2019 | 0.03 | -0.55 | -0.92 | -0.55 | -0.92 | -0.59 | -0.74 |
| 2020 | 0.74 | -0.01 | -0.24 | -0.01 | -0.24 | 0.13 | 0.02 |
| 2021 | 0.65 | 1.20 | 0.83 | 1.20 | 0.83 | 1.23 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -53% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.59% against 1.71%).
- Against the market: long side 0.92% a year (Sharpe 0.30), short side 0.80% (Sharpe 0.35; positive = its names lagged the market); long share 54%. Raw: long 8.78%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 37% | 0.63% | 0.39 | 0.33 |
| high | 63% | 1.08% | 0.37 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.088% | 5.2% | 1119 |
| NVDA@2004-01-02 | NVDA | 0.074% | 4.3% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.063% | 3.7% | 1251 |
| LL@2007-11-09 | LL | 0.056% | 3.3% | 1027 |
| ENPH@2012-03-30 | ENPH | 0.055% | 3.2% | 653 |
| EXXI@2007-08-01 | EXXI | 0.054% | 3.1% | 733 |
| TSLA@2010-06-29 | TSLA | 0.053% | 3.1% | 2490 |
| PENN@2004-01-02 | PENN | 0.053% | 3.1% | 1543 |
| AR@2013-10-10 | AR | 0.053% | 3.1% | 1290 |
| STNE@2018-10-25 | STNE | 0.051% | 3.0% | 390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00331 | 140.1% | 0.4637% | 2.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00346 | 97.6% | -0.3379% | -2.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00403 | 70.5% | 0.2842% | 1.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00383 | 72.9% | 0.2791% | 1.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00391 | 69.2% | 0.2703% | 1.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00283 | 76.2% | -0.2152% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2141% | 1.3% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00337 | 63.2% | 0.2130% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1825% | -1.1% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00341 | 53.2% | -0.1814% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.55 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **9,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
