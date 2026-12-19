# r2_an1_rc_quiet_signed__nb5

As main, events with NB[k] <= 5 only (thinly covered).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.40 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 37% / -10% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.97% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.72 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.10 |
| residual Sharpe after momentum and reversal | 0.40 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.76 |
| rank IC x 100 | 0.04 | 0.06 |
| IC t-stat | 0.92 | 1.38 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.28 |
| Sharpe, gross, best-net half-life | 0.53 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.45 |
| best-net half-life | 40 | 60 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.55 | **0.40** | 0.08 | 0.11 | 0.03 |
| unsmoothed (h0) | 0.15 | 0.02 | 0.16 | 0.15 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.09 | -0.01 | 0.02 | -0.02 | 0.03 | 0.12 | -0.15 | 0.02 | -0.00 | -0.07 | 0.03 | 0.03 | 0.04 | 0.06 | 0.06 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.15 | -3.31% | 3.91% | 31.1% |
| 2 | -0.43 | 0.06 | -2.23% | 2.32% | 18.4% |
| 5 | -0.19 | 0.23 | -0.86% | 1.63% | 12.9% |
| 10 | 0.04 | 0.43 | 0.16% | 1.16% | 9.2% |
| 20 | 0.20 | 0.55 | 0.59% | 0.79% | 6.2% |
| 40 | 0.21 | 0.53 | 0.51% | 0.55% | 4.4% |
| 60 | 0.19 | 0.50 | 0.44% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.03 | 0.07 | 0.05 | 0.08 | 0.07 | 0.04 | 0.02 | 0.05 | 0.06 | 0.08 | 0.05 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.76 | 0.44 | 1.69 | 0.85 | 0.43 | 0.18 |
| 2013 | 0.20 | 2.25 | 1.80 | 1.98 | 1.12 | 2.15 | 1.74 |
| 2014 | 0.07 | 0.62 | 0.28 | 0.54 | -0.25 | 0.46 | 0.14 |
| 2015 | -0.02 | 1.17 | 0.73 | 1.02 | 0.13 | 1.39 | 0.99 |
| 2016 | -0.02 | -0.46 | -0.90 | 1.09 | 0.15 | -0.59 | -0.99 |
| 2017 | 0.07 | 1.23 | 0.76 | -0.27 | -1.18 | 1.88 | 1.44 |
| 2018 | -0.13 | -1.28 | -1.69 | -2.59 | -3.40 | -1.29 | -1.70 |
| 2019 | -0.05 | 1.89 | 1.48 | 0.31 | -0.45 | 1.81 | 1.43 |
| 2020 | 0.05 | -0.12 | -0.35 | -1.16 | -1.59 | -0.25 | -0.48 |
| 2021 | 0.06 | 0.37 | 0.06 | 0.55 | -0.21 | 0.37 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.55

- Top 1% of name-days: 41% of the gross P&L (37% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.80% against 1.62%).
- Against the market: long side 0.35% a year (Sharpe 0.15), short side 1.31% (Sharpe 0.54; positive = its names lagged the market); long share 21%. Raw: long 8.21%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.86% | 0.43 | 0.38 |
| mid | 40% | 0.65% | 0.30 | 0.43 |
| high | 7% | 0.11% | 0.10 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.158% | -9.7% | 2328 |
| OIS@2004-01-02 | OIS | 0.147% | 9.0% | 2075 |
| IST@2004-01-02 | MT | 0.126% | 7.8% | 1775 |
| EJ@2007-08-08 |  | 0.125% | 7.7% | 706 |
| ESPR@2013-06-26 | ESPR | 0.115% | 7.1% | 1750 |
| TNK@2007-12-13 | TNK | -0.111% | -6.8% | 733 |
| PHC@2004-01-02 | RNST | -0.110% | -6.8% | 2415 |
| VSTO@2015-02-10 | VSTO | -0.101% | -6.2% | 1344 |
| ARCE@2018-09-26 | ARCE | -0.099% | -6.1% | 442 |
| QDEL@2004-01-02 | QDEL | -0.097% | -6.0% | 1523 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00964 | 199.7% | -1.9257% | -11.9% |  |
| 2021-11-22 | AUPH@2014-09-02 | AUPH | -0.02626 | -31.0% | 0.8135% | 5.0% |  |
| 2020-11-09 | GB@2004-01-02 | ITGR | -0.04570 | 15.8% | -0.7217% | -4.5% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.01978 | 35.3% | -0.6980% | -4.3% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.01551 | 42.8% | 0.6636% | 4.1% |  |
| 2020-11-09 | FRO@2004-01-02 | FRO | -0.06144 | 10.5% | -0.6439% | -4.0% |  |
| 2021-03-08 | ANAB@2017-01-26 | ANAB | 0.01862 | -33.8% | -0.6293% | -3.9% |  |
| 2012-11-12 | TIE@2004-01-02 | TIE | -0.01345 | 42.6% | -0.5730% | -3.5% |  |
| 2020-11-25 | FRO@2004-01-02 | FRO | -0.06552 | -8.6% | 0.5667% | 3.5% |  |
| 2012-07-31 | CRUS@2004-01-02 | CRUS | -0.02436 | 23.2% | -0.5657% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -335% of the gross P&L (15% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 1.32% against 0.85%).
- Against the market: long side 0.59% a year (Sharpe 0.14), short side 0.25% (Sharpe 0.05; positive = its names lagged the market); long share 71%. Raw: long 8.23%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -0.62% | -0.14 | 0.38 |
| mid | 146% | 1.24% | 0.29 | 0.44 |
| high | 27% | 0.23% | 0.11 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LACO@2004-01-02 | GDEN | -0.459% | -54.0% | 7 |
| MTSC@2004-01-02 | MTSC | -0.405% | -47.6% | 21 |
| ARCE@2018-09-26 | ARCE | -0.357% | -42.0% | 93 |
| ASBC@2004-01-02 | ASB | -0.310% | -36.4% | 191 |
| PBA@2012-04-02 | PBA | -0.295% | -34.7% | 130 |
| EJ@2007-08-08 | EJ | 0.261% | 30.6% | 42 |
| MGNX@2013-10-10 | MGNX | -0.254% | -29.9% | 21 |
| ARII@2006-01-20 | ARII | -0.229% | -26.9% | 88 |
| SMG@2004-01-02 | SMG | 0.222% | 26.1% | 364 |
| SEAS@2013-04-19 | SEAS | 0.220% | 25.9% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.05342 | 62.4% | 3.3313% | 39.2% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.06199 | 51.8% | -3.2084% | -37.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02442 | 130.4% | -3.1846% | -37.5% |  |
| 2020-03-16 | MTSC@2004-01-02 | MTSC | 0.12717 | -24.3% | -3.0921% | -36.4% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.04308 | 59.3% | -2.5550% | -30.1% |  |
| 2020-03-09 | ASBC@2004-01-02 | ASB | 0.12945 | -16.8% | -2.1782% | -25.6% |  |
| 2020-03-12 | MTSC@2004-01-02 | MTSC | 0.10792 | -19.4% | -2.0902% | -24.6% |  |
| 2020-03-18 | MTSC@2004-01-02 | MTSC | 0.10311 | -20.2% | -2.0862% | -24.6% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.05228 | 35.3% | -1.8449% | -21.7% |  |
| 2020-11-09 | FRO@2004-01-02 | FRO | -0.17405 | 10.5% | -1.8240% | -21.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.07 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **88,237**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
