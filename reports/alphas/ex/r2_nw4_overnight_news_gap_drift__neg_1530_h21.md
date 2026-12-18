# r2_nw4_overnight_news_gap_drift__neg_1530_h21

As __neg_1530_h10 held 21 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 20% / -14% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.83% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.36 |
| residual Sharpe after momentum and reversal | 0.53 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.49 |
| rank IC x 100 | -0.43 | -0.27 |
| IC t-stat | -2.54 | -1.83 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.15 |
| Sharpe, gross, best-net half-life | 0.55 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.53** | 0.07 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.35 | 0.50 | -0.01 | -0.14 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | 0.01 | 0.06 | -0.05 | -0.13 | 0.18 | 0.01 | 0.05 | -0.00 | -0.06 | -0.03 | 0.01 | -0.00 | 0.00 | 0.07 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.35 | -1.15% | 1.93% | 15.3% |
| 2 | -0.19 | 0.37 | -0.52% | 1.29% | 10.3% |
| 5 | -0.16 | 0.35 | -0.40% | 1.06% | 8.4% |
| 10 | -0.13 | 0.34 | -0.31% | 0.84% | 6.7% |
| 20 | -0.01 | 0.41 | -0.02% | 0.62% | 5.0% |
| 40 | 0.14 | 0.53 | 0.26% | 0.47% | 3.7% |
| 60 | 0.18 | 0.55 | 0.31% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.41 | -0.44 | -0.45 | -0.46 | -0.43 | -0.36 | -0.31 | -0.29 | -0.26 | -0.22 | -0.20 | -0.17 | -0.13 | -0.09 | -0.05 | -0.02 | -0.00 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | -0.54 | -1.05 | -0.04 | -1.03 | -0.54 | -1.05 |
| 2013 | -0.56 | 1.27 | 0.79 | 2.95 | 2.06 | 1.27 | 0.79 |
| 2014 | -0.93 | -0.08 | -0.47 | -0.09 | -1.14 | -0.08 | -0.47 |
| 2015 | 0.26 | -0.14 | -0.58 | -0.60 | -1.47 | -0.14 | -0.58 |
| 2016 | -0.55 | -0.05 | -0.46 | -2.54 | -3.22 | -0.05 | -0.46 |
| 2017 | -0.64 | 2.50 | 2.11 | 1.53 | 0.74 | 2.50 | 2.11 |
| 2018 | -0.05 | 2.26 | 1.88 | 1.89 | 1.13 | 2.26 | 1.88 |
| 2019 | 0.03 | 0.38 | 0.02 | -1.70 | -2.49 | 0.38 | 0.02 |
| 2020 | -0.04 | 0.00 | -0.30 | 2.15 | 1.64 | 0.00 | -0.30 |
| 2021 | -1.42 | 0.21 | -0.10 | -0.31 | -0.92 | 0.21 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -88% of the gross P&L (20% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.89% against 0.97%).
- Against the market: long side 0.16% a year (Sharpe 0.11), short side 0.83% (Sharpe 0.41; positive = its names lagged the market); long share 16%. Raw: long 8.02%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.12% | 0.11 | 0.28 |
| mid | 81% | 0.79% | 0.72 | 0.33 |
| high | 6% | 0.06% | 0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.116% | 12.0% | 2285 |
| PTCT@2013-06-20 | PTCT | -0.103% | -10.7% | 1826 |
| PBYI@2012-10-19 | PBYI | -0.092% | -9.5% | 1951 |
| ADPT@2014-06-25 | ADPT | 0.080% | 8.2% | 442 |
| MRNA@2018-12-07 | MRNA | -0.073% | -7.5% | 525 |
| TSLA@2010-06-29 | TSLA | -0.068% | -7.1% | 2517 |
| FNKO@2017-11-02 | FNKO | 0.059% | 6.1% | 354 |
| MARA@2014-07-28 | MARA | -0.059% | -6.1% | 251 |
| PSNL@2019-06-20 | PSNL | 0.058% | 6.0% | 232 |
| FCX@2004-01-02 | FCX | -0.057% | -5.8% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00289 | 295.4% | -0.8553% | -8.8% |  |
| 2021-01-26 | VTIQ@2018-06-11 | NKLA | -0.01614 | 23.6% | -0.3814% | -3.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00547 | -68.0% | 0.3718% | 3.8% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00776 | 42.4% | -0.3292% | -3.4% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.01620 | 19.3% | -0.3129% | -3.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00405 | 74.6% | -0.3022% | -3.1% |  |
| 2021-01-28 | VTIQ@2018-06-11 | NKLA | -0.01500 | -18.9% | 0.2834% | 2.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00456 | -60.6% | 0.2765% | 2.9% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.00634 | 42.9% | -0.2721% | -2.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00266 | 101.1% | -0.2692% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -210% of the gross P&L (39% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.86% against 1.03%).
- Against the market: long side -1.19% a year (Sharpe -0.63), short side 2.23% (Sharpe 0.66; positive = its names lagged the market); long share -114%. Raw: long 6.68%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.53% | 0.30 | 0.28 |
| mid | 33% | 0.34% | 0.19 | 0.33 |
| high | 15% | 0.16% | 0.09 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 |  | 0.141% | 13.6% | 756 |
| MCRB@2015-06-26 | MCRB | 0.133% | 12.9% | 710 |
| BWS@2004-01-02 | CAL | 0.117% | 11.4% | 2517 |
| BCEI@2011-12-15 |  | -0.105% | -10.2% | 1590 |
| OCN@2004-01-02 | OCN | 0.101% | 9.8% | 1125 |
| UNFI@2004-01-02 | UNFI | -0.097% | -9.4% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.095% | 9.2% | 1913 |
| AVII@2004-01-02 | SRPT | -0.095% | -9.2% | 2328 |
| RLYP@2013-11-15 |  | -0.095% | -9.2% | 421 |
| CVM@2004-01-02 | CVM | 0.091% | 8.8% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01174 | 88.3% | -1.0370% | -10.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01224 | 73.9% | -0.9040% | -8.8% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.01379 | -61.8% | 0.8524% | 8.3% |  |
| 2021-08-06 | DRNA@2014-01-30 | DRNA | -0.02347 | -28.1% | 0.6605% | 6.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01145 | -54.2% | 0.6201% | 6.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00786 | 74.6% | -0.5864% | -5.7% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.01217 | 45.9% | -0.5586% | -5.4% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01057 | 51.7% | -0.5466% | -5.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01117 | -44.4% | 0.4964% | 4.8% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01080 | -45.4% | 0.4905% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.50 | -0.31 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **44,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
