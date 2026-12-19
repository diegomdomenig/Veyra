# r2_fq86_fscore__cont_fresh

__cont only in the 63 sessions after the filing that revealed it.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -208% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 2.50 |
| IC t-stat (Newey-West, 10 lags) | 7.49 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.03 |
| residual Sharpe after momentum and reversal | 0.22 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.17 |
| rank IC x 100 | 0.61 | 0.73 |
| IC t-stat | 7.49 | 6.47 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.08 |
| Sharpe, gross, best-net half-life | 0.32 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.28 |
| best-net half-life | 2 | 2 |
| style R² | 0.41 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.22** | 0.19 | 0.01 | 0.21 |
| unsmoothed (h0) | 0.38 | 0.22 | 0.19 | 0.01 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.18 | -0.16 | 0.03 | 0.00 | -0.13 | 0.38 | -0.02 | 0.10 | 0.22 | -0.09 | -0.15 | 0.31 | -0.08 | 0.19 | 0.41 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.38 | -0.22% | 0.69% | 5.5% |
| 2 | -0.09 | 0.32 | -0.16% | 0.50% | 4.0% |
| 5 | -0.13 | 0.23 | -0.23% | 0.41% | 3.2% |
| 10 | -0.17 | 0.16 | -0.31% | 0.35% | 2.8% |
| 20 | -0.18 | 0.13 | -0.32% | 0.31% | 2.5% |
| 40 | -0.15 | 0.16 | -0.26% | 0.29% | 2.3% |
| 60 | -0.11 | 0.19 | -0.20% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.58 | 0.56 | 0.55 | 0.55 | 0.53 | 0.52 | 0.51 | 0.49 | 0.48 | 0.47 | 0.46 | 0.45 | 0.45 | 0.44 | 0.43 | 0.42 | 0.42 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | -0.80 | -1.47 | -0.80 | -1.47 | -0.83 | -1.37 |
| 2013 | 0.42 | -0.48 | -1.25 | -0.48 | -1.25 | -0.56 | -1.18 |
| 2014 | 0.92 | 1.43 | 0.76 | 1.43 | 0.76 | 1.20 | 0.67 |
| 2015 | 0.84 | 1.15 | 0.61 | 1.15 | 0.61 | 1.06 | 0.61 |
| 2016 | 0.32 | -0.23 | -0.74 | -0.23 | -0.74 | -0.35 | -0.76 |
| 2017 | 1.00 | 0.81 | 0.29 | 0.81 | 0.29 | 0.62 | 0.20 |
| 2018 | 0.87 | 1.57 | 1.04 | 1.57 | 1.04 | 1.37 | 0.94 |
| 2019 | -0.15 | -2.76 | -3.39 | -2.76 | -3.39 | -2.64 | -3.14 |
| 2020 | 0.15 | -0.70 | -1.04 | -0.70 | -1.04 | -0.61 | -0.90 |
| 2021 | 1.26 | 2.83 | 2.47 | 2.83 | 2.47 | 2.72 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -208% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.99% against 0.73%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 78%. Raw: long 8.43%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.16% | 0.17 | 0.31 |
| mid | 53% | 0.38% | 0.40 | 0.34 |
| high | 25% | 0.18% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.061% | -8.4% | 2459 |
| AVII@2004-01-02 | SRPT | -0.058% | -8.0% | 2195 |
| NFLX@2004-01-02 | NFLX | -0.048% | -6.6% | 2445 |
| SPWRA@2008-09-30 | SPWR | 0.046% | 6.3% | 2236 |
| NBIX@2004-01-02 | NBIX | -0.045% | -6.2% | 2340 |
| FLGT@2016-09-29 | FLGT | 0.044% | 6.1% | 422 |
| CREE@2004-01-02 | WOLF | -0.044% | -6.1% | 2312 |
| MED@2004-01-02 | MED | 0.043% | 6.0% | 2224 |
| ABMD@2004-01-02 | ABMD | 0.043% | 5.9% | 2287 |
| X@2004-01-02 | X | -0.041% | -5.7% | 2373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00130 | 199.7% | -0.2597% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00128 | 171.6% | -0.2203% | -3.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00257 | 66.2% | 0.1703% | 2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00182 | -92.8% | 0.1688% | 2.3% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00060 | 281.1% | -0.1683% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00184 | 87.7% | -0.1610% | -2.2% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00171 | 91.1% | 0.1562% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1493% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1492% | -2.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00168 | 81.1% | -0.1359% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.68 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **84,219**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
