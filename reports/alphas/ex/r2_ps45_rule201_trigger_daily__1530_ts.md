# r2_ps45_rule201_trigger_daily__1530_ts

Short the triggered names from the trigger (day t by 15:30, the restricted day ahead) through the first unrestricted day (age 1, not triggered again).

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.04** |
| Sharpe, gross, unsmoothed | 2.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.16 / 2.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.19 / 2.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 53% / 12% |
| rank IC (1 session ahead), mean | -0.0076 |
| IC information ratio, annualised | -0.92 |
| IC t-stat (Newey-West, 10 lags) | -3.00 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0130 / -1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.31 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -10.23 |
| annual return, net of 5 bps | 6.55% |
| daily turnover | 84.0% |
| cost-model cost a year | 112.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.94% / 18.31% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.04 | 1.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.04 | 1.85 |
| residual Sharpe after momentum and reversal | 2.16 | 2.03 |
| Sharpe, gross, returns clipped at ±30% | 2.19 | 2.00 |
| rank IC x 100 | -0.76 | 0.03 |
| IC t-stat | -3.00 | 0.15 |
| P&L t-stat, gross, unsmoothed | 6.31 | 5.85 |
| Sharpe, gross, best-net half-life | 2.04 | 1.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.77 | 0.89 |
| best-net half-life | 0 | 0 |
| style R² | 0.10 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.04 | **2.16** | -0.00 | -0.30 | 0.02 |
| unsmoothed (h0) | 2.04 | 2.16 | -0.00 | -0.30 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.13 | 0.03 | 0.05 | -0.11 | 0.00 | 0.23 | 0.01 | -0.05 | -0.02 | -0.02 | 0.03 | -0.05 | -0.00 | 0.10 | 1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.77 | 2.04 | 6.55% | 10.59% | 84.0% |
| 2 | 0.69 | 1.50 | 3.78% | 4.26% | 33.8% |
| 5 | 0.37 | 0.93 | 1.75% | 2.38% | 18.9% |
| 10 | 0.12 | 0.53 | 0.51% | 1.58% | 12.5% |
| 20 | -0.06 | 0.26 | -0.26% | 1.14% | 9.0% |
| 40 | -0.08 | 0.18 | -0.37% | 0.92% | 7.3% |
| 60 | -0.05 | 0.20 | -0.22% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.76 | -0.65 | -0.62 | -0.54 | -0.59 | -0.81 | -0.61 | -0.55 | -0.78 | -0.79 | -0.78 | -0.97 | -0.74 | -0.68 | -0.72 | -0.79 | -0.64 | -0.60 | -0.69 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.22 | 2.20 | 0.79 | 2.20 | 0.79 | 2.20 | 0.79 |
| 2013 | -1.18 | 2.96 | 1.68 | 2.96 | 1.68 | 2.96 | 1.68 |
| 2014 | -0.75 | 2.40 | 1.01 | 2.40 | 1.01 | 2.40 | 1.01 |
| 2015 | -1.50 | 4.22 | 2.84 | 4.22 | 2.84 | 4.22 | 2.84 |
| 2016 | 0.63 | -0.57 | -1.80 | -0.57 | -1.80 | -0.57 | -1.80 |
| 2017 | -0.12 | 2.70 | 1.44 | 2.70 | 1.44 | 2.70 | 1.44 |
| 2018 | -0.35 | 2.10 | 0.47 | 2.10 | 0.47 | 2.10 | 0.47 |
| 2019 | -0.39 | 2.25 | 0.96 | 2.25 | 0.96 | 2.25 | 0.96 |
| 2020 | -0.56 | 2.60 | 1.29 | 2.60 | 1.29 | 2.60 | 1.29 |
| 2021 | -2.19 | 0.58 | -0.31 | 0.58 | -0.31 | 0.58 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.04

- Top 1% of name-days: 81% of the gross P&L (53% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 2.19 (return a year 17.28% against 17.38%).
- Against the market: long side -0.94% a year (Sharpe -0.28), short side 18.31% (Sharpe 1.95; positive = its names lagged the market); long share -5%. Raw: long 6.66%, short 10.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 8.98% | 1.80 | 0.34 |
| mid | 36% | 6.28% | 1.20 | 0.34 |
| high | 12% | 2.11% | 0.48 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.651% | -3.7% | 2261 |
| BBIO@2019-06-27 | BBIO | 0.556% | 3.2% | 290 |
| I@2013-04-18 | I | 0.529% | 3.0% | 415 |
| OSTK@2004-01-02 | OSTK | 0.436% | 2.5% | 2113 |
| ZFGN@2014-06-19 | ZFGN | 0.384% | 2.2% | 246 |
| MGNX@2013-10-10 | MGNX | -0.325% | -1.9% | 1712 |
| HXM@2004-06-29 | HXM | 0.303% | 1.7% | 322 |
| IPOA@2017-09-29 | SPCE | 0.284% | 1.6% | 540 |
| SNTA@2007-02-06 | MDGL | 0.260% | 1.5% | 1295 |
| VHC@2007-12-26 | VHC | 0.257% | 1.5% | 808 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.09615 | -72.0% | 6.9210% | 4.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.06218 | 73.9% | -4.5921% | -2.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.02886 | 130.4% | -3.7644% | -2.2% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.06426 | -40.1% | 2.5781% | 1.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02894 | 74.1% | -2.1459% | -1.2% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.03096 | -60.6% | 1.8756% | 1.1% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | -0.09021 | -19.4% | 1.7492% | 1.0% |  |
| 2014-09-10 | NPSP@2004-01-02 | NPSP | -0.06709 | 25.1% | -1.6844% | -1.0% |  |
| 2019-06-11 | CBAY@2014-06-20 | CBAY | -0.03671 | -45.4% | 1.6685% | 1.0% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.02338 | 70.5% | -1.6477% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.69 | -0.61 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **47,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
