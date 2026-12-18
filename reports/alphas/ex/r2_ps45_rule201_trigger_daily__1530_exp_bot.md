# r2_ps45_rule201_trigger_daily__1530_exp_bot

__1530_exp, events in the less liquid half only.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.16** |
| Sharpe, gross, unsmoothed | 2.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.20 / 2.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.13 / 2.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 54% / 4% |
| rank IC (1 session ahead), mean | -0.0083 |
| IC information ratio, annualised | -1.00 |
| IC t-stat (Newey-West, 10 lags) | -2.59 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0171 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.99 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | -1.95 |
| Sharpe, net of the cost model ($100M) | -17.60 |
| annual return, net of 5 bps | 3.63% |
| daily turnover | 98.1% |
| cost-model cost a year | 211.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.63% / 16.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.16 | 1.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.16 | 1.97 |
| residual Sharpe after momentum and reversal | 2.20 | 2.10 |
| Sharpe, gross, returns clipped at ±30% | 2.13 | 1.95 |
| rank IC x 100 | -0.83 | -0.37 |
| IC t-stat | -2.59 | -1.63 |
| P&L t-stat, gross, unsmoothed | 6.99 | 6.35 |
| Sharpe, gross, best-net half-life | 2.16 | 1.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.75 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.16 | **2.20** | 0.08 | -0.14 | 0.01 |
| unsmoothed (h0) | 2.16 | 2.20 | 0.08 | -0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.03 | -0.00 | 0.03 | -0.03 | 0.06 | 0.07 | -0.01 | -0.02 | -0.02 | -0.03 | 0.03 | -0.04 | 0.00 | 0.02 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 2.16 | 3.63% | 12.36% | 98.1% |
| 2 | 0.23 | 1.05 | 1.17% | 3.93% | 31.2% |
| 5 | 0.23 | 0.80 | 0.90% | 1.92% | 15.2% |
| 10 | 0.09 | 0.53 | 0.30% | 1.23% | 9.7% |
| 20 | 0.14 | 0.49 | 0.43% | 0.87% | 6.9% |
| 40 | 0.17 | 0.48 | 0.53% | 0.71% | 5.7% |
| 60 | 0.19 | 0.48 | 0.59% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.83 | -0.61 | -0.69 | -0.68 | -0.88 | -1.01 | -0.59 | -0.60 | -0.40 | -0.26 | -0.65 | -0.68 | -0.64 | -0.88 | -0.67 | -0.62 | -0.56 | -0.29 | -0.54 | -0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.95 | 2.74 | 0.84 | 2.74 | 0.84 | 2.74 | 0.84 |
| 2013 | -0.49 | 1.76 | 0.33 | 1.76 | 0.33 | 1.76 | 0.33 |
| 2014 | -1.79 | 2.93 | 1.61 | 2.93 | 1.61 | 2.93 | 1.61 |
| 2015 | -2.14 | 4.05 | 2.33 | 4.05 | 2.33 | 4.05 | 2.33 |
| 2016 | 0.29 | 2.26 | 0.07 | 2.26 | 0.07 | 2.26 | 0.07 |
| 2017 | -0.90 | 2.96 | 1.13 | 2.96 | 1.13 | 2.96 | 1.13 |
| 2018 | -0.07 | 2.90 | 1.15 | 2.90 | 1.15 | 2.90 | 1.15 |
| 2019 | 0.09 | 1.55 | -0.20 | 1.55 | -0.20 | 1.55 | -0.20 |
| 2020 | -0.44 | 1.05 | -0.59 | 1.05 | -0.59 | 1.05 | -0.59 |
| 2021 | -2.42 | 0.08 | -1.39 | 0.08 | -1.39 | 0.08 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.16

- Top 1% of name-days: 91% of the gross P&L (54% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 2.13 (return a year 15.31% against 16.14%).
- Against the market: long side -0.63% a year (Sharpe -0.23), short side 16.77% (Sharpe 2.08; positive = its names lagged the market); long share -4%. Raw: long 3.69%, short 12.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 12.05% | 1.90 | 0.29 |
| mid | 28% | 4.55% | 0.98 | 0.21 |
| high | -3% | -0.46% | -0.30 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVEO@2010-03-12 | AVEO | 0.568% | 3.5% | 195 |
| TGI@2004-01-02 | TGI | -0.464% | -2.9% | 1555 |
| BE@2018-07-25 | BE | -0.377% | -2.3% | 360 |
| VHC@2007-12-26 | VHC | 0.350% | 2.2% | 446 |
| EJ@2007-08-08 |  | -0.313% | -1.9% | 435 |
| ZFGN@2014-06-19 | ZFGN | 0.302% | 1.9% | 198 |
| OSTK@2004-01-02 | OSTK | 0.261% | 1.6% | 1357 |
| GTT@2013-06-17 | GTT | -0.260% | -1.6% | 593 |
| EPE@2014-01-17 | EPE | 0.260% | 1.6% | 231 |
| CARA@2014-01-31 | CARA | 0.245% | 1.5% | 958 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.07269 | -49.6% | 3.6070% | 2.2% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.06354 | -50.7% | 3.2222% | 2.0% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.09448 | -32.3% | 3.0559% | 1.9% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.06424 | -45.4% | 2.9194% | 1.8% |  |
| 2020-05-27 | TGI@2004-01-02 | TGI | -0.09467 | 30.7% | -2.9036% | -1.8% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.08322 | 34.8% | -2.8990% | -1.8% |  |
| 2014-10-16 | NLNK@2011-11-11 | NLNK | -0.11078 | 25.3% | -2.8001% | -1.7% |  |
| 2014-09-18 | VHC@2007-12-26 | VHC | -0.09323 | -29.5% | 2.7529% | 1.7% |  |
| 2014-11-21 | EJ@2007-08-08 | EJ | -0.13315 | 17.2% | -2.2903% | -1.4% |  |
| 2019-11-27 | GTT@2013-06-17 | GTT | -0.08828 | 25.7% | -2.2651% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.57 | -0.84 |

## Trials

Trials in this window, every evaluation counted: **47,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
