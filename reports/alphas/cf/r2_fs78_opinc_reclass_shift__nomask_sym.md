# r2_fs78_opinc_reclass_shift__nomask_sym

No adoption mask, both legs at full weight (-ro).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.32 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.14 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 60% / 71% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0169 / -1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -2.91% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -4.54% / 2.30% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.34 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.43 | -0.38 |
| residual Sharpe after momentum and reversal | -0.32 | -0.33 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.16 |
| rank IC x 100 | 0.59 | 0.33 |
| IC t-stat | 1.16 | 0.78 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.55 |
| Sharpe, gross, best-net half-life | -0.34 | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.43 |
| best-net half-life | 10 | 5 |
| style R² | 0.05 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.34 | **-0.32** | -0.15 | 0.07 | 0.02 |
| unsmoothed (h0) | -0.43 | -0.42 | -0.14 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | 0.02 | -0.02 | 0.03 | -0.01 | -0.14 | -0.04 | 0.06 | -0.03 | -0.07 | -0.03 | -0.06 | -0.02 | 0.03 | 0.05 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.43 | -3.60% | 0.65% | 5.1% |
| 2 | -0.51 | -0.38 | -3.20% | 0.56% | 4.5% |
| 5 | -0.47 | -0.35 | -2.98% | 0.54% | 4.3% |
| 10 | -0.46 | -0.34 | -2.91% | 0.52% | 4.1% |
| 20 | -0.49 | -0.37 | -3.02% | 0.50% | 4.0% |
| 40 | -0.55 | -0.42 | -3.20% | 0.48% | 3.8% |
| 60 | -0.58 | -0.46 | -3.25% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.70 | 0.46 | 0.52 | 0.46 | 0.30 | 0.40 | 0.39 | 0.35 | 0.57 | 0.61 | 0.58 | 0.44 | 0.29 | 0.38 | 0.54 | 0.39 | 0.38 | 0.37 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.76 | 0.24 | 0.12 | 0.08 | -0.06 | 0.24 | 0.12 |
| 2023 | -0.58 | -1.04 | -1.17 | -1.05 | -1.20 | -1.04 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.34

- Top 1% of name-days: 180% of the gross P&L (60% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.83% against -2.14%).
- Against the market: long side -4.54% a year (Sharpe -0.75), short side 2.30% (Sharpe 0.47; positive = its names lagged the market); long share 203%. Raw: long -3.70%, short 1.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 246% | -5.28% | -1.22 | 0.32 |
| mid | -211% | 4.52% | 1.12 | 0.39 |
| high | 65% | -1.38% | -0.36 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRVI@2020-11-20 | MRVI | -2.483% | 115.9% | 460 |
| MARA@2014-07-28 | MARA | -2.453% | 114.5% | 481 |
| APPY@2007-08-28 | RIOT | 2.440% | -113.9% | 421 |
| CDLX@2018-02-09 | CDLX | -1.542% | 72.0% | 293 |
| CELH@2017-05-24 | CELH | 1.541% | -71.9% | 501 |
| WTI@2005-01-28 | WTI | 1.117% | -52.2% | 186 |
| COMM@2013-10-25 | COMM | -1.068% | 49.9% | 353 |
| VAL@2021-05-03 | VAL | 1.001% | -46.7% | 418 |
| ERI@2014-09-22 | CZR | -0.981% | 45.8% | 501 |
| NANO@2004-01-02 | ONTO | 0.916% | -42.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.04178 | -53.4% | -2.2313% | 52.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.02527 | 79.2% | -2.0014% | 47.0% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.03981 | 33.2% | 1.3233% | -31.1% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.04201 | 24.6% | 1.0339% | -24.3% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.03938 | 23.1% | 0.9101% | -21.4% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02948 | -29.7% | 0.8761% | -20.6% |  |
| 2023-11-08 | MRVI@2020-11-20 | MRVI | 0.02667 | -31.7% | -0.8452% | 19.9% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | 0.03251 | 25.7% | 0.8355% | -19.6% |  |
| 2022-12-13 | MRNA@2018-12-07 | MRNA | 0.03779 | 19.6% | 0.7417% | -17.4% |  |
| 2022-11-09 | WTI@2005-01-28 | WTI | -0.04017 | -18.5% | 0.7413% | -17.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 163% of the gross P&L (61% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.41% against -2.70%).
- Against the market: long side -6.11% a year (Sharpe -1.01), short side 3.32% (Sharpe 0.68; positive = its names lagged the market); long share 219%. Raw: long -5.28%, short 2.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 227% | -6.14% | -1.40 | 0.32 |
| mid | -154% | 4.15% | 1.04 | 0.39 |
| high | 26% | -0.71% | -0.18 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 2.687% | -99.6% | 421 |
| MRVI@2020-11-20 | MRVI | -2.509% | 93.0% | 460 |
| MARA@2014-07-28 | MARA | -2.164% | 80.2% | 481 |
| CDLX@2018-02-09 | CDLX | -1.671% | 62.0% | 293 |
| CELH@2017-05-24 | CELH | 1.401% | -51.9% | 501 |
| ARVN@2018-09-27 | ARVN | -1.263% | 46.8% | 501 |
| COMM@2013-10-25 | COMM | -1.065% | 39.5% | 353 |
| WTI@2005-01-28 | WTI | 1.037% | -38.4% | 186 |
| VAL@2021-05-03 | VAL | 0.999% | -37.0% | 418 |
| PLUG@2004-01-02 | PLUG | 0.994% | -36.9% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-02 | CDLX@2018-02-09 | CDLX | 0.04221 | -53.4% | -2.2544% | 42.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.02482 | 79.2% | -1.9661% | 36.7% |  |
| 2022-11-10 | CDLX@2018-02-09 | CDLX | 0.03709 | 33.2% | 1.2330% | -23.0% |  |
| 2022-11-03 | CDLX@2018-02-09 | CDLX | 0.04243 | 24.6% | 1.0442% | -19.5% |  |
| 2023-11-08 | MRVI@2020-11-20 | MRVI | 0.02610 | -31.7% | -0.8271% | 15.4% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02752 | -29.7% | 0.8178% | -15.2% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.03405 | 23.1% | 0.7868% | -14.7% |  |
| 2023-03-13 | MARA@2014-07-28 | MARA | 0.02959 | 25.7% | 0.7605% | -14.2% |  |
| 2022-11-04 | CDLX@2018-02-09 | CDLX | 0.04089 | -18.1% | -0.7422% | 13.8% |  |
| 2022-12-13 | MRNA@2018-12-07 | MRNA | 0.03622 | 19.6% | 0.7110% | -13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.80 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **2,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
