# r2_nw3_bad_news_drift_asymmetry__l1

Main with lambda = 1 (catalogue variant c): x = -|z[k]| on both signs, the sign-free part of the asymmetry.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 15% / 0% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.95% / 0.55% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.44 |
| residual Sharpe after momentum and reversal | 0.19 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.42 |
| rank IC x 100 | -0.01 | 0.03 |
| IC t-stat | -0.28 | 0.56 |
| P&L t-stat, gross, unsmoothed | 0.83 | 1.42 |
| Sharpe, gross, best-net half-life | -0.15 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.19** | 0.05 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.19 | 0.05 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.22 | 0.34 | -0.08 | 0.01 | 0.23 | 0.14 | -0.06 | 0.03 | -0.21 | -0.09 | -0.02 | -0.16 | -0.07 | 0.15 | 0.19 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.26 | -3.83% | 4.98% | 39.5% |
| 2 | -0.67 | 0.04 | -3.07% | 3.00% | 23.8% |
| 5 | -0.73 | -0.11 | -2.71% | 2.07% | 16.4% |
| 10 | -0.72 | -0.19 | -2.24% | 1.40% | 11.1% |
| 20 | -0.65 | -0.22 | -1.75% | 0.92% | 7.3% |
| 40 | -0.56 | -0.20 | -1.37% | 0.64% | 5.1% |
| 60 | -0.50 | -0.15 | -1.16% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.00 | -0.05 | -0.03 | -0.00 | -0.02 | -0.02 | -0.01 | -0.02 | 0.00 | 0.01 | -0.07 | -0.07 | -0.08 | -0.09 | -0.06 | -0.04 | -0.05 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.71 | -1.85 | -0.71 | -1.85 | -0.14 | -0.52 |
| 2013 | 0.15 | 1.37 | 0.04 | 1.37 | 0.04 | 0.89 | 0.48 |
| 2014 | -0.02 | -0.45 | -1.66 | -0.45 | -1.66 | -1.93 | -2.32 |
| 2015 | 0.13 | 0.40 | -0.89 | 0.40 | -0.89 | -0.57 | -0.93 |
| 2016 | 0.08 | 1.28 | 0.21 | 1.28 | 0.21 | 0.27 | -0.10 |
| 2017 | 0.03 | -0.53 | -1.60 | -0.53 | -1.60 | -0.04 | -0.43 |
| 2018 | -0.05 | -1.48 | -2.46 | -1.48 | -2.46 | -0.72 | -1.07 |
| 2019 | -0.20 | 0.41 | -0.45 | 0.41 | -0.45 | -0.82 | -1.14 |
| 2020 | 0.00 | 0.97 | 0.24 | 0.97 | 0.24 | 0.79 | 0.48 |
| 2021 | 0.00 | 0.96 | 0.24 | 0.96 | 0.24 | 0.31 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -2% of the gross P&L (15% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.92% against 1.40%).
- Against the market: long side -0.64% a year (Sharpe -0.15), short side 2.05% (Sharpe 0.43; positive = its names lagged the market); long share -45%. Raw: long 7.21%, short -5.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | 1.99% | 0.66 | 0.23 |
| mid | 26% | 0.37% | 0.11 | 0.31 |
| high | -69% | -0.96% | -0.30 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.270% | -19.2% | 76 |
| PRTA@2012-12-21 | PRTA | -0.254% | -18.1% | 203 |
| ARCT@2017-11-16 | ARCT | 0.249% | 17.8% | 52 |
| AVII@2004-01-02 | SRPT | 0.243% | 17.3% | 477 |
| CCXI@2012-02-08 | CCXI | 0.242% | 17.3% | 43 |
| ARQL@2004-01-02 | ARQL | 0.242% | 17.2% | 29 |
| PBYI@2012-10-19 | PBYI | -0.241% | -17.2% | 261 |
| PTCT@2013-06-20 | PTCT | 0.233% | 16.6% | 303 |
| CLVS@2011-11-16 | CLVS | -0.230% | -16.4% | 349 |
| PTLA@2013-05-22 | PTLA | -0.212% | -15.1% | 234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04083 | -61.9% | 2.5297% | 18.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.02080 | 103.9% | 2.1602% | 15.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02292 | 87.0% | -1.9941% | -14.2% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.02990 | 57.0% | -1.7044% | -12.2% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.04464 | 31.3% | -1.3985% | -10.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02687 | 51.7% | -1.3891% | -9.9% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | -0.02932 | 45.5% | -1.3352% | -9.5% |  |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.04323 | 30.6% | 1.3209% | 9.4% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.03191 | 37.2% | -1.1882% | -8.5% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.03262 | 35.4% | -1.1550% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.07 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **33,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
