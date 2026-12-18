# r2_ps11_voltime_rev__1530_z5_dif

-Z_5 at 15:30 only where the clocks differ (|av_5| > 0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.39 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.84 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 26% / -12% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 14.7% |
| cost-model cost a year | 6.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 1.45% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.60 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.38 | 0.18 |
| residual Sharpe after momentum and reversal | 0.39 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.64 |
| rank IC x 100 | 0.12 | 0.12 |
| IC t-stat | 1.71 | 1.53 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.53 |
| Sharpe, gross, best-net half-life | 0.73 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.39** | -0.13 | 0.70 | 0.52 |
| unsmoothed (h0) | 0.38 | -0.22 | -0.01 | 1.06 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.33 | 0.00 | -0.07 | 0.04 | 0.18 | -0.24 | -0.55 | 0.00 | -0.33 | 0.12 | 0.23 | 0.14 | 0.16 | -0.03 | 0.48 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | 0.38 | -8.97% | 10.89% | 86.4% |
| 2 | -0.48 | 0.66 | -2.22% | 5.04% | 40.0% |
| 5 | -0.09 | 0.76 | -0.35% | 2.94% | 23.3% |
| 10 | 0.07 | 0.73 | 0.21% | 1.85% | 14.7% |
| 20 | 0.01 | 0.51 | 0.04% | 1.20% | 9.6% |
| 40 | -0.19 | 0.18 | -0.58% | 0.87% | 6.9% |
| 60 | -0.30 | 0.04 | -0.91% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.01 | 0.01 | -0.03 | 0.02 | 0.01 | -0.05 | -0.01 | 0.02 | -0.02 | -0.01 | 0.00 | 0.05 | -0.10 | -0.03 | 0.06 | 0.16 | 0.05 | -0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.75 | 0.45 | 0.59 | -2.69 | 1.59 | 0.69 |
| 2013 | 0.04 | -1.50 | -3.20 | -2.07 | -5.77 | -1.49 | -2.68 |
| 2014 | 0.23 | 0.79 | -0.48 | -0.34 | -3.36 | 0.64 | -0.32 |
| 2015 | 0.06 | -1.01 | -2.11 | -0.53 | -3.04 | -1.25 | -2.05 |
| 2016 | 0.06 | 0.56 | -0.53 | 1.40 | -1.13 | 0.74 | -0.09 |
| 2017 | 0.02 | 1.22 | -0.14 | -0.89 | -3.99 | 1.32 | 0.34 |
| 2018 | 0.52 | 1.31 | 0.04 | 3.04 | 0.15 | 0.59 | -0.33 |
| 2019 | -0.17 | 0.18 | -0.92 | -0.86 | -3.32 | 0.68 | -0.17 |
| 2020 | 0.18 | 1.59 | 1.16 | 1.06 | 0.04 | 1.63 | 1.28 |
| 2021 | 0.18 | 1.40 | 0.79 | 0.74 | -0.50 | 1.38 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 95% of the gross P&L (26% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.97% against 2.84%).
- Against the market: long side 1.16% a year (Sharpe 0.48), short side 1.68% (Sharpe 0.55; positive = its names lagged the market); long share 41%. Raw: long 9.02%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.77% | 0.47 | 0.36 |
| mid | 30% | 0.86% | 0.49 | 0.36 |
| high | 43% | 1.21% | 0.69 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.116% | -4.1% | 838 |
| EROS@2013-11-13 | EROS | -0.089% | -3.1% | 947 |
| GPRO@2014-06-26 | GPRO | 0.078% | 2.7% | 1233 |
| SGMS@2004-01-02 | SGMS | -0.077% | -2.7% | 2517 |
| PCYC@2004-01-02 |  | -0.072% | -2.5% | 857 |
| ITCI@2014-01-31 | ITCI | -0.069% | -2.4% | 1592 |
| INHX@2004-06-04 |  | 0.066% | 2.3% | 38 |
| AMC@2013-12-18 | AMC | -0.064% | -2.3% | 1408 |
| OSTK@2004-01-02 | OSTK | -0.061% | -2.2% | 2179 |
| DTIL@2019-03-28 | DTIL | 0.058% | 2.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00682 | 95.2% | -0.6498% | -2.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00463 | 140.1% | 0.6485% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00324 | 193.5% | -0.6262% | -2.2% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00664 | 82.0% | 0.5440% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00446 | 121.7% | 0.5429% | 1.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00477 | 112.4% | -0.5361% | -1.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00656 | 78.6% | -0.5158% | -1.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00686 | 74.6% | 0.5117% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00451 | 97.6% | 0.4398% | 1.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00733 | -60.0% | 0.4395% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 8% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.27% against 2.17%).
- Against the market: long side 0.88% a year (Sharpe 0.24), short side 1.30% (Sharpe 0.28; positive = its names lagged the market); long share 40%. Raw: long 8.76%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.88% | 0.32 | 0.37 |
| mid | 41% | 0.90% | 0.30 | 0.36 |
| high | 18% | 0.39% | 0.15 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KRYS@2017-09-20 | KRYS | 0.159% | 7.3% | 99 |
| ITCI@2014-01-31 | ITCI | 0.140% | 6.4% | 364 |
| HTWR@2009-02-25 | HTWR | 0.129% | 5.9% | 235 |
| OSTK@2004-01-02 | OSTK | -0.127% | -5.9% | 792 |
| AER@2006-11-21 | AER | -0.117% | -5.4% | 393 |
| RAD@2004-01-02 | RAD | -0.116% | -5.4% | 377 |
| AXK@2004-01-02 | AXDX | 0.105% | 4.8% | 297 |
| GME@2004-01-02 | GME | -0.101% | -4.7% | 444 |
| SFIX@2017-11-17 | SFIX | -0.099% | -4.5% | 228 |
| LEAP@2005-06-29 |  | -0.097% | -4.5% | 155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00787 | 193.5% | 1.5236% | 7.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01089 | 121.7% | 1.3244% | 6.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01170 | 95.2% | -1.1145% | -5.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00967 | 112.4% | -1.0869% | -5.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01126 | 96.0% | -1.0804% | -5.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01216 | -84.5% | 1.0279% | 4.7% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00913 | 99.8% | 0.9111% | 4.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01148 | 67.9% | -0.7795% | -3.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00720 | 92.8% | 0.6677% | 3.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00681 | 97.6% | 0.6651% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.13 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **8,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
