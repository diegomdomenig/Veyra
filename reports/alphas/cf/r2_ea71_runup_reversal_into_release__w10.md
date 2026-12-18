# r2_ea71_runup_reversal_into_release__w10

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(10), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.87 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.59 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 15% / -5% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0086 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / -0.45% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.89 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | -0.29 | 0.13 |
| residual Sharpe after momentum and reversal | 0.87 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.89 |
| rank IC x 100 | -0.07 | 0.04 |
| IC t-stat | -0.46 | 0.19 |
| P&L t-stat, gross, unsmoothed | -0.51 | 0.22 |
| Sharpe, gross, best-net half-life | 0.58 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.45 |
| best-net half-life | 60 | 40 |
| style R² | 0.47 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.87** | -0.29 | 0.05 | 0.32 |
| unsmoothed (h0) | -0.29 | -0.33 | -0.05 | 0.37 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.28 | 0.02 | 0.03 | 0.12 | 0.26 | -0.56 | -0.06 | -0.15 | -0.29 | -0.11 | -0.16 | -0.33 | -0.20 | -0.10 | 0.47 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | -0.29 | -14.15% | 11.35% | 90.0% |
| 2 | -0.47 | 0.43 | -3.06% | 5.61% | 44.6% |
| 5 | -0.64 | 0.28 | -2.35% | 3.13% | 24.8% |
| 10 | -0.22 | 0.53 | -0.63% | 1.88% | 14.9% |
| 20 | -0.01 | 0.57 | -0.03% | 1.30% | 10.3% |
| 40 | 0.15 | 0.60 | 0.39% | 0.97% | 7.7% |
| 60 | 0.17 | 0.58 | 0.46% | 0.84% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | -0.11 | 0.22 | 0.24 | 0.07 | -0.11 | -0.18 | -0.10 | -0.21 | -0.17 | -0.09 | -0.12 | -0.06 | -0.05 | 0.06 | -0.05 | -0.07 | 0.05 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.12 | 1.11 | 0.74 | -1.30 | -2.50 | 1.07 | 0.73 |
| 2023 | -0.03 | -0.09 | -0.69 | 0.83 | -0.62 | -0.06 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: 94% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.54% against 1.61%).
- Against the market: long side 2.23% a year (Sharpe 1.51), short side -0.66% (Sharpe -0.35; positive = its names lagged the market); long share 142%. Raw: long 3.17%, short -1.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.17% | -0.13 | 0.33 |
| mid | 31% | 0.49% | 0.36 | 0.33 |
| high | 80% | 1.29% | 1.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LNTH@2015-06-25 | LNTH | -0.183% | -11.4% | 501 |
| AERI@2013-10-25 |  | 0.173% | 10.8% | 231 |
| CENX@2004-01-02 | CENX | -0.171% | -10.7% | 478 |
| CDLX@2018-02-09 | CDLX | -0.159% | -9.9% | 282 |
| LOB@2015-07-23 | LOB | -0.157% | -9.8% | 494 |
| SNTA@2007-02-06 | MDGL | 0.141% | 8.8% | 501 |
| IPOB@2020-06-18 | OPEN | 0.139% | 8.7% | 23 |
| IBP@2014-02-13 | IBP | 0.129% | 8.0% | 501 |
| GSL@2008-08-15 | GSL | 0.117% | 7.3% | 461 |
| SFIX@2017-11-17 | SFIX | -0.116% | -7.2% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00499 | -54.4% | 0.2718% | 8.5% |  |
| 2023-08-04 | IPOB@2020-06-18 | OPEN | -0.00743 | -26.3% | 0.1956% | 6.1% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00065 | 268.1% | 0.1750% | 5.5% |  |
| 2022-02-25 | CENX@2004-01-02 | CENX | -0.01442 | 11.1% | -0.1604% | -5.0% |  |
| 2022-03-01 | CENX@2004-01-02 | CENX | -0.01321 | 11.6% | -0.1527% | -4.8% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00176 | 81.8% | -0.1438% | -4.5% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00208 | 68.5% | 0.1425% | 4.5% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00253 | -54.8% | -0.1386% | -4.3% |  |
| 2022-03-02 | GSL@2008-08-15 | GSL | 0.01573 | 8.6% | 0.1356% | 4.2% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00336 | 39.1% | -0.1315% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -21% of the gross P&L (34% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -2.85% against -2.58%).
- Against the market: long side 2.95% a year (Sharpe 0.43), short side -5.53% (Sharpe -0.71; positive = its names lagged the market); long share -114%. Raw: long 7.83%, short -10.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | -2.46% | -0.44 | 0.28 |
| mid | -53% | 1.36% | 0.24 | 0.27 |
| high | 57% | -1.48% | -0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMAR@2018-04-27 | SMAR | 2.268% | -87.9% | 98 |
| SMTC@2004-01-02 | SMTC | -1.912% | 74.1% | 62 |
| ABM@2004-01-02 | ABM | -1.661% | 64.4% | 58 |
| ZS@2018-03-16 | ZS | -1.469% | 56.9% | 102 |
| PD@2019-04-11 | PD | 1.461% | -56.6% | 94 |
| MDB@2017-10-19 | MDB | 1.410% | -54.6% | 90 |
| NX@2008-04-24 | NX | -1.406% | 54.5% | 35 |
| PLAB@2004-01-02 | PLAB | -1.372% | 53.2% | 59 |
| CIEN@2004-01-02 | CIEN | -1.366% | 52.9% | 85 |
| PHR@2019-07-18 | PHR | 1.258% | -48.8% | 30 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-13 | PLAB@2004-01-02 | PLAB | -0.11773 | 21.3% | -2.5091% | 48.9% |  |
| 2022-09-09 | ZS@2018-03-16 | ZS | -0.11230 | 21.9% | -2.4571% | 47.9% |  |
| 2023-09-07 | PHR@2019-07-18 | PHR | -0.09752 | -22.1% | 2.1561% | -42.0% |  |
| 2023-03-30 | SMTC@2004-01-02 | SMTC | 0.08803 | -21.4% | -1.8806% | 36.7% |  |
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.10327 | 17.9% | -1.8484% | 36.0% |  |
| 2022-06-09 | SFIX@2017-11-17 | SFIX | 0.17373 | -10.5% | -1.8193% | 35.5% |  |
| 2022-06-08 | SMAR@2018-04-27 | SMAR | -0.26062 | -6.9% | 1.8111% | -35.3% |  |
| 2023-09-07 | VRNT@2004-01-02 | VRNT | 0.09273 | -19.4% | -1.8023% | 35.1% |  |
| 2022-12-08 | CIEN@2004-01-02 | CIEN | -0.08876 | 20.0% | -1.7714% | 34.5% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.05080 | -33.5% | 1.7003% | -33.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.20 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **5,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
