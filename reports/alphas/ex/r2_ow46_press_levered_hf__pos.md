# r2_ow46_press_levered_hf__pos

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; winning holders only in the numerator.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 18% / 13% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 1.17 |
| residual Sharpe after momentum and reversal | 1.23 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.18 |
| rank IC x 100 | 0.31 | 0.33 |
| IC t-stat | 3.31 | 3.00 |
| P&L t-stat, gross, unsmoothed | 3.68 | 3.76 |
| Sharpe, gross, best-net half-life | 0.65 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.23** | 0.06 | -0.06 | 0.02 |
| unsmoothed (h0) | 1.19 | 1.23 | 0.06 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.28 | 0.00 | -0.04 | 0.22 | 0.45 | -0.10 | 0.36 | 0.01 | -0.39 | -0.31 | -0.43 | -0.30 | 0.36 | 0.47 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 1.19 | -4.86% | 7.46% | 59.2% |
| 2 | -0.62 | 0.86 | -1.44% | 3.19% | 25.3% |
| 5 | -0.44 | 0.58 | -0.99% | 2.04% | 16.2% |
| 10 | -0.28 | 0.48 | -0.63% | 1.43% | 11.4% |
| 20 | -0.01 | 0.54 | -0.02% | 1.00% | 7.9% |
| 40 | 0.22 | 0.63 | 0.53% | 0.71% | 5.7% |
| 60 | 0.30 | 0.65 | 0.74% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.21 | 0.07 | 0.03 | 0.03 | 0.01 | 0.03 | 0.02 | 0.04 | -0.00 | 0.07 | 0.06 | 0.16 | 0.19 | 0.04 | 0.01 | 0.11 | 0.12 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.78 | -2.44 | 2.78 | -2.44 | 0.59 | -0.07 |
| 2013 | -0.31 | -0.93 | -7.06 | -0.93 | -7.06 | -0.29 | -0.92 |
| 2014 | 0.27 | 2.71 | -1.42 | 2.71 | -1.42 | 2.63 | 2.15 |
| 2015 | 1.06 | 2.21 | -1.01 | 2.21 | -1.01 | 0.68 | 0.43 |
| 2016 | 0.23 | 1.61 | -1.74 | 1.61 | -1.74 | -1.47 | -1.82 |
| 2017 | 0.18 | 1.81 | -1.88 | 1.81 | -1.88 | 1.17 | 0.75 |
| 2018 | 0.61 | 1.66 | -2.62 | 1.66 | -2.62 | 1.01 | 0.64 |
| 2019 | 0.63 | 1.74 | -1.54 | 1.74 | -1.54 | 1.06 | 0.59 |
| 2020 | -0.00 | -0.53 | -2.17 | -0.53 | -2.17 | 1.15 | 0.94 |
| 2021 | 0.27 | 1.10 | -2.24 | 1.10 | -2.24 | 0.32 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 58% of the gross P&L (18% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.78% against 2.84%).
- Against the market: long side 2.30% a year (Sharpe 0.99), short side 0.54% (Sharpe 0.34; positive = its names lagged the market); long share 81%. Raw: long 10.32%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.76% | 0.59 | 0.35 |
| mid | 42% | 1.18% | 0.94 | 0.33 |
| high | 32% | 0.90% | 0.78 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.081% | -2.9% | 2498 |
| ANAC@2010-11-24 |  | 0.079% | 2.8% | 550 |
| ZGNX@2010-11-23 | ZGNX | 0.073% | 2.6% | 1553 |
| INCY@2004-01-02 | INCY | 0.061% | 2.2% | 2498 |
| TRGP@2010-12-07 | TRGP | 0.059% | 2.1% | 2498 |
| ACOR@2006-02-10 | ACOR | 0.058% | 2.0% | 1917 |
| RUN@2015-08-05 | RUN | 0.055% | 1.9% | 1286 |
| AXSM@2015-11-19 | AXSM | 0.054% | 1.9% | 683 |
| AERI@2013-10-25 | AERI | 0.052% | 1.8% | 1700 |
| SOLR@2008-07-24 |  | -0.051% | -1.8% | 494 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.01365 | 55.9% | 0.7633% | 2.7% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | 0.01035 | 40.0% | 0.4136% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00205 | 172.2% | 0.3538% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00210 | 151.2% | 0.3182% | 1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00314 | -89.9% | -0.2820% | -1.0% | yes |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | 0.00606 | 45.1% | 0.2731% | 1.0% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00485 | 55.3% | 0.2680% | 0.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00288 | 87.7% | 0.2530% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00290 | -84.5% | -0.2451% | -0.9% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00198 | 120.1% | -0.2380% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.33 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **41,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
