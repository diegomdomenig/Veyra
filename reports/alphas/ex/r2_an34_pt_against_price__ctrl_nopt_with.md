# r2_an34_pt_against_price__ctrl_nopt_with

Contrast: the no-old-target version with the price (pt_dir * own63 > 0, |own63| >= 0.10), x = pt_dir * (1 + min(|own63|, 0.5) / 0.25), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.44 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 33% / 55% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.60% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 0.83% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.51 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.30 | 0.41 |
| residual Sharpe after momentum and reversal | 0.44 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.48 |
| rank IC x 100 | 0.13 | 0.20 |
| IC t-stat | 1.82 | 2.38 |
| P&L t-stat, gross, unsmoothed | 0.95 | 1.30 |
| Sharpe, gross, best-net half-life | 0.48 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.28 |
| best-net half-life | 60 | 2 |
| style R² | 0.67 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.44** | 0.67 | -0.12 | 0.30 |
| unsmoothed (h0) | 0.30 | 0.22 | 0.65 | -0.16 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.13 | 0.04 | -0.02 | -0.05 | 0.77 | 0.02 | 0.32 | 0.20 | -0.33 | -0.34 | -0.30 | -0.27 | 0.23 | 0.67 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.30 | -0.52% | 1.98% | 15.7% |
| 2 | 0.22 | 0.50 | 1.24% | 1.37% | 10.8% |
| 5 | 0.26 | 0.50 | 1.42% | 1.07% | 8.5% |
| 10 | 0.27 | 0.48 | 1.44% | 0.85% | 6.7% |
| 20 | 0.28 | 0.46 | 1.45% | 0.65% | 5.2% |
| 40 | 0.33 | 0.48 | 1.59% | 0.51% | 4.1% |
| 60 | 0.33 | 0.48 | 1.60% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.17 | 0.16 | 0.18 | 0.20 | 0.18 | 0.19 | 0.19 | 0.19 | 0.24 | 0.22 | 0.20 | 0.21 | 0.21 | 0.21 | 0.20 | 0.22 | 0.19 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.36 | -0.71 | -0.62 | -1.10 | 0.12 | -0.04 |
| 2013 | 0.16 | 0.94 | 0.51 | 1.02 | 0.46 | 1.59 | 1.40 |
| 2014 | -0.00 | 0.47 | 0.08 | 0.28 | -0.22 | 0.97 | 0.75 |
| 2015 | 0.37 | 1.70 | 1.42 | 1.85 | 1.48 | 1.19 | 1.06 |
| 2016 | -0.19 | -0.01 | -0.31 | 0.10 | -0.29 | -0.82 | -0.99 |
| 2017 | 0.15 | 1.19 | 0.99 | 0.36 | 0.07 | 0.29 | 0.14 |
| 2018 | 0.36 | 1.05 | 0.71 | 0.97 | 0.51 | 1.42 | 1.27 |
| 2019 | -0.04 | -0.98 | -1.30 | -1.08 | -1.52 | -0.97 | -1.12 |
| 2020 | 0.24 | 0.05 | -0.20 | -0.27 | -0.62 | 0.58 | 0.47 |
| 2021 | 0.32 | 0.42 | 0.07 | 0.28 | -0.20 | 0.73 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: 9% of the gross P&L (33% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.37% against 2.86%).
- Against the market: long side 2.43% a year (Sharpe 0.55), short side 0.43% (Sharpe 0.11; positive = its names lagged the market); long share 85%. Raw: long 10.32%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.33% | 0.78 | 0.11 |
| mid | 10% | 0.28% | 0.11 | 0.27 |
| high | 44% | 1.25% | 0.28 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.406% | 14.2% | 2509 |
| MNK@2013-07-01 | MNK | 0.328% | 11.5% | 827 |
| ZYNE@2015-08-05 | ZYNE | 0.306% | 10.7% | 139 |
| AAOI@2013-09-26 | AAOI | -0.291% | -10.2% | 987 |
| GPRO@2014-06-26 | GPRO | 0.242% | 8.5% | 910 |
| NFLX@2004-01-02 | NFLX | 0.223% | 7.8% | 2509 |
| CWEI@2004-01-02 |  | -0.197% | -6.9% | 1340 |
| INHX@2004-06-04 |  | 0.194% | 6.8% | 40 |
| ADPT@2014-06-25 | ADPT | 0.189% | 6.6% | 387 |
| CRZO@2004-01-02 |  | 0.183% | 6.4% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.09941 | -35.5% | 3.5293% | 12.4% |  |
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.13790 | 20.3% | 2.8057% | 9.8% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.06153 | -34.1% | -2.0966% | -7.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01302 | 140.1% | 1.8242% | 6.4% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.03315 | 52.5% | 1.7403% | 6.1% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.02867 | -57.4% | 1.6451% | 5.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.02705 | -57.4% | 1.5528% | 5.4% |  |
| 2017-10-31 | FSLR@2006-11-17 | FSLR | 0.15832 | -9.3% | -1.4697% | -5.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | -0.04842 | 28.0% | -1.3559% | -4.8% |  |
| 2017-09-01 | ESPR@2013-06-26 | ESPR | 0.18641 | 6.8% | 1.2636% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -3% of the gross P&L (20% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.22% against 1.71%).
- Against the market: long side 1.88% a year (Sharpe 0.42), short side -0.16% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 9.53%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.24% | 0.65 | 0.11 |
| mid | -12% | -0.21% | -0.08 | 0.27 |
| high | 40% | 0.69% | 0.15 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAOI@2013-09-26 | AAOI | -0.352% | -20.6% | 289 |
| GPRO@2014-06-26 | GPRO | 0.262% | 15.3% | 388 |
| FSLR@2006-11-17 | FSLR | 0.253% | 14.8% | 1242 |
| ESPR@2013-06-26 | ESPR | -0.228% | -13.3% | 797 |
| ZYNE@2015-08-05 | ZYNE | 0.211% | 12.3% | 69 |
| ACHN@2006-10-26 | ACHN | 0.209% | 12.2% | 270 |
| SAVE@2011-05-26 | SAVE | 0.186% | 10.9% | 1248 |
| ADPT@2014-06-25 | ADPT | 0.180% | 10.5% | 100 |
| CWEI@2004-01-02 | CWEI | -0.175% | -10.2% | 426 |
| INHX@2004-06-04 |  | 0.174% | 10.2% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.08286 | -35.5% | 2.9418% | 17.2% |  |
| 2017-10-27 | FSLR@2006-11-17 | FSLR | 0.13710 | 20.3% | 2.7896% | 16.3% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.07343 | -34.1% | -2.5020% | -14.6% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.03518 | 52.5% | 1.8471% | 10.8% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.03119 | -57.4% | 1.7899% | 10.5% |  |
| 2017-10-31 | FSLR@2006-11-17 | FSLR | 0.19271 | -9.3% | -1.7891% | -10.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01164 | 140.1% | 1.6311% | 9.5% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.07311 | 21.2% | -1.5507% | -9.1% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.02699 | -57.4% | 1.5495% | 9.1% |  |
| 2017-08-17 | ESPR@2013-06-26 | ESPR | 0.19193 | -6.9% | -1.3230% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.17 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **92,129**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
