# r2_nw1_nonews_reversal__small

Main, small half only (market-cap rank > 1,000 at the close of t-1).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.50 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.89 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 16% / -0% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -2.66 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 19.7% |
| cost-model cost a year | 11.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.74% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.67 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.26 |
| residual Sharpe after momentum and reversal | 0.50 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.71 |
| rank IC x 100 | -0.11 | -0.09 |
| IC t-stat | -1.35 | -0.92 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.85 |
| Sharpe, gross, best-net half-life | 0.58 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.53 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.84 | **0.50** | -0.13 | 0.72 | 0.60 |
| unsmoothed (h0) | 0.50 | 0.06 | 0.03 | 0.50 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.32 | 0.03 | -0.08 | 0.03 | 0.26 | -0.46 | -0.44 | -0.14 | -0.30 | 0.20 | 0.29 | 0.18 | 0.20 | -0.07 | 0.53 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.12 | 0.50 | -17.17% | 18.59% | 147.5% |
| 2 | -1.95 | 0.76 | -7.04% | 9.54% | 75.7% |
| 5 | -0.98 | 0.81 | -3.55% | 6.25% | 49.6% |
| 10 | -0.48 | 0.84 | -1.73% | 4.51% | 35.8% |
| 20 | -0.24 | 0.74 | -0.87% | 3.28% | 26.1% |
| 40 | -0.16 | 0.58 | -0.58% | 2.48% | 19.7% |
| 60 | -0.16 | 0.47 | -0.63% | 2.16% | 17.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | 0.06 | -0.13 | -0.23 | 0.03 | -0.03 | -0.03 | -0.20 | -0.05 | 0.02 | 0.07 | 0.06 | -0.04 | 0.03 | 0.02 | 0.06 | -0.01 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 2.43 | 0.32 | 2.35 | -6.47 | 2.62 | 1.61 |
| 2013 | -0.23 | 0.93 | -1.78 | 1.18 | -9.46 | 0.86 | -0.50 |
| 2014 | -0.66 | 0.15 | -1.35 | -1.64 | -9.21 | -0.17 | -0.92 |
| 2015 | 0.16 | 0.13 | -1.32 | 0.53 | -5.79 | -1.00 | -1.64 |
| 2016 | -0.13 | -0.06 | -1.78 | -0.11 | -6.36 | 0.65 | -0.33 |
| 2017 | 0.01 | 1.69 | -0.19 | 1.31 | -6.38 | 1.38 | 0.40 |
| 2018 | 0.26 | 0.52 | -1.35 | 2.65 | -4.68 | -0.16 | -1.06 |
| 2019 | -0.44 | 0.05 | -1.66 | -1.42 | -8.57 | 0.80 | -0.06 |
| 2020 | 0.23 | 1.59 | 0.93 | 0.84 | -2.06 | 1.04 | 0.63 |
| 2021 | -0.38 | 1.16 | 0.05 | 0.14 | -4.42 | 0.64 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.84

- Top 1% of name-days: 100% of the gross P&L (16% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 3.07% against 3.02%).
- Against the market: long side 1.95% a year (Sharpe 0.63), short side 1.08% (Sharpe 0.44; positive = its names lagged the market); long share 64%. Raw: long 9.82%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.16% | 0.50 | 0.64 |
| mid | 61% | 1.84% | 0.98 | 0.33 |
| high | 1% | 0.02% | 0.04 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.123% | -4.1% | 2014 |
| ALLK@2018-07-19 | ALLK | 0.083% | 2.8% | 610 |
| INSM@2004-01-02 | INSM | 0.083% | 2.8% | 2055 |
| MGNX@2013-10-10 | MGNX | 0.069% | 2.3% | 1742 |
| WVE@2015-11-11 | WVE | 0.063% | 2.1% | 632 |
| CWEI@2004-01-02 |  | -0.062% | -2.1% | 1340 |
| GPAC@2015-10-29 | PRPL | -0.060% | -2.0% | 441 |
| MXWL@2004-01-02 | MXWL | -0.059% | -2.0% | 901 |
| ARNA@2004-01-02 | ARNA | 0.056% | 1.8% | 1613 |
| ARVN@2018-09-27 | ARVN | -0.054% | -1.8% | 522 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00360 | 281.1% | -1.0122% | -3.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00704 | 110.5% | 0.7786% | 2.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00550 | -75.9% | 0.4172% | 1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00356 | 112.4% | -0.3999% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00190 | 193.5% | -0.3685% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00255 | 140.1% | 0.3568% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00358 | 95.1% | -0.3401% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00197 | 171.6% | 0.3385% | 1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00278 | 119.6% | 0.3325% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00222 | 130.4% | 0.2892% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 55% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.73% against 1.66%).
- Against the market: long side 1.39% a year (Sharpe 0.48), short side 0.28% (Sharpe 0.10; positive = its names lagged the market); long share 83%. Raw: long 9.27%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.95% | 0.41 | 0.67 |
| mid | 36% | 0.61% | 0.32 | 0.31 |
| high | 7% | 0.11% | 0.21 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.105% | -6.3% | 854 |
| WATT@2014-03-28 | WATT | 0.075% | 4.5% | 523 |
| BAS@2005-12-09 | BAS | 0.071% | 4.3% | 1157 |
| MED@2004-01-02 | MED | -0.069% | -4.1% | 2253 |
| FLXN@2014-02-12 |  | 0.067% | 4.0% | 974 |
| EGHT@2004-01-02 | EGHT | 0.063% | 3.8% | 1948 |
| MBI@2004-01-02 | MBI | -0.063% | -3.8% | 1963 |
| ZAGG@2009-11-10 | ZAGG | 0.063% | 3.8% | 890 |
| CWEI@2004-01-02 |  | -0.060% | -3.6% | 1181 |
| ITCI@2014-01-31 | ITCI | 0.059% | 3.6% | 1317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00276 | 281.1% | -0.7749% | -4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00353 | 193.5% | 0.6823% | 4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00336 | 168.1% | 0.5652% | 3.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00731 | 69.6% | -0.5091% | -3.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00414 | 110.5% | 0.4580% | 2.8% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.01058 | -35.2% | 0.3722% | 2.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00452 | 76.2% | 0.3444% | 2.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00399 | 84.4% | 0.3366% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00192 | 172.2% | -0.3309% | -2.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00607 | -54.0% | -0.3279% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.13 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **15,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
