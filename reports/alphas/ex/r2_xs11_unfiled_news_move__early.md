# r2_xs11_unfiled_news_move__early

No 8-K yet: the same moves with no 8-K in the return windows of k-2 .. k, -z[k] held 10 sessions from k+1 (knowable at k+1; not the catalogue's deadline test).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.43** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.36 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.35 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 44% / -3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 1.66% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.64 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.03 | -0.04 |
| residual Sharpe after momentum and reversal | 0.36 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.54 |
| rank IC x 100 | 0.06 | 0.04 |
| IC t-stat | 1.32 | 0.88 |
| P&L t-stat, gross, unsmoothed | -0.11 | -0.14 |
| Sharpe, gross, best-net half-life | 0.42 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.43 | **0.36** | -0.08 | 0.16 | 0.02 |
| unsmoothed (h0) | -0.03 | -0.19 | -0.01 | 0.45 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.14 | 0.10 | -0.10 | 0.02 | 0.09 | -0.11 | -0.11 | -0.05 | -0.09 | 0.04 | 0.09 | 0.05 | 0.05 | 0.01 | 0.06 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.03 | -6.50% | 5.96% | 47.3% |
| 2 | -0.25 | 0.26 | -1.72% | 3.26% | 25.9% |
| 5 | -0.01 | 0.42 | -0.07% | 2.16% | 17.2% |
| 10 | 0.06 | 0.43 | 0.27% | 1.46% | 11.6% |
| 20 | 0.11 | 0.42 | 0.40% | 0.94% | 7.4% |
| 40 | 0.10 | 0.39 | 0.33% | 0.66% | 5.2% |
| 60 | 0.07 | 0.34 | 0.22% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.03 | 0.07 | 0.06 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.08 | 0.06 | 0.05 | 0.03 | 0.04 | 0.02 | -0.00 | -0.01 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.64 | 0.18 | 0.73 | -0.09 | 0.27 | -0.14 |
| 2013 | -0.13 | -0.63 | -1.24 | 0.30 | -0.70 | -0.33 | -0.84 |
| 2014 | 0.36 | 1.81 | 1.41 | 0.06 | -0.79 | 1.71 | 1.44 |
| 2015 | 0.19 | -0.09 | -0.50 | -0.24 | -1.15 | -0.41 | -0.75 |
| 2016 | 0.09 | 0.92 | 0.55 | 0.45 | -0.22 | 1.10 | 0.78 |
| 2017 | 0.08 | -0.67 | -1.08 | -2.61 | -3.40 | -0.64 | -0.99 |
| 2018 | 0.07 | 1.32 | 0.96 | 1.07 | 0.40 | 1.61 | 1.28 |
| 2019 | 0.18 | 1.09 | 0.76 | 0.74 | 0.03 | 0.82 | 0.54 |
| 2020 | -0.20 | 0.67 | 0.39 | -1.47 | -1.98 | 0.87 | 0.61 |
| 2021 | 0.08 | -1.04 | -1.36 | 0.72 | 0.13 | -1.28 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.43

- Top 1% of name-days: 106% of the gross P&L (44% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.54% against 1.98%).
- Against the market: long side -0.14% a year (Sharpe -0.03), short side 2.09% (Sharpe 0.52; positive = its names lagged the market); long share -7%. Raw: long 7.66%, short -5.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.13% | -0.05 | 0.20 |
| mid | 12% | 0.23% | 0.07 | 0.30 |
| high | 95% | 1.87% | 0.68 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.305% | 15.4% | 1284 |
| MNK@2013-07-01 | MNK | -0.281% | -14.2% | 1257 |
| RIMM@2004-01-02 | BB | -0.245% | -12.4% | 2307 |
| SLP@2004-03-17 | SLP | -0.238% | -12.0% | 401 |
| QCOM@2004-01-02 | QCOM | 0.218% | 11.0% | 2145 |
| THLD@2005-02-04 | MTEM | -0.215% | -10.9% | 299 |
| ADXS@2013-10-17 | ADXS | 0.211% | 10.7% | 653 |
| YNDX@2011-05-24 | YNDX | -0.197% | -10.0% | 2219 |
| NVAX@2004-01-02 | NVAX | 0.190% | 9.6% | 707 |
| SGMO@2004-01-02 | SGMO | 0.190% | 9.6% | 1793 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00698 | 295.4% | 2.0623% | 10.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01903 | 87.0% | 1.6559% | 8.4% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | 0.03440 | -45.4% | -1.5623% | -7.9% |  |
| 2020-06-15 | SLP@2004-03-17 | SLP | -0.12919 | 11.9% | -1.5388% | -7.8% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.03571 | -41.8% | -1.4933% | -7.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.01495 | 88.3% | 1.3203% | 6.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.02979 | 43.1% | 1.2831% | 6.5% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.05393 | -21.1% | -1.1353% | -5.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01329 | 83.9% | 1.1152% | 5.6% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.03379 | -32.3% | -1.0930% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 100% of the gross P&L (14% of the absolute contributions); top 10 names: -104%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.79% against -0.30%).
- Against the market: long side -1.48% a year (Sharpe -0.21), short side 1.10% (Sharpe 0.17; positive = its names lagged the market); long share 388%. Raw: long 5.64%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 231% | -0.70% | -0.15 | 0.19 |
| mid | 707% | -2.14% | -0.37 | 0.29 |
| high | -838% | 2.53% | 0.50 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.602% | -199.3% | 146 |
| QCOM@2004-01-02 | QCOM | 0.498% | -164.7% | 296 |
| RETA@2016-05-26 | RETA | -0.452% | 149.4% | 53 |
| SLDB@2018-01-26 | SLDB | 0.446% | -147.6% | 10 |
| SSYS@2004-01-02 | SSYS | -0.425% | 140.8% | 119 |
| ADXS@2013-10-17 | ADXS | 0.424% | -140.4% | 98 |
| DVAX@2004-02-19 | DVAX | -0.407% | 134.7% | 68 |
| SGMO@2004-01-02 | SGMO | 0.401% | -132.6% | 89 |
| VRX@2004-01-02 | BHC | -0.389% | 128.6% | 296 |
| MNK@2013-07-01 | MNK | -0.384% | 127.0% | 160 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.04198 | 87.0% | 3.6519% | -121.0% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | 0.06799 | -48.5% | -3.2969% | 109.2% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.08905 | 35.4% | -3.1532% | 104.5% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | -0.11051 | 27.5% | -3.0421% | 100.8% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.10384 | -26.3% | 2.7297% | -90.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.03268 | 77.5% | 2.5339% | -84.0% |  |
| 2016-04-15 | RLYP@2013-11-15 | RLYP | -0.13101 | -15.9% | 2.0885% | -69.2% |  |
| 2019-06-03 | CY@2004-01-02 | CY | -0.08346 | 23.8% | -1.9904% | 65.9% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.04661 | -41.8% | -1.9488% | 64.6% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | 0.09600 | 19.5% | 1.8701% | -62.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.00 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **16,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
