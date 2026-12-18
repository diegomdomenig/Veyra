# r2_nw4_overnight_news_gap_drift__neg_pre_h10

As __neg_pre_h21 held 10 sessions (short hold).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.43 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.35 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -461% / 36% / -73% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0079 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.34 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.19 | 0.19 |
| residual Sharpe after momentum and reversal | 0.43 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.32 |
| rank IC x 100 | -0.01 | -0.22 |
| IC t-stat | -0.02 | -0.44 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.68 |
| Sharpe, gross, best-net half-life | 0.36 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.36 | **0.43** | 0.02 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.27 | 0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.06 | 0.05 | -0.02 | -0.08 | 0.03 | 0.07 | 0.04 | -0.02 | -0.04 | -0.01 | 0.03 | -0.01 | 0.01 | 0.03 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.19 | -0.58% | 0.80% | 6.4% |
| 2 | -0.32 | 0.10 | -0.48% | 0.58% | 4.6% |
| 5 | -0.34 | 0.02 | -0.56% | 0.52% | 4.1% |
| 10 | 0.05 | 0.36 | 0.09% | 0.45% | 3.6% |
| 20 | -0.21 | 0.06 | -0.41% | 0.39% | 3.1% |
| 40 | -0.32 | -0.06 | -0.69% | 0.38% | 3.0% |
| 60 | -0.26 | 0.01 | -0.57% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.10 | -0.61 | -0.48 | -0.59 | -0.38 | -0.30 | -0.21 | -0.72 | 0.20 | 0.87 | 0.40 | 0.14 | 0.25 | 0.09 | -0.05 | 0.03 | 0.69 | 1.08 | 1.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.18 | -0.71 | 0.63 | -0.91 | -0.18 | -0.71 |
| 2013 | 0.67 | 0.09 | -0.19 | 0.90 | 0.63 | 0.09 | -0.19 |
| 2014 | 0.67 | 0.01 | -0.45 | -1.31 | -2.01 | 0.01 | -0.45 |
| 2015 | 0.98 | 0.95 | 0.54 | 0.22 | -0.60 | 0.95 | 0.54 |
| 2016 | -2.62 | 0.12 | -0.19 | -0.67 | -1.53 | 0.12 | -0.19 |
| 2017 | 0.80 | -0.89 | -1.17 | -0.26 | -0.80 | -0.89 | -1.17 |
| 2018 | 1.54 | 1.39 | 1.16 | 1.30 | 0.93 | 1.39 | 1.16 |
| 2019 | -0.89 | -1.86 | -2.11 | 0.39 | 0.11 | -1.86 | -2.11 |
| 2020 | 2.76 | 1.15 | 0.90 | -0.65 | -0.98 | 1.15 | 0.90 |
| 2021 | -3.91 | 1.08 | 0.81 | 1.46 | 0.81 | 1.08 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.36

- Top 1% of name-days: -461% of the gross P&L (36% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.59% against 0.64%).
- Against the market: long side -0.05% a year (Sharpe -0.05), short side 0.69% (Sharpe 0.33; positive = its names lagged the market); long share -7%. Raw: long 5.07%, short -4.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.13% | 0.14 | 0.09 |
| mid | -6% | -0.04% | -0.03 | 0.12 |
| high | 85% | 0.54% | 0.43 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.092% | -14.5% | 837 |
| MARA@2014-07-28 | MARA | -0.087% | -13.6% | 110 |
| ATRA@2014-10-16 | ATRA | -0.080% | -12.5% | 509 |
| AVII@2004-01-02 | SRPT | 0.077% | 12.2% | 784 |
| PCG@2004-01-02 | PCG | -0.076% | -11.9% | 960 |
| GBT@2015-08-12 | GBT | -0.072% | -11.4% | 432 |
| ONXX@2004-01-02 | ONXX | -0.071% | -11.1% | 261 |
| ASTM@2004-01-02 | VCEL | -0.069% | -10.8% | 280 |
| MWK@2019-06-12 | ATER | 0.066% | 10.4% | 23 |
| MNTA@2004-06-22 | MNTA | -0.063% | -9.9% | 850 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01514 | 51.7% | -0.7826% | -12.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01502 | 42.4% | -0.6370% | -10.0% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.01374 | 43.1% | -0.5918% | -9.3% |  |
| 2015-10-23 | P@2011-06-15 | P | -0.01632 | -35.4% | 0.5784% | 9.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00763 | 74.6% | -0.5694% | -9.0% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | -0.01464 | -38.8% | 0.5680% | 8.9% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.01578 | 34.5% | -0.5439% | -8.6% |  |
| 2018-10-31 | MAXR@2017-10-10 | MAXR | -0.01168 | -44.9% | 0.5248% | 8.3% |  |
| 2018-11-07 | CNDTw@2016-12-13 | CNDT | -0.01634 | -29.1% | 0.4762% | 7.5% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01290 | 33.9% | -0.4379% | -6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -404% of the gross P&L (44% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.18% against 0.25%).
- Against the market: long side -0.18% a year (Sharpe -0.26), short side 0.44% (Sharpe 0.29; positive = its names lagged the market); long share -71%. Raw: long 1.64%, short -1.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.01% | 0.02 | 0.03 |
| mid | 65% | 0.16% | 0.19 | 0.04 |
| high | 31% | 0.08% | 0.09 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.096% | -38.2% | 307 |
| ATRA@2014-10-16 | ATRA | -0.085% | -33.7% | 154 |
| SPPI@2004-01-02 | SPPI | 0.081% | 32.4% | 215 |
| PCG@2004-01-02 | PCG | 0.079% | 31.4% | 307 |
| MNTA@2004-06-22 | MNTA | -0.075% | -29.8% | 271 |
| ASTM@2004-01-02 | VCEL | -0.067% | -26.8% | 93 |
| CDNA@2014-07-17 | CDNA | 0.063% | 25.3% | 93 |
| ONXX@2004-01-02 | ONXX | -0.057% | -22.6% | 97 |
| MCRB@2015-06-26 | MCRB | 0.056% | 22.4% | 70 |
| MAXR@2017-10-10 | MAXR | 0.056% | 22.3% | 93 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01514 | 51.7% | -0.7826% | -31.2% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.01370 | -52.4% | 0.7176% | 28.6% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | -0.01470 | -38.8% | 0.5703% | 22.8% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.01251 | 43.1% | -0.5389% | -21.5% |  |
| 2018-10-31 | MAXR@2017-10-10 | MAXR | -0.01168 | -44.9% | 0.5248% | 20.9% |  |
| 2012-06-15 | ATPG@2004-01-02 | ATPG | -0.01457 | 29.8% | -0.4339% | -17.3% |  |
| 2018-01-12 | ATRA@2014-10-16 | ATRA | -0.01558 | 27.5% | -0.4291% | -17.1% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01211 | 33.9% | -0.4111% | -16.4% |  |
| 2014-11-07 | KMRT@2004-01-02 | SHLD | -0.01241 | 31.0% | -0.3853% | -15.4% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.01139 | -33.4% | 0.3809% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.01 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **45,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
