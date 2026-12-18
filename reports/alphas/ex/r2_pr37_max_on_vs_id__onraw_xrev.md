# r2_pr37_max_on_vs_id__onraw_xrev

Minus overnight MAX ⟂ the 5- and 21-session total returns.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.78 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.58 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.46% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.22 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.56 | 0.16 |
| residual Sharpe after momentum and reversal | 0.78 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.10 |
| rank IC x 100 | 0.15 | -0.03 |
| IC t-stat | 2.08 | -0.35 |
| P&L t-stat, gross, unsmoothed | 1.72 | 0.48 |
| Sharpe, gross, best-net half-life | 0.59 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.21 |
| best-net half-life | 60 | 20 |
| style R² | 0.17 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.67 | **0.78** | 0.00 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.56 | 0.66 | -0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.21 | -0.10 | 0.09 | -0.03 | 0.12 | 0.00 | 0.15 | 0.14 | 0.02 | -0.15 | -0.22 | -0.08 | -0.14 | 0.09 | 0.17 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.56 | -1.86% | 2.50% | 19.8% |
| 2 | -0.49 | 0.56 | -0.77% | 1.39% | 11.0% |
| 5 | -0.21 | 0.62 | -0.34% | 1.08% | 8.6% |
| 10 | -0.02 | 0.67 | -0.03% | 0.90% | 7.1% |
| 20 | 0.10 | 0.66 | 0.17% | 0.73% | 5.8% |
| 40 | 0.16 | 0.63 | 0.28% | 0.59% | 4.6% |
| 60 | 0.17 | 0.59 | 0.31% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.09 | 0.12 | 0.09 | 0.10 | 0.10 | 0.14 | 0.12 | 0.08 | 0.09 | 0.09 | 0.11 | 0.12 | 0.10 | 0.09 | 0.10 | 0.09 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.23 | -1.17 | -0.20 | -2.57 | 1.00 | 0.52 |
| 2013 | 0.22 | 1.16 | 0.14 | 1.51 | -1.12 | 1.28 | 0.75 |
| 2014 | 0.29 | 2.40 | 1.64 | 1.62 | -0.42 | 2.26 | 1.79 |
| 2015 | 0.06 | 0.69 | -0.15 | 0.58 | -1.45 | 0.67 | 0.16 |
| 2016 | -0.17 | -0.20 | -0.94 | -0.05 | -1.96 | 0.75 | 0.31 |
| 2017 | -0.03 | -0.11 | -1.06 | -0.44 | -2.82 | -0.48 | -0.96 |
| 2018 | 0.29 | 2.85 | 2.02 | 2.35 | 0.24 | 2.97 | 2.51 |
| 2019 | -0.04 | 0.80 | -0.07 | -0.77 | -2.78 | 0.63 | 0.10 |
| 2020 | 0.86 | 1.31 | 0.88 | 2.08 | 0.88 | 0.69 | 0.40 |
| 2021 | -0.24 | -1.27 | -1.81 | -1.09 | -2.40 | -2.48 | -2.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.67

- Top 1% of name-days: 40% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 0.95% against 1.12%).
- Against the market: long side 0.63% a year (Sharpe 0.60), short side 0.52% (Sharpe 0.52; positive = its names lagged the market); long share 55%. Raw: long 8.47%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.14% | 0.15 | 0.34 |
| mid | 63% | 0.70% | 0.75 | 0.34 |
| high | 25% | 0.28% | 0.33 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -5.4% | 2285 |
| STMP@2004-01-02 |  | 0.045% | 4.0% | 2475 |
| TDSC@2004-01-02 | DDD | -0.037% | -3.3% | 2434 |
| WFR@2004-01-02 | SUNE | 0.036% | 3.3% | 671 |
| PBYI@2012-10-19 | PBYI | 0.035% | 3.1% | 1951 |
| SOLR@2008-07-24 |  | 0.034% | 3.0% | 506 |
| OCN@2004-01-02 | OCN | -0.031% | -2.8% | 1125 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.7% | 2328 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -2.7% | 1574 |
| ASPS@2009-08-10 | ASPS | -0.028% | -2.5% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2732% | 2.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00152 | 172.2% | -0.2612% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2218% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2059% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00139 | 121.7% | -0.1693% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1548% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1473% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1413% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00118 | 119.6% | -0.1409% | -1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1324% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.83% against 0.88%).
- Against the market: long side 0.50% a year (Sharpe 0.51), short side 0.39% (Sharpe 0.40; positive = its names lagged the market); long share 56%. Raw: long 8.37%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.07% | 0.07 | 0.34 |
| mid | 61% | 0.54% | 0.60 | 0.34 |
| high | 32% | 0.28% | 0.36 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -4.6% | 2285 |
| STMP@2004-01-02 |  | 0.037% | 4.2% | 2459 |
| PCG@2004-01-02 | PCG | -0.034% | -3.8% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.030% | 3.3% | 1951 |
| OCN@2004-01-02 | OCN | -0.029% | -3.3% | 1125 |
| ASPS@2009-08-10 | ASPS | -0.029% | -3.3% | 2223 |
| RH@2012-11-02 | RH | 0.029% | 3.2% | 2055 |
| TDSC@2004-01-02 | DDD | -0.028% | -3.2% | 2434 |
| X@2004-01-02 | X | 0.027% | 3.1% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.027% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2608% | 3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00138 | 172.2% | -0.2378% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2345% | -2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00056 | 281.1% | 0.1585% | 1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1512% | -1.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00180 | 74.6% | -0.1344% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1329% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00103 | 121.7% | -0.1249% | -1.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00141 | 85.8% | -0.1212% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00116 | 103.9% | -0.1204% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.14 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **18,930**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
