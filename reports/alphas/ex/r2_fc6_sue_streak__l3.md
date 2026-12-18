# r2_fc6_sue_streak__l3

Diagnostic: the SUE control where the run is 3 or longer (names outside at 0); the catalogue predicts the drift is here.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -139% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 5.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0079 / 6.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.17 |
| residual Sharpe after momentum and reversal | 0.22 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.24 |
| rank IC x 100 | 0.42 | 0.49 |
| IC t-stat | 5.97 | 5.60 |
| P&L t-stat, gross, unsmoothed | 1.45 | 0.55 |
| Sharpe, gross, best-net half-life | 0.22 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.22** | 0.33 | 0.02 | 0.39 |
| unsmoothed (h0) | 0.43 | 0.22 | 0.33 | 0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | -0.03 | 0.04 | -0.01 | -0.02 | 0.48 | -0.05 | 0.26 | 0.15 | -0.18 | -0.23 | 0.08 | -0.16 | 0.30 | 0.38 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.43 | -0.21% | 1.01% | 8.0% |
| 2 | -0.07 | 0.32 | -0.18% | 0.68% | 5.4% |
| 5 | -0.10 | 0.24 | -0.22% | 0.54% | 4.3% |
| 10 | -0.13 | 0.18 | -0.30% | 0.45% | 3.6% |
| 20 | -0.15 | 0.14 | -0.33% | 0.38% | 3.0% |
| 40 | -0.13 | 0.15 | -0.26% | 0.33% | 2.6% |
| 60 | -0.06 | 0.22 | -0.12% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.39 | 0.39 | 0.37 | 0.37 | 0.36 | 0.34 | 0.34 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.29 | 0.30 | 0.28 | 0.28 | 0.29 | 0.29 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.20 | -0.46 | 0.20 | -0.46 | -0.02 | -0.33 |
| 2013 | 0.23 | -0.60 | -1.41 | -0.60 | -1.41 | -1.12 | -1.50 |
| 2014 | 0.35 | 0.84 | -0.03 | 0.84 | -0.03 | 0.95 | 0.54 |
| 2015 | 0.92 | 1.33 | 0.80 | 1.33 | 0.80 | 1.86 | 1.56 |
| 2016 | 0.30 | 0.06 | -0.48 | 0.06 | -0.48 | -0.68 | -0.95 |
| 2017 | 0.80 | 1.73 | 1.11 | 1.73 | 1.11 | -0.39 | -0.69 |
| 2018 | 0.50 | 1.53 | 0.85 | 1.53 | 0.85 | 0.37 | 0.06 |
| 2019 | -0.04 | -1.14 | -1.74 | -1.14 | -1.74 | -0.81 | -1.11 |
| 2020 | 0.06 | -1.07 | -1.36 | -1.07 | -1.36 | -0.49 | -0.72 |
| 2021 | 0.72 | 2.93 | 2.43 | 2.93 | 2.43 | 2.26 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -139% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.14% against 1.05%).
- Against the market: long side 1.58% a year (Sharpe 0.94), short side -0.54% (Sharpe -0.36; positive = its names lagged the market); long share 152%. Raw: long 9.45%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.32% | 0.25 | 0.30 |
| mid | 57% | 0.59% | 0.47 | 0.34 |
| high | 12% | 0.13% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.104% | -10.0% | 906 |
| NVAX@2004-01-02 | NVAX | -0.076% | -7.3% | 396 |
| AA@2016-11-01 | AA | 0.070% | 6.7% | 532 |
| FLXN@2014-02-12 | FLXN | 0.060% | 5.7% | 773 |
| PAYC@2014-04-15 | PAYC | 0.059% | 5.7% | 1345 |
| PANW@2012-07-20 | PANW | -0.059% | -5.6% | 1270 |
| OSTK@2004-01-02 | OSTK | 0.058% | 5.6% | 1128 |
| WTW@2004-01-02 | WW | 0.056% | 5.4% | 1204 |
| TDSC@2004-01-02 | DDD | 0.053% | 5.1% | 1011 |
| VREX@2017-01-30 | VREX | -0.053% | -5.1% | 438 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00258 | 112.2% | -0.2897% | -2.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00248 | 108.0% | -0.2679% | -2.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00344 | 71.9% | -0.2476% | -2.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00349 | 68.7% | 0.2398% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00154 | 151.2% | -0.2336% | -2.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00388 | 59.3% | 0.2303% | 2.2% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00319 | -69.6% | 0.2222% | 2.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00365 | 58.7% | 0.2138% | 2.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00252 | -81.2% | -0.2048% | -2.0% | yes |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00848 | 23.8% | 0.2023% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.48 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **47,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
