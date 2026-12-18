# r2_ow46_press_levered_hf__act_neg

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: ACT filers, losing holders only.

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -83% / 19% / -9% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.06 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.59 |
| residual Sharpe after momentum and reversal | 0.94 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.74 |
| rank IC x 100 | 0.20 | 0.59 |
| IC t-stat | 1.71 | 4.06 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.78 |
| Sharpe, gross, best-net half-life | 0.21 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.18 |
| best-net half-life | 20 | 10 |
| style R² | 0.13 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.94** | -0.10 | -0.14 | 0.05 |
| unsmoothed (h0) | 0.71 | 0.94 | -0.10 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.25 | 0.03 | -0.02 | -0.15 | -0.11 | 0.11 | -0.15 | 0.15 | 0.12 | 0.07 | 0.20 | 0.12 | -0.16 | 0.13 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.71 | -5.99% | 7.80% | 61.9% |
| 2 | -0.69 | 0.54 | -1.94% | 3.21% | 25.4% |
| 5 | -0.37 | 0.45 | -1.01% | 1.97% | 15.7% |
| 10 | -0.28 | 0.32 | -0.74% | 1.34% | 10.6% |
| 20 | -0.24 | 0.21 | -0.62% | 0.91% | 7.2% |
| 40 | -0.25 | 0.11 | -0.62% | 0.65% | 5.1% |
| 60 | -0.29 | 0.04 | -0.71% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.08 | 0.02 | 0.04 | -0.09 | -0.09 | -0.06 | 0.00 | -0.11 | -0.17 | -0.06 | -0.10 | -0.03 | -0.00 | -0.09 | -0.08 | -0.12 | -0.04 | -0.03 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.79 | -3.80 | 0.79 | -3.80 | 0.13 | -0.60 |
| 2013 | 0.38 | -0.79 | -5.61 | -0.79 | -5.61 | -0.67 | -1.44 |
| 2014 | 0.36 | 1.37 | -2.13 | 1.37 | -2.13 | 1.34 | 0.82 |
| 2015 | 0.43 | 1.45 | -1.12 | 1.45 | -1.12 | 1.02 | 0.49 |
| 2016 | 0.32 | 1.39 | -0.87 | 1.39 | -0.87 | 1.15 | 0.81 |
| 2017 | -0.70 | -0.61 | -4.29 | -0.61 | -4.29 | -0.92 | -1.40 |
| 2018 | 0.13 | -0.02 | -3.21 | -0.02 | -3.21 | 0.10 | -0.44 |
| 2019 | 0.62 | 1.10 | -1.74 | 1.10 | -1.74 | -1.57 | -2.11 |
| 2020 | 0.43 | 0.01 | -2.05 | 0.01 | -2.05 | -0.01 | -0.36 |
| 2021 | 0.15 | 1.82 | -0.26 | 1.82 | -0.26 | 0.59 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: -83% of the gross P&L (19% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.46% against 2.06%).
- Against the market: long side 0.77% a year (Sharpe 0.44), short side 1.29% (Sharpe 0.41; positive = its names lagged the market); long share 37%. Raw: long 8.62%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.13% | 0.70 | 0.38 |
| mid | 29% | 0.59% | 0.39 | 0.34 |
| high | 17% | 0.34% | 0.29 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.101% | -4.9% | 689 |
| FPRX@2013-09-18 | FPRX | -0.082% | -4.0% | 1149 |
| ITEK@2015-02-18 | RCKT | -0.065% | -3.2% | 478 |
| ZGNX@2010-11-23 | ZGNX | 0.065% | 3.2% | 1568 |
| CRC@2014-12-01 | CRC | 0.062% | 3.0% | 937 |
| MGNX@2013-10-10 | MGNX | -0.059% | -2.8% | 1736 |
| FLGT@2016-09-29 | FLGT | -0.058% | -2.8% | 437 |
| SXC@2011-07-21 | SXC | 0.058% | 2.8% | 1605 |
| KNDI@2008-03-18 | KNDI | 0.054% | 2.6% | 1002 |
| MBI@2004-01-02 | MBI | -0.053% | -2.6% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00612 | 170.8% | -1.0452% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00277 | 230.9% | -0.6397% | -3.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00649 | 83.4% | -0.5413% | -2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00361 | 120.1% | -0.4339% | -2.1% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00607 | 65.2% | -0.3954% | -1.9% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.00845 | 45.4% | -0.3832% | -1.9% |  |
| 2016-07-20 | ZFGN@2014-06-19 | ZFGN | -0.00478 | -52.0% | 0.2484% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00221 | 112.2% | -0.2479% | -1.2% |  |
| 2021-03-19 | CLVS@2011-11-16 | CLVS | -0.00490 | 47.7% | -0.2340% | -1.1% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | -0.00588 | 38.2% | -0.2245% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.27 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **42,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
