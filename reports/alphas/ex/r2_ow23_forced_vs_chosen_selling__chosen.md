# r2_ow23_forced_vs_chosen_selling__chosen

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); chosen leg alone: -CS (short the chosen sales).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.13** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.05 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.10 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 831% / 16% / 154% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.95 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.13 | -0.03 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.18 | -0.05 |
| residual Sharpe after momentum and reversal | -0.05 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.02 |
| rank IC x 100 | -0.21 | -0.15 |
| IC t-stat | -2.95 | -2.08 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.15 |
| Sharpe, gross, best-net half-life | -0.13 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.13 | **-0.05** | 0.02 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.18 | -0.11 | 0.03 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.07 | -0.11 | 0.09 | -0.31 | 0.08 | 0.19 | -0.06 | 0.07 | 0.12 | 0.02 | 0.06 | 0.01 | -0.12 | 0.17 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.18 | -1.22% | 0.71% | 5.6% |
| 2 | -0.77 | -0.23 | -1.13% | 0.54% | 4.3% |
| 5 | -0.67 | -0.18 | -0.99% | 0.48% | 3.8% |
| 10 | -0.59 | -0.13 | -0.87% | 0.44% | 3.5% |
| 20 | -0.56 | -0.13 | -0.83% | 0.39% | 3.1% |
| 40 | -0.53 | -0.13 | -0.80% | 0.35% | 2.8% |
| 60 | -0.51 | -0.13 | -0.78% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.20 | -0.21 | -0.20 | -0.19 | -0.17 | -0.15 | -0.14 | -0.13 | -0.13 | -0.11 | -0.12 | -0.11 | -0.09 | -0.09 | -0.10 | -0.12 | -0.15 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -1.20 | -1.74 | -0.60 | -1.41 | -1.52 | -2.00 |
| 2013 | -0.25 | -0.89 | -1.44 | 0.05 | -0.83 | -0.97 | -1.45 |
| 2014 | -0.32 | 0.69 | 0.18 | 0.34 | -0.45 | 0.12 | -0.32 |
| 2015 | -0.07 | 1.32 | 0.88 | 1.17 | 0.51 | 0.93 | 0.55 |
| 2016 | -0.25 | -0.35 | -0.88 | -0.27 | -1.06 | -0.07 | -0.54 |
| 2017 | -0.06 | -1.21 | -1.70 | -1.76 | -2.50 | -1.10 | -1.54 |
| 2018 | -0.22 | -0.02 | -0.55 | 1.11 | 0.35 | 0.15 | -0.31 |
| 2019 | 0.01 | -0.35 | -0.82 | -0.14 | -0.78 | -0.14 | -0.57 |
| 2020 | 0.05 | -0.13 | -0.44 | -1.05 | -1.49 | -0.20 | -0.47 |
| 2021 | -0.76 | 0.31 | -0.06 | -0.12 | -0.65 | 0.67 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.13

- Top 1% of name-days: 831% of the gross P&L (16% of the absolute contributions); top 10 names: 154%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.14% against -0.19%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side -0.21% (Sharpe -0.15; positive = its names lagged the market); long share 8%. Raw: long 7.86%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -338% | 0.63% | 0.52 | 0.34 |
| mid | 131% | -0.24% | -0.28 | 0.34 |
| high | 307% | -0.57% | -0.56 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | 35.8% | 2285 |
| CTRN@2005-05-18 | CTRN | -0.052% | 27.7% | 2517 |
| SAGE@2014-07-18 | SAGE | -0.045% | 24.4% | 1638 |
| ATI@2004-01-02 | ATI | -0.045% | 24.1% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.041% | 22.0% | 483 |
| MAXR@2017-10-10 | MAXR | 0.040% | -21.5% | 756 |
| EXAS@2004-01-02 | EXAS | -0.040% | 21.5% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.040% | 21.3% | 2517 |
| AVM@2004-01-02 |  | 0.037% | -19.7% | 2244 |
| TWOU@2014-03-28 | TWOU | -0.035% | 18.7% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00266 | 95.9% | -0.2549% | 13.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00147 | 172.2% | -0.2532% | 13.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00178 | 134.8% | -0.2394% | 12.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00236 | 96.0% | -0.2264% | 12.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00291 | 74.6% | -0.2173% | 11.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00236 | 87.3% | -0.2063% | 11.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00323 | -63.6% | 0.2056% | -11.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.1987% | -10.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00285 | 68.1% | -0.1941% | 10.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00206 | -89.9% | 0.1854% | -10.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 710% of the gross P&L (17% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.29% against -0.26%).
- Against the market: long side -0.20% a year (Sharpe -0.28), short side -0.11% (Sharpe -0.08; positive = its names lagged the market); long share 63%. Raw: long 7.68%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -242% | 0.63% | 0.52 | 0.33 |
| mid | 75% | -0.20% | -0.23 | 0.34 |
| high | 267% | -0.70% | -0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | 26.1% | 2285 |
| CCXI@2012-02-08 | CCXI | -0.054% | 20.8% | 483 |
| NNBR@2004-02-06 | NNBR | 0.047% | -18.0% | 1153 |
| ATI@2004-01-02 | ATI | -0.043% | 16.6% | 2517 |
| TWOU@2014-03-28 | TWOU | -0.043% | 16.4% | 1595 |
| OSTK@2004-01-02 | OSTK | 0.043% | -16.3% | 2181 |
| EB@2018-09-20 | EB | -0.042% | 16.0% | 568 |
| EROS@2013-11-13 | EROS | -0.041% | 15.8% | 963 |
| CTRN@2005-05-18 | CTRN | -0.041% | 15.7% | 2517 |
| AVM@2004-01-02 |  | 0.040% | -15.4% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00298 | 96.0% | -0.2859% | 10.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00273 | -89.9% | 0.2449% | -9.4% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00273 | 87.3% | -0.2379% | 9.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00169 | 134.8% | -0.2276% | 8.7% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00276 | 81.6% | -0.2254% | 8.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00278 | 74.6% | -0.2075% | 7.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00282 | 68.1% | -0.1920% | 7.4% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00289 | -63.6% | 0.1841% | -7.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00274 | 65.2% | -0.1788% | 6.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00277 | 60.8% | -0.1683% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.15 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **23,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
