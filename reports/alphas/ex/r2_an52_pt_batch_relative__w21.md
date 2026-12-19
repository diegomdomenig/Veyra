# r2_an52_pt_batch_relative__w21

As w5 over the last 21 sessions.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.72 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 32% / -1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.53 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0094 / 4.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.82% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.63% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.40 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.40 |
| residual Sharpe after momentum and reversal | 0.67 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.41 |
| rank IC x 100 | 0.25 | 0.22 |
| IC t-stat | 3.53 | 2.42 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.28 |
| Sharpe, gross, best-net half-life | 0.68 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.15 |
| best-net half-life | 5 | 0 |
| style R² | 0.27 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.71 | **0.67** | 0.42 | -0.08 | 0.23 |
| unsmoothed (h0) | 0.67 | 0.66 | 0.41 | -0.11 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.10 | 0.02 | -0.02 | -0.07 | 0.46 | 0.03 | 0.21 | 0.16 | -0.24 | -0.21 | -0.20 | -0.16 | 0.16 | 0.27 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.67 | 1.29% | 1.24% | 9.8% |
| 2 | 0.45 | 0.71 | 1.80% | 0.87% | 6.9% |
| 5 | 0.46 | 0.68 | 1.82% | 0.70% | 5.5% |
| 10 | 0.37 | 0.56 | 1.47% | 0.57% | 4.5% |
| 20 | 0.34 | 0.50 | 1.37% | 0.46% | 3.7% |
| 40 | 0.28 | 0.43 | 1.11% | 0.38% | 3.0% |
| 60 | 0.33 | 0.47 | 1.32% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.23 | 0.22 | 0.22 | 0.25 | 0.24 | 0.24 | 0.23 | 0.20 | 0.22 | 0.20 | 0.22 | 0.23 | 0.25 | 0.23 | 0.23 | 0.21 | 0.22 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.48 | -0.96 | -0.60 | -1.25 | -0.21 | -0.61 |
| 2013 | 0.04 | -0.25 | -0.74 | -0.11 | -0.75 | -0.15 | -0.55 |
| 2014 | 0.42 | 2.54 | 2.28 | 2.26 | 1.92 | 2.45 | 2.23 |
| 2015 | 0.50 | 1.71 | 1.63 | 1.75 | 1.65 | 1.96 | 1.90 |
| 2016 | -0.01 | -0.30 | -0.42 | -0.55 | -0.71 | -0.66 | -0.77 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.12 | 1.56 | 1.25 | 1.49 | 1.07 | 1.59 | 1.33 |
| 2019 | 0.12 | 0.57 | 0.25 | 0.78 | 0.35 | 0.22 | -0.04 |
| 2020 | 0.42 | 0.74 | 0.47 | 0.75 | 0.40 | 0.75 | 0.52 |
| 2021 | 0.55 | 0.33 | -0.02 | 0.44 | -0.03 | 0.28 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.71

- Top 1% of name-days: 54% of the gross P&L (32% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.88% against 2.85%).
- Against the market: long side 2.61% a year (Sharpe 0.64), short side 0.26% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 9.95%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.33% | 0.18 | 0.07 |
| mid | 28% | 0.81% | 0.39 | 0.17 |
| high | 60% | 1.71% | 0.56 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | -0.305% | -10.7% | 717 |
| SYRG@2011-07-27 | SYRG | 0.294% | 10.3% | 89 |
| ADXS@2013-10-17 | ADXS | -0.284% | -10.0% | 88 |
| DNR@2004-01-02 | DNR | 0.214% | 7.5% | 670 |
| EGN@2004-01-02 | EGN | 0.201% | 7.1% | 621 |
| MDV@2006-03-15 | MDVN | 0.196% | 6.9% | 723 |
| LEAP@2005-06-29 |  | -0.192% | -6.8% | 564 |
| NE@2004-01-02 | NE | 0.174% | 6.1% | 615 |
| AVII@2004-01-02 | SRPT | -0.173% | -6.1% | 1161 |
| NOG@2008-03-26 | NOG | -0.161% | -5.7% | 724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.12827 | 14.8% | 1.8934% | 6.7% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | 0.08331 | -22.6% | -1.8827% | -6.6% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.13429 | -11.6% | -1.5552% | -5.5% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | -0.05184 | 26.6% | -1.3794% | -4.8% |  |
| 2016-06-21 | IMPV@2011-11-09 | IMPV | -0.10823 | 12.4% | -1.3435% | -4.7% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.07049 | 18.9% | -1.3348% | -4.7% |  |
| 2015-02-12 | PNRA@2004-01-02 | PNRA | -0.11996 | -10.9% | 1.3017% | 4.6% |  |
| 2016-05-06 | IMPV@2011-11-09 | IMPV | -0.04925 | -25.7% | 1.2651% | 4.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01122 | 112.4% | -1.2611% | -4.4% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.01809 | -64.9% | 1.1749% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 43% of the gross P&L (23% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.77% against 2.71%).
- Against the market: long side 2.30% a year (Sharpe 0.56), short side 0.43% (Sharpe 0.11; positive = its names lagged the market); long share 84%. Raw: long 9.55%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.45% | 0.26 | 0.07 |
| mid | 23% | 0.63% | 0.29 | 0.17 |
| high | 60% | 1.63% | 0.53 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | -0.314% | -11.6% | 396 |
| SYRG@2011-07-27 | SYRG | 0.280% | 10.4% | 72 |
| EGN@2004-01-02 | EGN | 0.257% | 9.5% | 197 |
| ADXS@2013-10-17 | ADXS | -0.215% | -8.0% | 41 |
| DNR@2004-01-02 | DNR | 0.211% | 7.8% | 184 |
| MDV@2006-03-15 | MDVN | 0.189% | 7.0% | 386 |
| RRC@2004-01-02 | RRC | 0.183% | 6.7% | 609 |
| LEAP@2005-06-29 | LEAP | -0.171% | -6.3% | 311 |
| AVII@2004-01-02 | SRPT | -0.168% | -6.2% | 810 |
| NOG@2008-03-26 | NOG | -0.164% | -6.0% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-03-15 | ENDP@2004-01-02 | ENDP | 0.08464 | -22.6% | -1.9129% | -7.1% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | 0.12017 | 14.8% | 1.7739% | 6.6% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.07553 | 18.9% | -1.4301% | -5.3% |  |
| 2014-10-27 | SYRG@2011-07-27 | SYRG | 0.12258 | -11.6% | -1.4196% | -5.3% |  |
| 2016-05-06 | IMPV@2011-11-09 | IMPV | -0.05239 | -25.7% | 1.3458% | 5.0% |  |
| 2015-02-12 | PNRA@2004-01-02 | PNRA | -0.12286 | -10.9% | 1.3331% | 4.9% |  |
| 2016-06-21 | IMPV@2011-11-09 | IMPV | -0.09991 | 12.4% | -1.2402% | -4.6% |  |
| 2016-06-17 | EGN@2004-01-02 | EGN | 0.24227 | 5.1% | 1.2243% | 4.5% |  |
| 2016-03-17 | ENDP@2004-01-02 | ENDP | 0.10623 | -11.4% | -1.2155% | -4.5% |  |
| 2016-03-02 | PTCT@2013-06-20 | PTCT | -0.07494 | 15.3% | -1.1477% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.27 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **93,039**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
