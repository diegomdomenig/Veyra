# r2_an52_pt_batch_relative__small

As main, ranks 1,001-2,000 only.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.71 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 28% / 55% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0104 / 2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 2.65% |
| daily turnover | 2.8% |
| cost-model cost a year | 2.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.00% / 0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.79 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.68 | 0.73 |
| residual Sharpe after momentum and reversal | 0.75 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.79 |
| rank IC x 100 | 0.19 | 0.17 |
| IC t-stat | 2.48 | 2.22 |
| P&L t-stat, gross, unsmoothed | 1.95 | 2.30 |
| Sharpe, gross, best-net half-life | 0.74 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.70 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.75** | 0.09 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.68 | 0.65 | 0.09 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | 0.01 | 0.01 | 0.03 | -0.11 | 0.12 | 0.04 | 0.06 | 0.03 | -0.08 | -0.03 | -0.06 | -0.01 | 0.05 | 0.04 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.68 | 2.43% | 0.94% | 7.5% |
| 2 | 0.62 | 0.75 | 3.22% | 0.60% | 4.7% |
| 5 | 0.60 | 0.71 | 2.82% | 0.44% | 3.5% |
| 10 | 0.63 | 0.74 | 2.65% | 0.36% | 2.8% |
| 20 | 0.42 | 0.52 | 1.62% | 0.29% | 2.3% |
| 40 | 0.39 | 0.49 | 1.45% | 0.26% | 2.0% |
| 60 | 0.39 | 0.48 | 1.42% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.21 | 0.17 | 0.21 | 0.17 | 0.16 | 0.13 | 0.12 | 0.12 | 0.13 | 0.20 | 0.13 | 0.11 | 0.16 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.53 | 1.40 | 1.03 | 0.82 | 0.90 | 0.78 |
| 2013 | 0.20 | 1.14 | 0.92 | 1.39 | 1.09 | 2.33 | 2.17 |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | 0.36 | 0.80 | 0.67 | 1.16 | 0.99 | 0.79 | 0.72 |
| 2020 | 0.23 | 1.70 | 1.46 | 1.39 | 1.03 | 1.37 | 1.18 |
| 2021 | 0.20 | -0.15 | -0.42 | -0.16 | -0.56 | -0.08 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 62% of the gross P&L (28% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 3.35% against 3.90%).
- Against the market: long side 3.87% a year (Sharpe 0.71), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 8.25%, short -4.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 2.42% | 0.65 | 0.13 |
| mid | 25% | 0.99% | 0.26 | 0.18 |
| high | 13% | 0.49% | 0.21 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.826% | 21.2% | 614 |
| MUR@2004-01-02 | MUR | -0.728% | -18.7% | 485 |
| PI@2016-07-21 | PI | 0.578% | 14.8% | 492 |
| RDUS@2014-06-06 | RDUS | -0.473% | -12.1% | 465 |
| SAGE@2014-07-18 | SAGE | 0.471% | 12.1% | 465 |
| BODY@2010-10-15 | BODY | 0.464% | 11.9% | 195 |
| MMR@2004-01-02 | MMR | 0.454% | 11.6% | 30 |
| ABFS@2004-01-02 | ARCB | 0.446% | 11.4% | 540 |
| PVA@2004-01-02 | PVA | 0.442% | 11.3% | 120 |
| ICHR@2016-12-09 | ICHR | -0.348% | -8.9% | 492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.05377 | 87.0% | 4.6780% | 12.0% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.08693 | -48.2% | 4.1925% | 10.8% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.07515 | -48.6% | 3.6519% | 9.4% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | 0.08989 | -34.6% | -3.1065% | -8.0% |  |
| 2013-05-06 | ABFS@2004-01-02 | ABFS | 0.07794 | 39.6% | 3.0880% | 7.9% |  |
| 2012-05-21 | PVA@2004-01-02 | PVA | 0.12387 | 17.2% | 2.1331% | 5.5% |  |
| 2020-03-16 | SAGE@2014-07-18 | SAGE | -0.10091 | -20.8% | 2.0976% | 5.4% |  |
| 2012-12-13 | RIGL@2004-01-02 | RIGL | 0.05706 | -34.6% | -1.9765% | -5.1% |  |
| 2019-10-23 | LAD@2004-01-02 | LAD | 0.10580 | 17.3% | 1.8290% | 4.7% |  |
| 2020-03-12 | SAGE@2014-07-18 | SAGE | -0.09720 | -18.0% | 1.7487% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 84% of the gross P&L (16% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.99% against 3.46%).
- Against the market: long side 3.88% a year (Sharpe 0.68), short side -0.42% (Sharpe -0.08; positive = its names lagged the market); long share 112%. Raw: long 8.16%, short -4.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.58% | 0.45 | 0.13 |
| mid | 36% | 1.24% | 0.29 | 0.17 |
| high | 18% | 0.64% | 0.26 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.672% | 19.4% | 491 |
| MMR@2004-01-02 | MMR | 0.596% | 17.2% | 7 |
| MUR@2004-01-02 | MUR | -0.565% | -16.3% | 433 |
| RDUS@2014-06-06 | RDUS | -0.526% | -15.2% | 152 |
| SAGE@2014-07-18 | SAGE | 0.519% | 15.0% | 234 |
| SPWRA@2008-09-30 | SPWR | 0.425% | 12.3% | 142 |
| HERO@2005-10-27 | HERO | 0.365% | 10.5% | 13 |
| BRY@2018-07-26 | BRY | 0.362% | 10.5% | 16 |
| PI@2016-07-21 | PI | 0.341% | 9.9% | 242 |
| ICHR@2016-12-09 | ICHR | -0.339% | -9.8% | 157 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.07080 | 87.0% | 6.1593% | 17.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.07759 | -48.2% | 3.7418% | 10.8% |  |
| 2013-05-06 | ABFS@2004-01-02 | ABFS | 0.07598 | 39.6% | 3.0104% | 8.7% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | 0.07625 | -34.6% | -2.6353% | -7.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.03974 | -61.3% | -2.4343% | -7.0% |  |
| 2012-05-21 | PVA@2004-01-02 | PVA | 0.13765 | 17.2% | 2.3704% | 6.9% |  |
| 2020-03-10 | WPXw@2011-12-12 | WPX | 0.09938 | 23.3% | 2.3152% | 6.7% |  |
| 2020-03-12 | SAGE@2014-07-18 | SAGE | -0.11596 | -18.0% | 2.0861% | 6.0% |  |
| 2012-12-13 | RIGL@2004-01-02 | RIGL | 0.05919 | -34.6% | -2.0502% | -5.9% |  |
| 2020-03-16 | SAGE@2014-07-18 | SAGE | -0.09652 | -20.8% | 2.0063% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.33 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **93,081**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
