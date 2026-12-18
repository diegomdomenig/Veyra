# r2_ps14_liq_matched_horizon_rev__1530_fast_z2

-Z_2 ending at 15:30 only in the fastest third of slow (sharp test at 15:30).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.30 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.87 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 105% / 19% / -6% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 28.5% |
| cost-model cost a year | 14.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.85% / 1.08% |
| beta to the equal-weighted market | 0.10 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.61 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.26 | 0.00 |
| residual Sharpe after momentum and reversal | 0.30 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.68 |
| rank IC x 100 | 0.18 | 0.15 |
| IC t-stat | 1.67 | 1.36 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.01 |
| Sharpe, gross, best-net half-life | 0.69 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.67 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.77 | **0.30** | -0.15 | 1.31 | 0.73 |
| unsmoothed (h0) | 0.26 | -0.20 | 0.03 | 0.73 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.35 | 0.08 | -0.06 | 0.04 | 0.21 | -0.20 | -0.75 | 0.00 | -0.28 | 0.11 | 0.23 | 0.09 | 0.13 | 0.01 | 0.67 | -1.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 0.26 | -11.11% | 12.18% | 96.7% |
| 2 | -0.61 | 0.70 | -3.49% | 7.22% | 57.3% |
| 5 | -0.12 | 0.77 | -0.69% | 4.93% | 39.1% |
| 10 | 0.02 | 0.69 | 0.10% | 3.59% | 28.5% |
| 20 | -0.07 | 0.44 | -0.39% | 2.62% | 20.8% |
| 40 | -0.23 | 0.17 | -1.29% | 1.98% | 15.7% |
| 60 | -0.33 | 0.02 | -1.89% | 1.73% | 13.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.01 | 0.00 | -0.04 | -0.14 | -0.11 | -0.05 | -0.02 | -0.11 | -0.15 | -0.07 | 0.05 | 0.05 | -0.07 | -0.12 | -0.08 | -0.10 | -0.08 | -0.02 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 2.88 | 1.15 | 0.98 | -3.31 | 2.77 | 1.60 |
| 2013 | 0.30 | 0.77 | -0.91 | 0.05 | -4.55 | 0.31 | -0.89 |
| 2014 | 0.12 | -0.32 | -1.46 | -0.77 | -4.09 | -0.74 | -1.52 |
| 2015 | 0.40 | -0.04 | -1.09 | -0.05 | -3.01 | -0.23 | -0.98 |
| 2016 | 0.51 | 1.23 | 0.02 | 1.73 | -1.22 | 1.41 | 0.53 |
| 2017 | 0.06 | 1.26 | -0.34 | -0.00 | -3.84 | 1.34 | 0.16 |
| 2018 | 0.63 | 2.27 | 0.73 | 3.21 | -0.82 | 1.40 | 0.26 |
| 2019 | -0.51 | -0.25 | -1.56 | -1.62 | -4.95 | 0.49 | -0.51 |
| 2020 | 0.15 | 1.63 | 1.20 | 0.26 | -0.93 | 1.48 | 1.14 |
| 2021 | 0.06 | -0.06 | -0.69 | -0.10 | -1.82 | -0.05 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.77

- Top 1% of name-days: 105% of the gross P&L (19% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 4.71% against 4.48%).
- Against the market: long side 2.88% a year (Sharpe 0.53), short side 1.60% (Sharpe 0.40; positive = its names lagged the market); long share 64%. Raw: long 10.75%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.63% | 0.80 | 0.25 |
| mid | 41% | 1.85% | 0.71 | 0.40 |
| high | 22% | 1.00% | 0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.160% | -3.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.142% | -3.2% | 2014 |
| INSM@2004-01-02 | INSM | 0.083% | 1.9% | 2055 |
| AMC@2013-12-18 | AMC | -0.074% | -1.6% | 946 |
| ALLK@2018-07-19 | ALLK | 0.069% | 1.5% | 610 |
| AVAN@2008-04-07 | CLDX | -0.069% | -1.5% | 921 |
| CRBP@2015-04-16 | CRBP | 0.065% | 1.5% | 859 |
| CHRS@2014-11-06 | CHRS | 0.065% | 1.4% | 1491 |
| PCYC@2004-01-02 |  | -0.064% | -1.4% | 857 |
| UNFI@2004-01-02 | UNFI | -0.064% | -1.4% | 1850 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00423 | 281.1% | -1.1896% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00619 | 134.8% | -0.8352% | -1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00723 | 110.5% | 0.7991% | 1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00776 | 95.2% | -0.7388% | -1.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00508 | 112.4% | -0.5706% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00419 | 130.4% | 0.5464% | 1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00581 | 92.7% | -0.5385% | -1.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00778 | 67.9% | -0.5282% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00347 | 145.0% | 0.5034% | 1.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01204 | -41.2% | 0.4961% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -69% of the gross P&L (12% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.66% against 1.32%).
- Against the market: long side 0.31% a year (Sharpe 0.06), short side 1.02% (Sharpe 0.23; positive = its names lagged the market); long share 23%. Raw: long 8.19%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 139% | 1.84% | 0.93 | 0.25 |
| mid | -1% | -0.01% | -0.01 | 0.40 |
| high | -38% | -0.50% | -0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.240% | -18.2% | 2284 |
| ICPT@2012-10-11 | ICPT | -0.152% | -11.5% | 1984 |
| ZAGG@2009-11-10 | ZAGG | 0.097% | 7.3% | 1087 |
| RAD@2004-01-02 | RAD | -0.095% | -7.2% | 1376 |
| CD@2004-01-02 | CAR | -0.086% | -6.5% | 1925 |
| GGC@2004-01-02 |  | -0.084% | -6.3% | 1174 |
| EXAS@2004-01-02 | EXAS | -0.082% | -6.2% | 2301 |
| W@2014-10-02 | W | -0.077% | -5.8% | 1574 |
| MBI@2004-01-02 | MBI | -0.075% | -5.7% | 1895 |
| OCN@2004-01-02 | OCN | -0.075% | -5.6% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00291 | 281.1% | -0.8187% | -6.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00320 | 230.9% | -0.7393% | -5.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00410 | 134.8% | -0.5533% | -4.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00513 | 95.2% | -0.4888% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00250 | 193.5% | 0.4841% | 3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00366 | 130.0% | -0.4757% | -3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00382 | 103.9% | -0.3974% | -3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00363 | 108.0% | 0.3921% | 3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00251 | 146.0% | 0.3670% | 2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00383 | 92.7% | -0.3551% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | -0.04 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **11,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
