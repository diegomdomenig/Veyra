# r2_fl31_voluntary_disclosure_abnormal__freq_w126

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 126; only firms with base >= 2 per 126 sessions (8+ voluntary 8-Ks in the 504 sessions; others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.31 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.29 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 15% / 6% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.85% / 1.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.27 | 0.11 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.14 |
| rank IC x 100 | 0.04 | 0.06 |
| IC t-stat | 1.01 | 1.36 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.36 |
| Sharpe, gross, best-net half-life | 0.30 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.32 | **0.31** | 0.07 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.27 | 0.27 | 0.07 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.03 | -0.04 | 0.05 | -0.07 | 0.18 | -0.01 | 0.11 | 0.04 | -0.10 | -0.16 | -0.09 | -0.14 | 0.08 | 0.06 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.27 | -0.73% | 0.97% | 7.7% |
| 2 | -0.16 | 0.32 | -0.29% | 0.63% | 5.0% |
| 5 | -0.09 | 0.32 | -0.17% | 0.51% | 4.1% |
| 10 | -0.07 | 0.31 | -0.12% | 0.44% | 3.5% |
| 20 | -0.05 | 0.30 | -0.09% | 0.38% | 3.0% |
| 40 | -0.03 | 0.29 | -0.06% | 0.34% | 2.7% |
| 60 | -0.02 | 0.30 | -0.04% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.03 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.72 | 1.25 | 1.95 | 1.18 | 1.22 | 0.89 |
| 2013 | 0.07 | 0.73 | 0.22 | 0.24 | -0.62 | 1.62 | 1.27 |
| 2014 | 0.02 | -0.14 | -0.64 | -0.19 | -1.04 | -0.61 | -0.97 |
| 2015 | 0.05 | 0.37 | -0.04 | 0.54 | -0.11 | 0.45 | 0.13 |
| 2016 | 0.03 | -0.19 | -0.59 | -0.42 | -1.07 | -0.78 | -1.10 |
| 2017 | -0.12 | 0.07 | -0.38 | 0.17 | -0.54 | 0.04 | -0.29 |
| 2018 | 0.02 | 0.64 | 0.22 | 0.53 | -0.13 | 0.51 | 0.18 |
| 2019 | -0.03 | -0.64 | -1.05 | -0.58 | -1.23 | 0.22 | -0.08 |
| 2020 | 0.11 | 0.56 | 0.23 | 0.49 | -0.04 | 0.04 | -0.25 |
| 2021 | -0.03 | 0.26 | -0.11 | 0.11 | -0.46 | 0.52 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.32

- Top 1% of name-days: -22% of the gross P&L (15% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.50% against 0.59%).
- Against the market: long side -0.97% a year (Sharpe -0.55), short side 1.56% (Sharpe 0.81; positive = its names lagged the market); long share -165%. Raw: long 6.90%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 0.60% | 0.53 | 0.28 |
| mid | -72% | -0.43% | -0.30 | 0.31 |
| high | 70% | 0.42% | 0.34 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.122% | 20.7% | 695 |
| FOLD@2007-05-31 | FOLD | 0.104% | 17.7% | 1779 |
| ASPS@2009-08-10 | ASPS | -0.096% | -16.2% | 1616 |
| AMC@2013-12-18 | AMC | -0.093% | -15.7% | 1322 |
| OLG@2004-01-02 | BRS | 0.086% | 14.6% | 1433 |
| CHRS@2014-11-06 | CHRS | -0.085% | -14.3% | 1363 |
| FIZ@2004-01-02 | FIZZ | -0.081% | -13.6% | 1046 |
| AGIO@2013-07-24 | AGIO | 0.079% | 13.3% | 1689 |
| WFR@2004-01-02 | SUNE | -0.078% | -13.2% | 268 |
| ITCI@2014-01-31 | ITCI | 0.078% | 13.1% | 1515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00438 | 193.5% | 0.8480% | 14.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00283 | 171.6% | -0.4849% | -8.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00220 | 199.7% | 0.4400% | 7.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00421 | 92.5% | -0.3893% | -6.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00216 | 170.8% | -0.3688% | -6.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00496 | 70.5% | 0.3498% | 5.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00386 | 87.0% | 0.3355% | 5.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00317 | 99.8% | 0.3166% | 5.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00180 | 172.2% | -0.3093% | -5.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00375 | -81.4% | 0.3053% | 5.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.37% against 0.49%).
- Against the market: long side -1.16% a year (Sharpe -0.65), short side 1.64% (Sharpe 0.86; positive = its names lagged the market); long share -239%. Raw: long 6.72%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | 0.54% | 0.46 | 0.28 |
| mid | -118% | -0.58% | -0.41 | 0.31 |
| high | 108% | 0.53% | 0.44 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.131% | 26.8% | 695 |
| FOLD@2007-05-31 | FOLD | 0.113% | 23.1% | 1779 |
| AMC@2013-12-18 | AMC | -0.099% | -20.3% | 1322 |
| TGTX@2013-05-30 | TGTX | -0.095% | -19.3% | 1579 |
| OLG@2004-01-02 | BRS | 0.087% | 17.7% | 1101 |
| CHRS@2014-11-06 | CHRS | -0.085% | -17.4% | 1089 |
| WMS@2014-07-25 | WMS | -0.083% | -17.0% | 1401 |
| MU@2004-01-02 | MU | 0.082% | 16.7% | 2456 |
| ASPS@2009-08-10 | ASPS | -0.081% | -16.6% | 1144 |
| ITCI@2014-01-31 | ITCI | 0.080% | 16.3% | 1515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00424 | 193.5% | 0.8209% | 16.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00412 | 92.5% | -0.3814% | -7.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00513 | 70.5% | 0.3616% | 7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00208 | 170.8% | -0.3550% | -7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00165 | 199.7% | 0.3296% | 6.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00189 | 172.2% | -0.3260% | -6.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00349 | 87.0% | 0.3034% | 6.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00371 | -81.4% | 0.3019% | 6.2% | yes |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00414 | 71.9% | 0.2982% | 6.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00301 | 98.0% | 0.2948% | 6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.06 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **32,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
