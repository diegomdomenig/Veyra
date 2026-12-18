# r2_ow67_13d_first_fast__small_act_h21

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; __small_act, H = 21.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.07 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.05 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 51% / 99% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -1.85% |
| daily turnover | 6.7% |
| cost-model cost a year | 6.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.47% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.10 |
| best-gross half-life | 2 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.19 |
| residual Sharpe after momentum and reversal | -0.07 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.18 |
| rank IC x 100 | 0.67 | -0.23 |
| IC t-stat | 2.50 | -1.39 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.63 |
| Sharpe, gross, best-net half-life | -0.10 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.19 |
| best-net half-life | 10 | 20 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.09 | **-0.07** | -0.10 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.12 | -0.08 | -0.12 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | -0.07 | 0.02 | -0.05 | 0.02 | -0.06 | -0.01 | -0.03 | 0.04 | -0.01 | -0.00 | 0.01 | 0.02 | 0.04 | 0.02 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.12 | -2.96% | 1.64% | 13.0% |
| 2 | -0.26 | -0.09 | -2.39% | 1.30% | 10.3% |
| 5 | -0.28 | -0.13 | -2.38% | 1.08% | 8.6% |
| 10 | -0.25 | -0.10 | -1.85% | 0.84% | 6.7% |
| 20 | -0.28 | -0.14 | -1.81% | 0.64% | 5.1% |
| 40 | -0.31 | -0.17 | -1.69% | 0.52% | 4.2% |
| 60 | -0.29 | -0.14 | -1.45% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.59 | 0.55 | 0.57 | 0.55 | 0.61 | 0.59 | 0.60 | 0.68 | 0.81 | 0.71 | 0.74 | 0.73 | 0.71 | 0.80 | 0.78 | 0.80 | 0.83 | 0.78 | 0.72 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.73 | -1.01 | -1.21 | -0.89 | -1.13 | -0.72 | -0.92 |
| 2013 | 0.89 | 0.12 | -0.11 | 0.47 | 0.18 | -0.34 | -0.49 |
| 2014 | 1.19 | 1.37 | 1.21 | 1.42 | 1.23 | 0.85 | 0.66 |
| 2015 | 0.22 | 1.41 | 1.22 | 1.04 | 0.81 | 1.17 | 1.00 |
| 2016 | -0.61 | -0.14 | -0.30 | 0.01 | -0.21 | 0.81 | 0.71 |
| 2017 | 0.60 | -1.09 | -1.23 | -0.60 | -0.76 | -0.94 | -1.10 |
| 2018 | -0.03 | -0.88 | -1.03 | -0.73 | -0.92 | -1.37 | -1.50 |
| 2019 | 1.19 | -0.79 | -0.99 | -2.17 | -2.39 | -0.97 | -1.11 |
| 2020 | 1.83 | 0.13 | 0.03 | 0.10 | -0.03 | -0.13 | -0.24 |
| 2021 | 1.91 | -0.22 | -0.45 | -0.41 | -0.65 | 0.71 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.09

- Top 1% of name-days: -158% of the gross P&L (51% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.43% against -0.87%).
- Against the market: long side -0.33% a year (Sharpe -0.04), short side -0.55% (Sharpe -0.17; positive = its names lagged the market); long share 38%. Raw: long 5.74%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | -0.92% | -0.13 | 0.36 |
| mid | -30% | 0.26% | 0.04 | 0.31 |
| high | 24% | -0.20% | -0.12 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WGO@2004-01-02 | WGO | 1.712% | -197.3% | 1779 |
| PDX@2004-01-02 | MD | -1.486% | 171.3% | 2169 |
| NCS@2004-01-02 | CNR | -1.131% | 130.3% | 625 |
| AXON@2015-06-11 | AXON | -0.983% | 113.3% | 167 |
| TROX@2012-06-18 | TROX | -0.925% | 106.6% | 1502 |
| CBEY@2005-11-02 |  | 0.850% | -98.0% | 526 |
| EGRX@2014-02-12 | EGRX | 0.759% | -87.6% | 1477 |
| DGIT@2004-01-02 |  | -0.571% | 65.8% | 420 |
| FPTB@2004-01-02 | BANC | 0.482% | -55.6% | 1224 |
| NSI@2004-05-11 |  | 0.436% | -50.2% | 1563 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.20858 | 38.6% | 8.0429% | -92.8% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.32914 | -22.2% | -7.3035% | 84.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.08995 | -73.9% | -6.6469% | 76.7% |  |
| 2018-11-07 | INFN@2007-06-07 | INFN | 0.16758 | -33.4% | -5.5951% | 64.6% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35795 | -15.5% | -5.5571% | 64.1% |  |
| 2020-04-08 | WGO@2004-01-02 | WGO | 0.35172 | 14.9% | 5.2488% | -60.6% |  |
| 2018-12-19 | NCS@2004-01-02 | NCS | 0.33784 | -14.3% | -4.8264% | 55.7% |  |
| 2018-12-20 | NCS@2004-01-02 | NCS | 0.33992 | -12.0% | -4.0757% | 47.0% |  |
| 2020-04-06 | WGO@2004-01-02 | WGO | 0.34465 | 11.0% | 3.7933% | -43.8% |  |
| 2020-03-19 | PDX@2004-01-02 | MD | 0.31587 | 11.2% | 3.5230% | -40.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -95% of the gross P&L (51% of the absolute contributions); top 10 names: 270%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.63% against -1.11%).
- Against the market: long side -1.24% a year (Sharpe -0.13), short side 0.11% (Sharpe 0.04; positive = its names lagged the market); long share 110%. Raw: long 4.77%, short -5.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | 0.39% | 0.06 | 0.34 |
| mid | 124% | -1.38% | -0.20 | 0.29 |
| high | 11% | -0.12% | -0.07 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.879% | 169.1% | 2052 |
| NCS@2004-01-02 | CNR | -1.426% | 128.3% | 596 |
| WGO@2004-01-02 | WGO | 1.342% | -120.7% | 1686 |
| TROX@2012-06-18 | TROX | -1.112% | 100.1% | 1431 |
| CBEY@2005-11-02 |  | 0.958% | -86.2% | 494 |
| AXON@2015-06-11 | AXON | -0.774% | 69.6% | 159 |
| IPOA@2017-09-29 | SPCE | -0.593% | 53.4% | 456 |
| EGRX@2014-02-12 | EGRX | 0.513% | -46.2% | 1400 |
| PRSP@2018-06-01 |  | -0.457% | 41.1% | 403 |
| VLCCF@2004-01-02 | VLCCF | 0.432% | -38.9% | 575 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.23707 | 38.6% | 9.1414% | -82.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.10038 | -73.9% | -7.4179% | 66.8% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 50.1% |  |
| 2018-11-07 | INFN@2007-06-07 | INFN | 0.16268 | -33.4% | -5.4315% | 48.9% |  |
| 2020-04-08 | WGO@2004-01-02 | WGO | 0.35199 | 14.9% | 5.2528% | -47.3% |  |
| 2018-12-19 | NCS@2004-01-02 | NCS | 0.34334 | -14.3% | -4.9048% | 44.2% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | 41.7% |  |
| 2018-12-20 | NCS@2004-01-02 | NCS | 0.34393 | -12.0% | -4.1239% | 37.2% |  |
| 2015-11-13 | EROS@2013-11-13 | EROS | 0.20043 | -20.4% | -4.0988% | 36.9% |  |
| 2020-03-16 | PDX@2004-01-02 | MD | 0.36851 | -11.0% | -4.0425% | 36.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.52 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **55,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
