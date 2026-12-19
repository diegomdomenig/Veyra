# r2_fq83_knn_peer_value_gap__k10

As the main score with the 10 nearest firms (variant b).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 290% / 12% / -224% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.17 |
| residual Sharpe after momentum and reversal | 0.39 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.15 |
| rank IC x 100 | -0.43 | -0.60 |
| IC t-stat | -2.66 | -3.00 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.53 |
| Sharpe, gross, best-net half-life | 0.03 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.05 |
| best-net half-life | 2 | 0 |
| style R² | 0.68 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.39** | -0.45 | 0.09 | 0.48 |
| unsmoothed (h0) | 0.11 | 0.39 | -0.45 | 0.09 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.31 | -0.03 | 0.06 | -0.01 | -0.68 | -0.06 | -0.49 | -0.04 | 0.38 | 0.44 | 0.45 | 0.42 | -0.31 | 0.68 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.11 | -0.59% | 0.66% | 5.2% |
| 2 | -0.20 | 0.03 | -0.59% | 0.42% | 3.3% |
| 5 | -0.24 | -0.03 | -0.71% | 0.36% | 2.9% |
| 10 | -0.26 | -0.07 | -0.79% | 0.33% | 2.6% |
| 20 | -0.27 | -0.08 | -0.80% | 0.30% | 2.4% |
| 40 | -0.29 | -0.11 | -0.87% | 0.29% | 2.3% |
| 60 | -0.31 | -0.13 | -0.90% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.45 | -0.46 | -0.47 | -0.47 | -0.48 | -0.48 | -0.49 | -0.50 | -0.50 | -0.51 | -0.51 | -0.52 | -0.53 | -0.53 | -0.53 | -0.54 | -0.55 | -0.55 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.93 | 0.48 | 0.93 | 0.48 | 0.80 | 0.47 |
| 2013 | 0.28 | 0.90 | 0.39 | 0.90 | 0.39 | 0.73 | 0.36 |
| 2014 | 0.24 | 0.48 | 0.06 | 0.48 | 0.06 | 0.44 | 0.14 |
| 2015 | -1.07 | -0.69 | -1.04 | -0.69 | -1.04 | -0.84 | -1.09 |
| 2016 | 0.62 | 2.09 | 1.73 | 2.09 | 1.73 | 2.05 | 1.79 |
| 2017 | -0.83 | -0.98 | -1.36 | -0.98 | -1.36 | -1.03 | -1.30 |
| 2018 | -1.26 | -1.20 | -1.53 | -1.20 | -1.53 | -1.31 | -1.55 |
| 2019 | -1.18 | -0.43 | -0.71 | -0.43 | -0.71 | -0.41 | -0.61 |
| 2020 | -1.28 | -0.69 | -0.91 | -0.69 | -0.91 | -0.92 | -1.08 |
| 2021 | 0.08 | 1.41 | 1.18 | 1.41 | 1.18 | 1.41 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 290% of the gross P&L (12% of the absolute contributions); top 10 names: -224%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.29% against 0.32%).
- Against the market: long side 1.29% a year (Sharpe 0.84), short side -0.97% (Sharpe -0.38; positive = its names lagged the market); long share 404%. Raw: long 9.17%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 253% | 0.80% | 0.70 | 0.33 |
| mid | -68% | -0.21% | -0.13 | 0.33 |
| high | -86% | -0.27% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.122% | -38.6% | 544 |
| TSLA@2010-06-29 | TSLA | -0.079% | -25.1% | 2464 |
| DXCM@2005-04-14 | DXCM | -0.064% | -20.4% | 2476 |
| IMMU@2004-01-02 | IMMU | -0.064% | -20.3% | 640 |
| MPWR@2004-11-19 | MPWR | -0.064% | -20.3% | 2455 |
| CVNA@2017-04-28 | CVNA | -0.064% | -20.3% | 883 |
| POOL@2004-01-02 | POOL | -0.064% | -20.2% | 2517 |
| ABMD@2004-01-02 | ABMD | -0.063% | -20.1% | 2391 |
| UBNT@2011-10-14 | UI | -0.063% | -19.9% | 2287 |
| AAON@2004-01-02 | AAON | -0.061% | -19.3% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00323 | 151.2% | -0.4891% | -15.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00221 | 172.2% | -0.3812% | -12.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00259 | 99.8% | -0.2588% | -8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00149 | 170.8% | 0.2537% | 8.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00183 | 134.8% | -0.2464% | -7.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00252 | -73.5% | 0.1854% | 5.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00465 | 38.4% | -0.1788% | -5.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00135 | 130.0% | 0.1749% | 5.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00225 | -73.9% | 0.1662% | 5.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00181 | 87.7% | 0.1585% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.52 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **80,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
