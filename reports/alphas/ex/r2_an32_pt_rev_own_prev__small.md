# r2_an32_pt_rev_own_prev__small

As main, ranks 1,001-2,000 only (market cap at t-1).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.36 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 32% / 41% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.19 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0060 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 2.48% |
| daily turnover | 4.9% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.84% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.46 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.06 | 0.24 |
| residual Sharpe after momentum and reversal | 0.36 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.55 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 2.19 | 3.13 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.75 |
| Sharpe, gross, best-net half-life | 0.48 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.36 |
| best-net half-life | 40 | 40 |
| style R² | 0.32 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.48 | **0.36** | 0.85 | -0.07 | 0.31 |
| unsmoothed (h0) | 0.06 | -0.04 | 0.69 | -0.13 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.07 | 0.02 | -0.02 | -0.05 | 0.54 | 0.03 | 0.19 | 0.14 | -0.17 | -0.20 | -0.15 | -0.14 | 0.09 | 0.32 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.06 | -2.01% | 2.28% | 18.1% |
| 2 | -0.06 | 0.14 | -0.53% | 1.41% | 11.2% |
| 5 | 0.13 | 0.30 | 1.00% | 1.10% | 8.7% |
| 10 | 0.19 | 0.34 | 1.47% | 0.89% | 7.1% |
| 20 | 0.29 | 0.42 | 2.12% | 0.73% | 5.8% |
| 40 | 0.35 | 0.48 | 2.48% | 0.62% | 4.9% |
| 60 | 0.29 | 0.42 | 1.82% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.15 | 0.15 | 0.13 | 0.12 | 0.11 | 0.13 | 0.13 | 0.16 | 0.16 | 0.19 | 0.17 | 0.17 | 0.19 | 0.16 | 0.16 | 0.20 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.30 | 0.13 | 0.50 | 0.03 | 0.30 | 0.13 |
| 2013 | 0.24 | 1.88 | 1.69 | 1.07 | 0.63 | 1.88 | 1.69 |
| 2014 | 0.11 | 1.09 | 0.92 | 0.20 | -0.18 | 1.09 | 0.92 |
| 2015 | 0.12 | 0.12 | -0.01 | 0.28 | 0.02 | 0.12 | -0.01 |
| 2016 | -0.08 | -0.31 | -0.44 | -1.15 | -1.42 | -0.31 | -0.44 |
| 2017 | -0.06 | 0.27 | 0.17 | -0.71 | -0.95 | 0.27 | 0.17 |
| 2018 | 0.26 | 1.73 | 1.63 | 1.41 | 1.16 | 1.73 | 1.63 |
| 2019 | -0.04 | -1.63 | -1.74 | -0.39 | -0.68 | -1.63 | -1.74 |
| 2020 | 0.12 | 0.32 | 0.19 | -0.35 | -0.65 | 0.32 | 0.19 |
| 2021 | 0.40 | 2.05 | 1.88 | 0.85 | 0.41 | 2.05 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.48

- Top 1% of name-days: -0% of the gross P&L (32% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 3.73% against 3.35%).
- Against the market: long side 2.84% a year (Sharpe 0.45), short side 0.55% (Sharpe 0.09; positive = its names lagged the market); long share 84%. Raw: long 10.78%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.15% | 0.04 | 0.39 |
| mid | 79% | 2.65% | 0.53 | 0.49 |
| high | 16% | 0.54% | 0.23 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.553% | 16.5% | 1308 |
| ARWR@2004-09-03 | ARWR | 0.434% | 13.0% | 1245 |
| FOSL@2004-01-02 | FOSL | -0.398% | -11.9% | 555 |
| TROX@2012-06-18 | TROX | 0.360% | 10.8% | 411 |
| VNDA@2006-04-12 | VNDA | -0.349% | -10.4% | 2070 |
| ONCE@2015-01-30 |  | -0.338% | -10.1% | 458 |
| INHX@2004-06-04 |  | 0.297% | 8.9% | 40 |
| AAVL@2014-07-31 | ADVM | 0.279% | 8.3% | 620 |
| PTCT@2013-06-20 | PTCT | 0.267% | 8.0% | 938 |
| PBYI@2012-10-19 | PBYI | 0.262% | 7.8% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.02751 | 120.1% | -3.3043% | -9.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.02034 | 140.1% | 2.8494% | 8.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.03219 | 87.7% | -2.8237% | -8.4% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.03901 | -61.6% | 2.4046% | 7.2% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.04453 | 52.5% | 2.3378% | 7.0% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.04152 | -55.7% | -2.3132% | -6.9% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.08685 | 24.0% | 2.0868% | 6.2% |  |
| 2015-08-14 | AAVL@2014-07-31 | AAVL | -0.07487 | -27.6% | 2.0680% | 6.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.03706 | 50.0% | -1.8542% | -5.5% |  |
| 2018-01-11 | TGTX@2013-05-30 | TGTX | 0.11733 | 15.8% | 1.8493% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -242% of the gross P&L (23% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.26% against 0.50%).
- Against the market: long side 1.29% a year (Sharpe 0.18), short side -0.79% (Sharpe -0.10; positive = its names lagged the market); long share 258%. Raw: long 8.75%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -96% | -0.48% | -0.10 | 0.36 |
| mid | 117% | 0.59% | 0.09 | 0.48 |
| high | 79% | 0.40% | 0.10 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATW@2004-01-02 | ATW | -1.140% | -226.0% | 237 |
| ARWR@2004-09-03 | ARWR | 0.678% | 134.5% | 100 |
| TROX@2012-06-18 | TROX | 0.606% | 120.2% | 135 |
| AERI@2013-10-25 | AERI | -0.580% | -115.0% | 467 |
| MFRM@2011-11-18 | MFRM | -0.510% | -101.2% | 226 |
| NCMI@2007-02-08 | NCMI | 0.465% | 92.1% | 395 |
| PTCT@2013-06-20 | PTCT | 0.450% | 89.3% | 428 |
| CEMP@2012-02-03 | CEMP | -0.413% | -82.0% | 64 |
| PBYI@2012-10-19 | PBYI | 0.406% | 80.4% | 281 |
| VNDA@2006-04-12 | VNDA | -0.398% | -78.9% | 256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.04202 | 114.4% | -4.8059% | -95.4% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.07300 | -61.6% | 4.4997% | 89.3% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.08590 | 50.0% | -4.2981% | -85.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.04805 | 73.9% | 3.5486% | 70.5% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.05189 | -60.6% | 3.1435% | 62.4% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.11254 | -26.1% | 2.9335% | 58.2% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.11856 | 24.0% | 2.8488% | 56.6% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | -0.11967 | 22.8% | -2.7283% | -54.2% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.16152 | 16.7% | -2.7000% | -53.6% |  |
| 2017-04-10 | SPWRA@2008-09-30 | SPWR | -0.18128 | 14.3% | -2.5855% | -51.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **91,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
