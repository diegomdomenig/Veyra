# r2_nw4_overnight_news_gap_drift__pos_one_h21

Contrast for __neg_one_h21: -1 on every name that gapped UP >= 1 sigma on a focused hard OVN article, held 21, against every other name at 0 (if this earns as much, the gap's sign adds nothing to shorting the news names).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.52 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.51 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -215% / 22% / -5% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0095 / -3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.54 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.31 | 0.30 |
| residual Sharpe after momentum and reversal | 0.52 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.56 |
| rank IC x 100 | -0.08 | 0.00 |
| IC t-stat | -0.52 | 0.04 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.92 |
| Sharpe, gross, best-net half-life | 0.47 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.51 | **0.52** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.28 | -0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | -0.08 | 0.05 | -0.08 | -0.13 | -0.15 | -0.02 | -0.07 | -0.05 | 0.04 | 0.10 | 0.14 | 0.06 | -0.07 | 0.08 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.31 | -1.13% | 1.55% | 12.3% |
| 2 | -0.33 | 0.35 | -0.66% | 1.10% | 8.8% |
| 5 | -0.20 | 0.43 | -0.37% | 0.93% | 7.4% |
| 10 | -0.07 | 0.51 | -0.12% | 0.76% | 6.0% |
| 20 | -0.02 | 0.47 | -0.04% | 0.58% | 4.6% |
| 40 | -0.03 | 0.39 | -0.05% | 0.45% | 3.6% |
| 60 | -0.05 | 0.33 | -0.09% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.08 | -0.05 | -0.05 | -0.07 | -0.06 | -0.10 | -0.08 | -0.10 | -0.11 | -0.14 | -0.11 | -0.09 | -0.09 | -0.07 | -0.07 | -0.09 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.57 | 0.37 | -0.26 | -0.05 | -0.99 | 0.36 | -0.18 |
| 2013 | -0.56 | -1.03 | -1.69 | -0.70 | -1.73 | -1.14 | -1.70 |
| 2014 | -0.19 | 1.48 | 0.82 | 2.73 | 1.73 | 0.84 | 0.28 |
| 2015 | 0.28 | -0.05 | -0.63 | 0.60 | -0.32 | -0.45 | -0.93 |
| 2016 | 0.33 | 1.31 | 0.81 | 1.29 | 0.56 | 1.56 | 1.13 |
| 2017 | -0.39 | 0.94 | 0.31 | -0.94 | -1.90 | 0.99 | 0.43 |
| 2018 | 0.45 | 1.16 | 0.55 | 1.00 | 0.05 | 1.35 | 0.81 |
| 2019 | 0.45 | 1.04 | 0.49 | 0.41 | -0.40 | 0.85 | 0.36 |
| 2020 | 0.15 | 0.47 | 0.01 | -0.51 | -1.16 | 0.77 | 0.34 |
| 2021 | -0.76 | -0.74 | -1.31 | -0.31 | -1.12 | -0.60 | -1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.51

- Top 1% of name-days: -215% of the gross P&L (22% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.86% against 0.89%).
- Against the market: long side 0.15% a year (Sharpe 0.13), short side 0.75% (Sharpe 0.37; positive = its names lagged the market); long share 17%. Raw: long 8.02%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.19% | -0.19 | 0.28 |
| mid | 73% | 0.65% | 0.59 | 0.33 |
| high | 48% | 0.43% | 0.41 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | -0.095% | -10.6% | 442 |
| TSLA@2010-06-29 | TSLA | -0.077% | -8.6% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.074% | -8.3% | 695 |
| PBYI@2012-10-19 | PBYI | 0.073% | 8.1% | 1951 |
| CLVS@2011-11-16 | CLVS | 0.066% | 7.4% | 1913 |
| WFR@2004-01-02 | SUNE | 0.064% | 7.2% | 671 |
| ATRA@2014-10-16 | ATRA | -0.062% | -6.9% | 1574 |
| BBBY@2004-01-02 | BBBY | 0.061% | 6.8% | 2496 |
| SSYS@2004-01-02 | SSYS | -0.059% | -6.6% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.056% | 6.3% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00306 | 121.7% | -0.3727% | -4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3530% | 4.0% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00634 | -53.9% | 0.3416% | 3.8% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00545 | 61.9% | -0.3371% | -3.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00411 | 76.3% | -0.3138% | -3.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00296 | 103.9% | -0.3077% | -3.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00535 | 56.9% | -0.3047% | -3.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00436 | 69.2% | -0.3014% | -3.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00306 | 92.5% | -0.2830% | -3.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00382 | 72.9% | -0.2780% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -525% of the gross P&L (29% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.61% against 0.66%).
- Against the market: long side 0.08% a year (Sharpe 0.07), short side 0.60% (Sharpe 0.24; positive = its names lagged the market); long share 12%. Raw: long 7.95%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -113% | -0.75% | -0.59 | 0.28 |
| mid | 124% | 0.82% | 0.58 | 0.33 |
| high | 89% | 0.59% | 0.47 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLGT@2016-09-29 | FLGT | -0.112% | -16.9% | 442 |
| TSLA@2010-06-29 | TSLA | -0.099% | -14.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.095% | -14.2% | 2517 |
| RETA@2016-05-26 | RETA | -0.084% | -12.6% | 838 |
| PTIE@2004-01-02 | SAVA | 0.078% | 11.8% | 212 |
| ARRY@2004-01-02 |  | -0.078% | -11.7% | 1023 |
| OMER@2009-10-08 | OMER | -0.076% | -11.4% | 1742 |
| MNTA@2004-06-22 |  | -0.070% | -10.5% | 2224 |
| CLVS@2011-11-16 | CLVS | 0.069% | 10.4% | 1913 |
| SRNE@2013-10-25 | SRNE | -0.068% | -10.3% | 885 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00769 | 69.2% | -0.5316% | -8.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00634 | 73.9% | -0.4679% | -7.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00560 | 77.5% | -0.4339% | -6.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00301 | 134.8% | -0.4055% | -6.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00694 | 57.0% | -0.3956% | -6.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00378 | 103.9% | -0.3931% | -5.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00576 | 68.1% | -0.3917% | -5.9% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00761 | -48.9% | 0.3724% | 5.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00477 | 72.0% | -0.3434% | -5.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00488 | 70.0% | -0.3417% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.12 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **44,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
