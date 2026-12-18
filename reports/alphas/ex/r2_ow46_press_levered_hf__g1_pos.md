# r2_ow46_press_levered_hf__g1_pos

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; all HF filers, winning holders only.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.28 / 1.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 18% / 11% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.81 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / 0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 1.15 |
| residual Sharpe after momentum and reversal | 1.28 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.15 |
| rank IC x 100 | 0.39 | 0.36 |
| IC t-stat | 3.93 | 3.19 |
| P&L t-stat, gross, unsmoothed | 3.89 | 3.76 |
| Sharpe, gross, best-net half-life | 0.65 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **1.28** | 0.07 | -0.07 | 0.03 |
| unsmoothed (h0) | 1.24 | 1.28 | 0.07 | -0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.28 | 0.02 | -0.05 | 0.22 | 0.48 | -0.09 | 0.38 | 0.02 | -0.39 | -0.33 | -0.46 | -0.32 | 0.36 | 0.51 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 1.24 | -4.57% | 7.43% | 59.0% |
| 2 | -0.44 | 0.95 | -1.09% | 3.18% | 25.2% |
| 5 | -0.32 | 0.63 | -0.77% | 2.03% | 16.1% |
| 10 | -0.19 | 0.52 | -0.45% | 1.43% | 11.3% |
| 20 | 0.06 | 0.57 | 0.15% | 0.99% | 7.9% |
| 40 | 0.27 | 0.64 | 0.69% | 0.71% | 5.6% |
| 60 | 0.33 | 0.65 | 0.90% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.22 | 0.11 | 0.09 | 0.05 | 0.04 | 0.06 | 0.01 | 0.04 | 0.01 | 0.08 | 0.04 | 0.13 | 0.16 | 0.03 | -0.04 | 0.10 | 0.08 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 3.03 | -1.95 | 3.03 | -1.95 | 0.63 | 0.00 |
| 2013 | -0.28 | -0.87 | -6.62 | -0.87 | -6.62 | -0.32 | -0.90 |
| 2014 | 0.45 | 2.84 | -1.11 | 2.84 | -1.11 | 2.43 | 2.02 |
| 2015 | 0.99 | 1.91 | -1.07 | 1.91 | -1.07 | 0.93 | 0.70 |
| 2016 | 0.23 | 1.94 | -1.15 | 1.94 | -1.15 | -1.61 | -1.95 |
| 2017 | 0.35 | 2.10 | -1.44 | 2.10 | -1.44 | 1.41 | 1.01 |
| 2018 | 0.74 | 1.64 | -2.58 | 1.64 | -2.58 | 0.84 | 0.51 |
| 2019 | 0.75 | 2.09 | -1.11 | 2.09 | -1.11 | 1.45 | 1.03 |
| 2020 | 0.09 | -0.62 | -2.18 | -0.62 | -2.18 | 1.07 | 0.87 |
| 2021 | 0.35 | 1.02 | -2.17 | 1.02 | -2.17 | -0.07 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 57% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.02% against 3.11%).
- Against the market: long side 2.32% a year (Sharpe 0.97), short side 0.78% (Sharpe 0.49; positive = its names lagged the market); long share 75%. Raw: long 10.34%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.96% | 0.75 | 0.35 |
| mid | 43% | 1.34% | 1.03 | 0.34 |
| high | 26% | 0.82% | 0.69 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.084% | 2.7% | 1553 |
| ANAC@2010-11-24 |  | 0.076% | 2.4% | 550 |
| SOLR@2008-07-24 |  | -0.074% | -2.4% | 494 |
| PCG@2004-01-02 | PCG | -0.064% | -2.1% | 2498 |
| INCY@2004-01-02 | INCY | 0.059% | 1.9% | 2498 |
| IMMU@2004-01-02 |  | 0.053% | 1.7% | 909 |
| EBIX@2004-01-02 | EBIX | 0.052% | 1.7% | 2498 |
| TRGP@2010-12-07 | TRGP | 0.052% | 1.7% | 2498 |
| RUN@2015-08-05 | RUN | 0.052% | 1.7% | 1286 |
| AVII@2004-01-02 | SRPT | 0.048% | 1.6% | 2302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01054 | 55.9% | 0.5893% | 1.9% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.00992 | 40.0% | 0.3962% | 1.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | 0.00634 | -55.0% | -0.3490% | -1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3335% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2989% | 1.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00298 | -89.9% | -0.2681% | -0.9% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00513 | -51.9% | -0.2657% | -0.9% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00582 | 45.1% | 0.2620% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00210 | 120.1% | -0.2517% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.38 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **42,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
