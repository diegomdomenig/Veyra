# r2_pr17_predicted_jump_premium__vol

As the main one on volume-only events (dv > 3 x its 63-session median).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 251% / 18% / 43% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.53 |
| residual Sharpe after momentum and reversal | 0.60 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.45 |
| rank IC x 100 | 0.24 | -0.10 |
| IC t-stat | 1.66 | -0.84 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.51 |
| Sharpe, gross, best-net half-life | 0.14 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.60** | 0.19 | -0.04 | 0.17 |
| unsmoothed (h0) | 0.64 | 0.60 | 0.19 | -0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.15 | 0.39 | -0.07 | -0.01 | 0.26 | 0.64 | 0.03 | 0.39 | -0.06 | -0.34 | -0.42 | -0.41 | -0.39 | 0.37 | 0.65 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | 0.64 | -2.41% | 3.51% | 27.8% |
| 2 | -0.65 | 0.55 | -1.41% | 2.35% | 18.7% |
| 5 | -0.56 | 0.35 | -1.24% | 1.76% | 14.0% |
| 10 | -0.54 | 0.17 | -1.22% | 1.36% | 10.8% |
| 20 | -0.40 | 0.11 | -0.96% | 0.99% | 7.8% |
| 40 | -0.25 | 0.12 | -0.64% | 0.70% | 5.5% |
| 60 | -0.18 | 0.14 | -0.47% | 0.59% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.16 | 0.16 | 0.21 | 0.15 | 0.15 | 0.05 | 0.06 | 0.01 | -0.04 | -0.02 | 0.06 | 0.10 | 0.14 | 0.21 | 0.27 | 0.20 | 0.19 | 0.19 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.69 | -1.65 | 0.69 | -1.65 | 0.12 | -0.34 |
| 2013 | 0.37 | 2.43 | -0.31 | 2.43 | -0.31 | 0.15 | -0.42 |
| 2014 | 0.71 | 0.82 | -2.00 | 0.82 | -2.00 | 0.69 | 0.15 |
| 2015 | 0.53 | 1.58 | -0.40 | 1.58 | -0.40 | 0.32 | -0.01 |
| 2016 | 0.14 | 1.61 | -0.47 | 1.61 | -0.47 | -1.23 | -1.57 |
| 2017 | 0.29 | 1.37 | -0.47 | 1.37 | -0.47 | 1.28 | 0.85 |
| 2018 | -0.08 | 0.78 | -1.39 | 0.78 | -1.39 | 0.59 | 0.24 |
| 2019 | 0.11 | -0.73 | -2.74 | -0.73 | -2.74 | -0.84 | -1.19 |
| 2020 | -0.24 | 0.83 | -0.25 | 0.83 | -0.25 | 1.00 | 0.78 |
| 2021 | 0.52 | -1.28 | -2.64 | -1.28 | -2.64 | -0.49 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 251% of the gross P&L (18% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.24% against 1.35%).
- Against the market: long side 1.51% a year (Sharpe 0.66), short side -0.13% (Sharpe -0.12; positive = its names lagged the market); long share 110%. Raw: long 9.35%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.37% | -0.27 | 0.37 |
| mid | 57% | 0.76% | 0.63 | 0.34 |
| high | 71% | 0.96% | 0.83 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.111% | 8.2% | 2145 |
| NVAX@2004-01-02 | NVAX | 0.087% | 6.5% | 985 |
| STRP@2013-08-01 |  | 0.078% | 5.8% | 382 |
| GME@2004-01-02 | GME | 0.067% | 5.0% | 2285 |
| GIII@2004-01-02 | GIII | 0.066% | 4.9% | 2517 |
| SGH@2017-05-24 | SGH | 0.055% | 4.1% | 720 |
| OMER@2009-10-08 | OMER | 0.055% | 4.1% | 1559 |
| ZGNX@2010-11-23 | ZGNX | 0.055% | 4.1% | 1391 |
| NAV@2004-01-02 |  | 0.054% | 4.0% | 2411 |
| MGNX@2013-10-10 | MGNX | -0.051% | -3.8% | 1559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00422 | 151.2% | 0.6385% | 4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00360 | 172.2% | 0.6203% | 4.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00342 | 108.0% | 0.3691% | 2.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00388 | 72.9% | 0.2829% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00180 | 145.0% | 0.2610% | 1.9% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00409 | 58.7% | 0.2399% | 1.8% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.00547 | 40.7% | 0.2222% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00166 | 130.0% | 0.2157% | 1.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00228 | -89.9% | -0.2053% | -1.5% | yes |
| 2019-01-07 | SAGE@2014-07-18 | SAGE | 0.00474 | 42.7% | 0.2023% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.12 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **7,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
