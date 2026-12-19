# r2_an52_pt_batch_relative__u_small

As u, ranks 1,001-2,000 only.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 17% / 48% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 4.47% |
| daily turnover | 11.0% |
| cost-model cost a year | 11.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.81% / 3.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.86 |
| residual Sharpe after momentum and reversal | 0.62 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 1.01 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 2.89 | 3.14 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.68 |
| Sharpe, gross, best-net half-life | 0.70 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.68 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.62** | 0.07 | 0.21 | 0.01 |
| unsmoothed (h0) | 0.70 | 0.62 | 0.07 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.03 | -0.02 | 0.03 | 0.03 | 0.02 | -0.11 | 0.03 | -0.02 | -0.07 | -0.04 | -0.07 | -0.04 | 0.04 | 0.02 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.70 | 3.89% | 2.17% | 17.2% |
| 2 | 0.51 | 0.70 | 4.47% | 1.38% | 11.0% |
| 5 | 0.48 | 0.65 | 3.91% | 1.10% | 8.7% |
| 10 | 0.37 | 0.53 | 2.62% | 0.88% | 7.0% |
| 20 | 0.33 | 0.49 | 2.02% | 0.72% | 5.7% |
| 40 | 0.22 | 0.38 | 1.09% | 0.56% | 4.4% |
| 60 | 0.18 | 0.35 | 0.76% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.16 | 0.15 | 0.17 | 0.16 | 0.13 | 0.16 | 0.13 | 0.18 | 0.17 | 0.16 | 0.14 | 0.10 | 0.14 | 0.14 | 0.11 | 0.06 | 0.09 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.26 | -0.58 | -0.26 | -0.58 | -0.20 | -0.44 |
| 2013 | 0.09 | 1.13 | 0.73 | 1.13 | 0.73 | 1.10 | 0.84 |
| 2014 | -0.04 | -0.03 | -0.27 | -0.03 | -0.27 | 0.07 | -0.12 |
| 2015 | 0.01 | -0.64 | -0.96 | -0.64 | -0.96 | -0.18 | -0.36 |
| 2016 | 0.25 | 0.68 | 0.43 | 0.68 | 0.43 | 0.37 | 0.20 |
| 2017 | -0.18 | 0.70 | 0.56 | 0.70 | 0.56 | 0.76 | 0.67 |
| 2018 | -0.00 | 0.35 | 0.04 | 0.35 | 0.04 | 1.10 | 0.88 |
| 2019 | 0.40 | 2.31 | 2.00 | 2.31 | 2.00 | 1.81 | 1.60 |
| 2020 | 0.51 | 2.07 | 1.73 | 2.07 | 1.73 | 1.68 | 1.44 |
| 2021 | 0.04 | 1.12 | 0.70 | 1.12 | 0.70 | 0.85 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 31% of the gross P&L (17% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 5.52% against 6.27%).
- Against the market: long side 3.21% a year (Sharpe 0.34), short side 3.06% (Sharpe 0.36; positive = its names lagged the market); long share 51%. Raw: long 9.84%, short -3.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 2.76% | 0.44 | 0.30 |
| mid | 61% | 3.84% | 0.61 | 0.44 |
| high | -5% | -0.34% | -0.10 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 1.801% | 28.7% | 343 |
| WLL@2004-01-02 | WLL | -1.224% | -19.5% | 545 |
| ADXS@2013-10-17 | ADXS | 0.814% | 13.0% | 40 |
| OAS@2010-06-17 | OAS | 0.624% | 10.0% | 375 |
| LPI@2011-12-15 | LPI | 0.614% | 9.8% | 278 |
| DNR@2004-01-02 | DNR | -0.495% | -7.9% | 77 |
| NMBL@2013-12-13 | NMBL | -0.491% | -7.8% | 25 |
| ACOR@2006-02-10 | ACOR | 0.463% | 7.4% | 304 |
| CLVS@2011-11-16 | CLVS | 0.451% | 7.2% | 284 |
| PVA@2004-01-02 | PVA | 0.443% | 7.1% | 194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.11661 | 119.6% | 13.9478% | 22.3% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.08773 | -50.7% | -4.4491% | -7.1% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | 0.15263 | 26.6% | 4.0615% | 6.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03502 | 87.0% | -3.0464% | -4.9% |  |
| 2018-02-06 | BKHM@2004-09-20 | OCLR | 0.13346 | 20.9% | 2.7873% | 4.5% |  |
| 2018-09-10 | ACOR@2006-02-10 | ACOR | -0.11363 | -24.5% | 2.7842% | 4.4% |  |
| 2014-03-26 | FRAN@2011-07-22 | FRAN | 0.13932 | -17.5% | -2.4377% | -3.9% |  |
| 2015-09-11 | FNSR@2004-01-02 | FNSR | -0.13135 | -18.4% | 2.4227% | 3.9% |  |
| 2016-09-28 | OAS@2010-06-17 | OAS | 0.17107 | 13.8% | 2.3666% | 3.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.02096 | 106.0% | 2.2217% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.03 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **93,263**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
