# r2_nw73_stale_news_fade__h10

As main, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.07 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.23 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 160% / 23% / -39% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 0.20% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.14 | -0.06 |
| residual Sharpe after momentum and reversal | 0.07 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.22 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.68 | 0.30 |
| P&L t-stat, gross, unsmoothed | -0.40 | -0.19 |
| Sharpe, gross, best-net half-life | 0.02 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.35 |
| best-net half-life | 60 | 20 |
| style R² | 0.45 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.26 | **0.07** | -0.13 | 0.22 | 0.21 |
| unsmoothed (h0) | -0.14 | -0.64 | -0.02 | 0.50 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.31 | 0.02 | -0.11 | 0.06 | 0.14 | -0.53 | -0.18 | -0.23 | -0.25 | 0.27 | 0.28 | 0.20 | 0.22 | -0.18 | 0.45 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | -0.14 | -6.60% | 5.88% | 46.7% |
| 2 | -1.30 | -0.06 | -3.73% | 3.30% | 26.2% |
| 5 | -0.84 | 0.15 | -2.07% | 2.18% | 17.3% |
| 10 | -0.54 | 0.26 | -1.18% | 1.49% | 11.8% |
| 20 | -0.42 | 0.20 | -0.86% | 1.00% | 8.0% |
| 40 | -0.43 | 0.06 | -0.85% | 0.72% | 5.7% |
| 60 | -0.42 | 0.02 | -0.84% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.05 | 0.01 | 0.03 | 0.04 | 0.04 | 0.01 | 0.02 | -0.02 | -0.04 | -0.04 | -0.01 | -0.00 | -0.04 | -0.06 | -0.05 | -0.05 | -0.04 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.13 | -1.13 | 0.12 | -2.10 | -0.06 | -0.53 |
| 2013 | -0.04 | -0.54 | -1.65 | -0.60 | -3.37 | -0.36 | -0.89 |
| 2014 | 0.12 | 0.59 | -0.40 | -0.65 | -3.14 | 0.38 | -0.16 |
| 2015 | -0.15 | -1.03 | -1.85 | -0.90 | -2.70 | -1.59 | -2.03 |
| 2016 | 0.14 | 1.89 | 1.06 | 0.41 | -1.44 | 2.92 | 2.45 |
| 2017 | -0.15 | -0.99 | -1.86 | -1.40 | -3.40 | -2.06 | -2.58 |
| 2018 | -0.08 | 0.13 | -0.80 | 0.47 | -1.70 | -0.52 | -0.97 |
| 2019 | -0.00 | 0.39 | -0.45 | -0.19 | -2.12 | -0.25 | -0.71 |
| 2020 | 0.18 | 1.10 | 0.62 | 1.17 | 0.14 | 0.87 | 0.57 |
| 2021 | -0.16 | 0.28 | -0.49 | -0.98 | -2.59 | -0.13 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.26

- Top 1% of name-days: 160% of the gross P&L (23% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.48% against 0.56%).
- Against the market: long side 0.15% a year (Sharpe 0.08), short side 0.42% (Sharpe 0.25; positive = its names lagged the market); long share 26%. Raw: long 8.01%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.19% | -0.19 | 0.19 |
| mid | -7% | -0.04% | -0.03 | 0.32 |
| high | 140% | 0.79% | 0.57 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.090% | 15.9% | 1847 |
| OIS@2004-01-02 | OIS | -0.076% | -13.5% | 2075 |
| WFR@2004-01-02 | SUNE | -0.066% | -11.8% | 650 |
| PTCT@2013-06-20 | PTCT | 0.064% | 11.4% | 1826 |
| GMCR@2004-01-02 |  | 0.063% | 11.2% | 1068 |
| CLVS@2011-11-16 | CLVS | -0.061% | -10.8% | 1863 |
| STRP@2013-08-01 |  | -0.061% | -10.8% | 565 |
| MDCO@2004-01-02 |  | -0.059% | -10.4% | 2034 |
| FOLD@2007-05-31 | FOLD | -0.058% | -10.4% | 1783 |
| MRTX@2013-07-15 | MRTX | -0.055% | -9.7% | 1002 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00620 | 71.9% | 0.4457% | 7.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00515 | -82.8% | 0.4268% | 7.6% | yes |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00756 | 51.7% | 0.3911% | 6.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00438 | 87.0% | 0.3809% | 6.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00459 | 74.6% | 0.3423% | 6.1% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00538 | 60.2% | -0.3240% | -5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2874% | 5.1% |  |
| 2017-05-08 | STRP@2013-08-01 | STRP | -0.00802 | 33.0% | -0.2646% | -4.7% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.00465 | -54.2% | -0.2516% | -4.5% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00533 | -46.1% | -0.2458% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 98% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.60% against -0.47%).
- Against the market: long side -0.50% a year (Sharpe -0.18), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 106%. Raw: long 7.37%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.49% | -0.32 | 0.17 |
| mid | 113% | -0.53% | -0.27 | 0.29 |
| high | -117% | 0.55% | 0.25 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.131% | 27.8% | 592 |
| HRTX@2014-01-23 | HRTX | 0.122% | -25.9% | 279 |
| GBT@2015-08-12 | GBT | 0.119% | -25.2% | 460 |
| JCP@2004-01-02 | JCP | -0.110% | 23.3% | 893 |
| AVII@2004-01-02 | SRPT | 0.104% | -22.0% | 1054 |
| ICPT@2012-10-11 | ICPT | 0.100% | -21.3% | 682 |
| ANGI@2011-11-17 | ANGI | -0.100% | 21.1% | 467 |
| WFR@2004-01-02 | SUNE | -0.097% | 20.5% | 395 |
| VVUS@2004-01-02 | VVUS | 0.096% | -20.3% | 318 |
| PLUG@2004-01-02 | PLUG | -0.095% | 20.2% | 316 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01241 | 77.5% | 0.9618% | -20.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00962 | 95.2% | -0.9157% | 19.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01125 | -61.9% | -0.6970% | 14.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00772 | 87.0% | 0.6713% | -14.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.01197 | 52.9% | 0.6333% | -13.4% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00905 | 63.2% | 0.5720% | -12.1% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01100 | 51.7% | -0.5686% | 12.1% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | 0.01344 | -41.2% | -0.5541% | 11.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.01077 | -50.7% | 0.5462% | -11.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00847 | -60.0% | 0.5085% | -10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.09 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **83,939**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
