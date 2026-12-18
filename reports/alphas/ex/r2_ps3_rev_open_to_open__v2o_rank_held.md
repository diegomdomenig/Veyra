# r2_ps3_rev_open_to_open__v2o_rank_held

__v2o_rank with the gap leg only where the gap held or extended to 15:30 (rank 0 where it began to fill): __gap_held showed faded gaps carry nothing.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.98 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.23 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.54 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.70 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 23.5% |
| cost-model cost a year | 8.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.86% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.78 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.40 |
| residual Sharpe after momentum and reversal | 0.98 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 0.82 |
| rank IC x 100 | 0.37 | 0.38 |
| IC t-stat | 3.07 | 2.41 |
| P&L t-stat, gross, unsmoothed | 3.03 | 1.48 |
| Sharpe, gross, best-net half-life | 0.61 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.70 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.18 | **0.98** | -0.05 | 0.73 | 0.67 |
| unsmoothed (h0) | 0.97 | 0.67 | 0.01 | 0.34 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.03 | -0.11 | 0.07 | 0.25 | -0.47 | -0.60 | -0.19 | -0.29 | 0.24 | 0.33 | 0.23 | 0.23 | -0.12 | 0.70 | -1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.02 | 0.97 | -13.16% | 15.46% | 122.7% |
| 2 | -1.54 | 1.18 | -5.11% | 8.77% | 69.6% |
| 5 | -0.70 | 1.07 | -2.42% | 5.86% | 46.5% |
| 10 | -0.37 | 0.90 | -1.30% | 4.18% | 33.2% |
| 20 | -0.29 | 0.61 | -1.03% | 2.96% | 23.5% |
| 40 | -0.31 | 0.31 | -1.17% | 2.11% | 16.8% |
| 60 | -0.34 | 0.17 | -1.36% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.04 | 0.06 | -0.06 | -0.20 | 0.01 | -0.15 | -0.03 | -0.15 | -0.24 | 0.06 | 0.06 | 0.07 | 0.05 | -0.10 | -0.09 | -0.08 | 0.10 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.03 | -3.31 | 1.01 | -9.59 | 1.65 | 0.24 |
| 2013 | 0.25 | 2.25 | -4.12 | 1.48 | -10.77 | 0.66 | -1.12 |
| 2014 | 0.27 | 0.06 | -3.92 | -0.29 | -8.60 | -0.39 | -1.62 |
| 2015 | 0.98 | 2.06 | -1.66 | 2.23 | -5.43 | -0.39 | -1.26 |
| 2016 | 0.64 | 1.45 | -2.66 | 2.36 | -5.38 | 1.26 | -0.22 |
| 2017 | 0.76 | 0.85 | -4.15 | 1.56 | -8.57 | 0.22 | -1.07 |
| 2018 | 0.40 | 1.74 | -2.98 | 2.13 | -7.70 | 0.24 | -1.05 |
| 2019 | -0.39 | -0.44 | -4.65 | -1.05 | -9.72 | 1.62 | 0.34 |
| 2020 | 0.64 | 2.24 | 1.09 | 1.34 | -1.35 | 1.01 | 0.60 |
| 2021 | -0.09 | 0.67 | -1.67 | 0.48 | -4.40 | 0.82 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.18

- Top 1% of name-days: 62% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 3.92% against 3.91%).
- Against the market: long side 2.09% a year (Sharpe 1.17), short side 1.82% (Sharpe 1.11; positive = its names lagged the market); long share 53%. Raw: long 9.97%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.30% | 1.04 | 0.34 |
| mid | 40% | 1.56% | 1.10 | 0.34 |
| high | 27% | 1.06% | 0.77 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.043% | -1.1% | 2328 |
| GME@2004-01-02 | GME | -0.037% | -0.9% | 2285 |
| ZAGG@2009-11-10 | ZAGG | 0.036% | 0.9% | 1087 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| INSM@2004-01-02 | INSM | 0.032% | 0.8% | 2055 |
| THC@2004-01-02 | THC | 0.030% | 0.8% | 2472 |
| GIII@2004-01-02 | GIII | 0.030% | 0.8% | 2517 |
| RAD@2004-01-02 | RAD | -0.029% | -0.7% | 1488 |
| AIMT@2015-08-06 |  | 0.029% | 0.7% | 936 |
| CD@2004-01-02 | CAR | -0.028% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00191 | 171.6% | 0.3280% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00150 | 199.7% | -0.3001% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00150 | 119.6% | 0.1795% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00154 | 110.5% | 0.1698% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00056 | 281.1% | -0.1560% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1486% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1482% | -0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00153 | 84.4% | 0.1294% | 0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00106 | 120.1% | -0.1276% | -0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00101 | 124.5% | 0.1262% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 2.55% against 2.55%).
- Against the market: long side 1.12% a year (Sharpe 0.80), short side 1.43% (Sharpe 1.08; positive = its names lagged the market); long share 44%. Raw: long 9.00%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.09% | 1.02 | 0.34 |
| mid | 38% | 0.97% | 0.77 | 0.34 |
| high | 19% | 0.49% | 0.45 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -0.036% | -1.4% | 1488 |
| GIII@2004-01-02 | GIII | 0.034% | 1.3% | 2517 |
| GME@2004-01-02 | GME | -0.032% | -1.2% | 2285 |
| ZAGG@2009-11-10 | ZAGG | 0.030% | 1.2% | 1087 |
| CVM@2004-01-02 | CVM | 0.029% | 1.2% | 588 |
| GBX@2004-01-02 | GBX | 0.028% | 1.1% | 2517 |
| IRBT@2005-11-09 | IRBT | 0.027% | 1.1% | 2517 |
| THC@2004-01-02 | THC | 0.027% | 1.1% | 2472 |
| ASPS@2009-08-10 | ASPS | -0.026% | -1.0% | 2223 |
| KRYS@2017-09-20 | KRYS | 0.026% | 1.0% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3115% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2445% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00134 | 124.5% | 0.1674% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1537% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1402% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1393% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00133 | 103.9% | -0.1382% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1177% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00098 | 119.6% | 0.1171% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00102 | 108.0% | 0.1099% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.32 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **7,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
