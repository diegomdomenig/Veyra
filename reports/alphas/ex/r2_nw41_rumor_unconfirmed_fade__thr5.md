# r2_nw41_rumor_unconfirmed_fade__thr5

As main, CAR(k-1, k) >= +5% (variant d).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.78 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.92 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 35% / -24% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.84 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0152 / -2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 2.21% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.81% / 3.91% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.82 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.27 | 0.27 |
| residual Sharpe after momentum and reversal | 0.78 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.97 |
| rank IC x 100 | -0.37 | -0.13 |
| IC t-stat | -1.84 | -0.75 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.86 |
| Sharpe, gross, best-net half-life | 0.82 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.65 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.82 | **0.78** | -0.04 | 0.08 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.18 | -0.04 | 0.23 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.04 | -0.01 | -0.01 | -0.14 | -0.03 | -0.09 | 0.01 | -0.09 | 0.05 | 0.09 | 0.09 | 0.00 | -0.02 | 0.09 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.27 | -0.99% | 2.43% | 19.3% |
| 2 | 0.16 | 0.47 | 0.90% | 1.50% | 11.9% |
| 5 | 0.45 | 0.73 | 2.18% | 1.13% | 9.0% |
| 10 | 0.56 | 0.82 | 2.36% | 0.85% | 6.8% |
| 20 | 0.59 | 0.82 | 2.21% | 0.63% | 5.0% |
| 40 | 0.51 | 0.73 | 1.75% | 0.50% | 4.0% |
| 60 | 0.44 | 0.65 | 1.44% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.42 | -0.37 | -0.40 | -0.39 | -0.41 | -0.44 | -0.42 | -0.39 | -0.43 | -0.49 | -0.48 | -0.54 | -0.55 | -0.51 | -0.58 | -0.55 | -0.58 | -0.58 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.16 | 1.92 | 1.68 | 1.74 | 1.28 | 1.92 | 1.68 |
| 2013 | -0.64 | 1.22 | 0.98 | 0.85 | 0.25 | 1.22 | 0.98 |
| 2014 | -0.67 | 1.26 | 1.01 | 1.08 | 0.60 | 1.26 | 1.01 |
| 2015 | -0.07 | 1.61 | 1.29 | -0.32 | -0.86 | 1.61 | 1.29 |
| 2016 | 0.03 | 1.45 | 1.19 | 0.60 | 0.15 | 1.45 | 1.19 |
| 2017 | 0.25 | 1.87 | 1.58 | -0.07 | -0.62 | 1.87 | 1.58 |
| 2018 | -0.03 | 0.31 | 0.07 | -0.29 | -0.85 | 0.31 | 0.07 |
| 2019 | -0.16 | 0.64 | 0.39 | 1.50 | 1.01 | 0.64 | 0.39 |
| 2020 | 0.32 | -0.22 | -0.44 | 0.14 | -0.22 | -0.22 | -0.44 |
| 2021 | -1.72 | -0.34 | -0.50 | -1.18 | -1.43 | -0.34 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.82

- Top 1% of name-days: -16% of the gross P&L (35% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.28% against 3.10%).
- Against the market: long side -0.81% a year (Sharpe -0.33), short side 3.91% (Sharpe 0.89; positive = its names lagged the market); long share -26%. Raw: long 7.04%, short -3.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.14% | -0.09 | 0.22 |
| mid | 50% | 1.55% | 0.74 | 0.31 |
| high | 54% | 1.69% | 0.52 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.687% | -22.2% | 2517 |
| GME@2004-01-02 | GME | -0.392% | -12.6% | 2285 |
| GERN@2004-01-02 | GERN | 0.193% | 6.2% | 81 |
| NFLX@2004-01-02 | NFLX | -0.186% | -6.0% | 2517 |
| AVII@2004-01-02 | SRPT | 0.163% | 5.3% | 2328 |
| ARWR@2004-09-03 | ARWR | 0.149% | 4.8% | 1429 |
| IPOA@2017-09-29 | SPCE | 0.147% | 4.7% | 545 |
| YHOO@2004-01-02 | AABA | -0.136% | -4.4% | 1427 |
| OCZ@2010-04-23 | OCZ | 0.131% | 4.2% | 168 |
| AAPL@2004-01-02 | AAPL | -0.126% | -4.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01324 | 103.9% | -1.3760% | -4.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.02150 | -62.9% | 1.3528% | 4.4% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.02164 | 51.3% | -1.1096% | -3.6% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01870 | 52.7% | -0.9856% | -3.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00998 | 95.2% | -0.9500% | -3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00702 | 134.8% | -0.9461% | -3.1% |  |
| 2013-01-11 | DNDN@2004-01-02 | DNDN | -0.04332 | 21.0% | -0.9089% | -2.9% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02147 | -41.2% | 0.8848% | 2.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01497 | -57.2% | 0.8557% | 2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00912 | 87.7% | -0.8000% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -72% of the gross P&L (48% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 2.59% against 1.69%).
- Against the market: long side -0.58% a year (Sharpe -0.24), short side 2.25% (Sharpe 0.33; positive = its names lagged the market); long share -35%. Raw: long 7.02%, short -5.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.12% | 0.06 | 0.23 |
| mid | 46% | 0.77% | 0.24 | 0.31 |
| high | 47% | 0.79% | 0.16 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -1.138% | -67.4% | 2249 |
| TSLA@2010-06-29 | TSLA | -0.460% | -27.3% | 2481 |
| SOLR@2008-07-24 |  | 0.350% | 20.8% | 500 |
| AMC@2013-12-18 | AMC | -0.335% | -19.9% | 1472 |
| OSTK@2004-01-02 | OSTK | -0.312% | -18.5% | 2146 |
| ANAC@2010-11-24 |  | -0.257% | -15.2% | 565 |
| HOME@2016-08-04 |  | 0.246% | 14.6% | 647 |
| OCZ@2010-04-23 | OCZ | 0.242% | 14.3% | 168 |
| NLNK@2011-11-11 | NLNK | 0.218% | 12.9% | 1045 |
| CLVS@2011-11-16 | CLVS | 0.213% | 12.6% | 1888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.04696 | 73.9% | -3.4680% | -20.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.03610 | 92.7% | -3.3472% | -19.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.02323 | 134.8% | -3.1327% | -18.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02405 | 95.2% | -2.2905% | -13.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.05934 | 37.1% | -2.2034% | -13.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.03832 | 55.9% | -2.1434% | -12.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.02041 | 103.9% | -2.1218% | -12.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.03672 | 51.1% | -1.8759% | -11.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.03007 | -51.9% | 1.5591% | 9.3% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.03853 | -38.4% | 1.4792% | 8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.71 | -0.56 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **79,277**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
