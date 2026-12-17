# r2_ps11_voltime_rev__z5_hi

-Z_5 to t-1 only after heavy volume (av_5 > 0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.30 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.70 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 111% / 31% / -5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 1.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.46 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.10 | 0.05 |
| residual Sharpe after momentum and reversal | 0.30 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.55 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.77 | -0.29 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.15 |
| Sharpe, gross, best-net half-life | 0.58 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.32 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.61 | **0.30** | -0.13 | 0.54 | 0.34 |
| unsmoothed (h0) | 0.10 | -0.56 | -0.02 | 1.03 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | -0.04 | -0.07 | 0.01 | 0.14 | -0.25 | -0.41 | -0.02 | -0.25 | 0.12 | 0.20 | 0.15 | 0.07 | -0.04 | 0.32 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.10 | -9.91% | 10.20% | 81.0% |
| 2 | -0.69 | 0.45 | -3.11% | 4.90% | 38.9% |
| 5 | -0.27 | 0.61 | -0.95% | 2.88% | 22.9% |
| 10 | -0.11 | 0.58 | -0.32% | 1.80% | 14.3% |
| 20 | -0.15 | 0.37 | -0.40% | 1.16% | 9.2% |
| 40 | -0.31 | 0.09 | -0.83% | 0.83% | 6.6% |
| 60 | -0.37 | -0.02 | -1.04% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.01 | 0.01 | 0.01 | 0.06 | 0.02 | 0.02 | 0.02 | 0.06 | 0.03 | 0.00 | 0.01 | 0.03 | 0.05 | 0.03 | 0.14 | 0.10 | 0.03 | 0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.27 | 1.07 | 2.43 | -0.38 | 2.08 | 1.23 |
| 2013 | -0.09 | -1.86 | -3.38 | -1.42 | -4.47 | -1.76 | -2.86 |
| 2014 | -0.09 | 0.05 | -1.11 | -1.40 | -4.01 | -0.23 | -1.12 |
| 2015 | -0.25 | -1.05 | -2.17 | -1.29 | -3.67 | -1.09 | -1.90 |
| 2016 | -0.10 | 0.14 | -0.94 | -0.59 | -2.76 | 0.34 | -0.50 |
| 2017 | 0.05 | 1.53 | 0.32 | -0.14 | -2.79 | 1.39 | 0.50 |
| 2018 | 0.16 | 0.53 | -0.57 | 2.24 | -0.17 | -0.10 | -0.93 |
| 2019 | -0.16 | -0.02 | -1.01 | -0.60 | -2.75 | 0.28 | -0.54 |
| 2020 | -0.25 | 1.28 | 0.79 | 0.08 | -0.92 | 1.51 | 1.09 |
| 2021 | -0.03 | 1.67 | 1.02 | 0.97 | -0.33 | 1.58 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.61

- Top 1% of name-days: 111% of the gross P&L (31% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.39% against 2.18%).
- Against the market: long side 0.09% a year (Sharpe 0.04), short side 2.09% (Sharpe 0.62; positive = its names lagged the market); long share 4%. Raw: long 7.91%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.52% | 0.30 | 0.35 |
| mid | 20% | 0.44% | 0.23 | 0.36 |
| high | 56% | 1.22% | 0.72 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.138% | -6.3% | 838 |
| GPRO@2014-06-26 | GPRO | 0.131% | 6.0% | 1182 |
| ITCI@2014-01-31 | ITCI | -0.131% | -6.0% | 1584 |
| EROS@2013-11-13 | EROS | -0.122% | -5.6% | 946 |
| INHX@2004-06-04 |  | 0.111% | 5.1% | 38 |
| OSTK@2004-01-02 | OSTK | -0.101% | -4.6% | 2178 |
| SGMS@2004-01-02 | SGMS | -0.087% | -4.0% | 2517 |
| FCEL@2004-01-02 | FCEL | 0.082% | 3.8% | 251 |
| CARA@2014-01-31 | CARA | 0.079% | 3.6% | 1297 |
| IMMU@2004-01-02 |  | 0.077% | 3.5% | 924 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00589 | 193.5% | -1.1389% | -5.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00764 | 140.1% | 1.0699% | 4.9% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.01102 | 58.5% | -0.6446% | -3.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00458 | 134.8% | -0.6175% | -2.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00790 | 74.6% | 0.5893% | 2.7% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01412 | -41.2% | 0.5817% | 2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00504 | 112.4% | -0.5665% | -2.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00637 | 87.0% | 0.5545% | 2.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00882 | -62.2% | -0.5483% | -2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00526 | 99.8% | 0.5251% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 100% of the gross P&L (13% of the absolute contributions); top 10 names: -135%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.72% against 0.54%).
- Against the market: long side -1.68% a year (Sharpe -0.43), short side 2.24% (Sharpe 0.43; positive = its names lagged the market); long share -302%. Raw: long 6.15%, short -5.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.28% | -0.10 | 0.36 |
| mid | 66% | 0.36% | 0.11 | 0.36 |
| high | 86% | 0.47% | 0.17 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.264% | -48.7% | 413 |
| RETA@2016-05-26 | RETA | -0.212% | -39.1% | 142 |
| IMMU@2004-01-02 |  | 0.160% | 29.5% | 205 |
| GME@2004-01-02 | GME | -0.158% | -29.2% | 283 |
| CYTK@2004-04-29 | CYTK | 0.151% | 27.9% | 211 |
| CONN@2004-01-02 | CONN | -0.138% | -25.5% | 278 |
| LEAP@2005-06-29 |  | -0.136% | -25.1% | 86 |
| EROS@2013-11-13 | EROS | -0.134% | -24.7% | 172 |
| SRG@2015-07-06 | SRG | -0.122% | -22.6% | 145 |
| CORT@2004-04-14 | CORT | 0.122% | 22.5% | 174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01658 | 99.8% | 1.6547% | 30.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01302 | 112.4% | -1.4634% | -27.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01486 | -84.5% | 1.2559% | 23.2% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00738 | 140.1% | 1.0341% | 19.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01069 | 95.2% | -1.0175% | -18.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00833 | 121.7% | 1.0139% | 18.7% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.01609 | -60.0% | -0.9655% | -17.8% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01680 | 57.0% | -0.9573% | -17.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.01245 | 71.6% | -0.8909% | -16.5% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.02192 | -38.4% | 0.8414% | 15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.09 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **4,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
