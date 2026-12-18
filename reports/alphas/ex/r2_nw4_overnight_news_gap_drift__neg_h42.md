# r2_nw4_overnight_news_gap_drift__neg_h42

As __neg_h10 held 42 sessions (the event study drifts through t+42).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -180% / 18% / -38% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.37 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.24 | 0.24 |
| residual Sharpe after momentum and reversal | 0.45 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.39 |
| rank IC x 100 | -0.27 | -0.19 |
| IC t-stat | -1.85 | -1.45 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.83 |
| Sharpe, gross, best-net half-life | 0.41 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.45** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.30 | -0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.11 | 0.06 | -0.04 | -0.16 | -0.01 | 0.04 | -0.09 | 0.03 | 0.04 | 0.07 | 0.17 | 0.09 | -0.09 | 0.07 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.24 | -0.74% | 0.98% | 7.7% |
| 2 | -0.27 | 0.22 | -0.53% | 0.72% | 5.7% |
| 5 | -0.26 | 0.19 | -0.50% | 0.62% | 5.0% |
| 10 | -0.22 | 0.22 | -0.40% | 0.55% | 4.4% |
| 20 | -0.10 | 0.32 | -0.17% | 0.47% | 3.7% |
| 40 | 0.01 | 0.40 | 0.01% | 0.39% | 3.1% |
| 60 | 0.03 | 0.41 | 0.04% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.28 | -0.26 | -0.27 | -0.28 | -0.24 | -0.25 | -0.20 | -0.17 | -0.19 | -0.19 | -0.20 | -0.18 | -0.13 | -0.14 | -0.11 | -0.10 | -0.09 | -0.09 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.67 | -2.17 | -0.85 | -1.64 | -1.67 | -2.17 |
| 2013 | -0.50 | -0.70 | -1.22 | 1.66 | 0.86 | -0.70 | -1.22 |
| 2014 | -0.70 | -0.52 | -0.94 | -1.22 | -1.83 | -0.52 | -0.94 |
| 2015 | 0.26 | 0.50 | 0.05 | 0.11 | -0.57 | 0.50 | 0.05 |
| 2016 | -0.36 | 0.88 | 0.49 | 0.31 | -0.29 | 0.88 | 0.49 |
| 2017 | -0.29 | 2.59 | 2.18 | 1.19 | 0.48 | 2.59 | 2.18 |
| 2018 | 0.33 | 2.13 | 1.73 | 1.47 | 0.86 | 2.13 | 1.73 |
| 2019 | 0.00 | 0.58 | 0.18 | -1.01 | -1.63 | 0.58 | 0.18 |
| 2020 | 0.08 | -0.88 | -1.21 | 0.88 | 0.42 | -0.88 | -1.21 |
| 2021 | -1.33 | 0.84 | 0.56 | -0.08 | -0.57 | 0.84 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -180% of the gross P&L (18% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.56% against 0.65%).
- Against the market: long side 0.15% a year (Sharpe 0.14), short side 0.52% (Sharpe 0.28; positive = its names lagged the market); long share 23%. Raw: long 8.01%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.39% | 0.41 | 0.29 |
| mid | 59% | 0.38% | 0.36 | 0.34 |
| high | -19% | -0.12% | -0.14 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.107% | 16.4% | 2285 |
| PTCT@2013-06-20 | PTCT | -0.088% | -13.4% | 1826 |
| PBYI@2012-10-19 | PBYI | -0.085% | -13.0% | 1951 |
| FCEL@2004-01-02 | FCEL | -0.071% | -10.9% | 273 |
| CGEN@2004-01-02 | CGEN | -0.068% | -10.4% | 421 |
| ICPT@2012-10-11 | ICPT | 0.056% | 8.6% | 2014 |
| PLUG@2004-01-02 | PLUG | -0.052% | -7.9% | 442 |
| LLY@2004-01-02 | LLY | -0.050% | -7.6% | 2517 |
| SLS@2004-01-02 | IIN | 0.049% | 7.5% | 437 |
| CDLX@2018-02-09 | CDLX | -0.048% | -7.4% | 588 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00216 | 295.4% | -0.6381% | -9.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00225 | 130.4% | -0.2936% | -4.5% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.00655 | 42.9% | -0.2807% | -4.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00429 | -64.0% | 0.2746% | 4.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00264 | 101.1% | -0.2667% | -4.1% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | -0.00673 | 37.0% | -0.2488% | -3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2353% | -3.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00344 | -68.0% | 0.2341% | 3.6% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00627 | 37.0% | -0.2322% | -3.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00285 | 77.5% | -0.2212% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -561% of the gross P&L (25% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.40% against 0.49%).
- Against the market: long side -0.17% a year (Sharpe -0.13), short side 0.67% (Sharpe 0.27; positive = its names lagged the market); long share -35%. Raw: long 7.69%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.27% | 0.23 | 0.27 |
| mid | 57% | 0.28% | 0.21 | 0.33 |
| high | -13% | -0.06% | -0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.139% | -28.5% | 1951 |
| FCEL@2004-01-02 | FCEL | -0.079% | -16.3% | 273 |
| PLUG@2004-01-02 | PLUG | -0.079% | -16.2% | 442 |
| PTCT@2013-06-20 | PTCT | -0.078% | -16.1% | 1826 |
| ARIA@2004-01-02 |  | 0.077% | 15.8% | 1257 |
| AGIO@2013-07-24 | AGIO | -0.069% | -14.0% | 1868 |
| RLYP@2013-11-15 |  | -0.067% | -13.6% | 421 |
| FNKO@2017-11-02 | FNKO | 0.064% | 13.2% | 354 |
| BOOT@2014-10-30 | BOOT | 0.061% | 12.5% | 1471 |
| OSTK@2004-01-02 | OSTK | 0.059% | 12.0% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00421 | 295.4% | -1.2430% | -25.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00413 | 130.4% | -0.5383% | -11.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00633 | 63.2% | -0.4001% | -8.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00403 | 88.3% | -0.3557% | -7.3% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00557 | -61.8% | 0.3444% | 7.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00414 | 77.5% | -0.3212% | -6.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00492 | -64.0% | 0.3147% | 6.5% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00497 | -60.6% | 0.3010% | 6.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00402 | 73.9% | -0.2967% | -6.1% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00448 | 65.2% | -0.2919% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.29 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **43,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
