# r2_ps6_rev_ex_jump__jmp_quiet

Jump term alone for quiet jumps (|z| > 3 on dollar volume at or below its norm), neutral elsewhere: mirror of the volume condition.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.16 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 97% / 24% / 104% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.33 |
| IC t-stat (Newey-West, 10 lags) | -1.22 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0089 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 3.9% |
| cost-model cost a year | 3.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.34% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.37.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.25 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.50 | -0.59 |
| residual Sharpe after momentum and reversal | 0.36 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | -0.27 |
| rank IC x 100 | -0.21 | -0.11 |
| IC t-stat | -1.22 | -1.15 |
| P&L t-stat, gross, unsmoothed | -1.18 | -1.79 |
| Sharpe, gross, best-net half-life | 0.17 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.39 |
| best-net half-life | 60 | 20 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.36** | 0.03 | -0.26 | 0.06 |
| unsmoothed (h0) | -0.50 | -0.25 | 0.03 | -0.31 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | -0.01 | 0.03 | 0.03 | -0.09 | 0.02 | 0.23 | -0.05 | 0.05 | -0.02 | -0.07 | -0.05 | -0.05 | -0.04 | 0.08 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.50 | -2.40% | 0.74% | 5.8% |
| 2 | -0.20 | -0.04 | -0.84% | 0.66% | 5.2% |
| 5 | -0.03 | 0.13 | -0.11% | 0.59% | 4.7% |
| 10 | -0.15 | 0.00 | -0.71% | 0.64% | 5.1% |
| 20 | -0.20 | -0.02 | -0.79% | 0.59% | 4.7% |
| 40 | -0.05 | 0.14 | -0.20% | 0.58% | 4.6% |
| 60 | -0.02 | 0.17 | -0.09% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.18 | -0.07 | 0.13 | -0.02 | -0.07 | 0.07 | 0.23 | 0.20 | 0.09 | -0.02 | -0.15 | 0.11 | 0.16 | 0.16 | 0.19 | -0.09 | -0.03 | 0.07 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.22 | -0.44 | -0.05 | -0.31 | -0.22 | -0.44 |
| 2013 | 0.02 | 0.50 | 0.32 | n/a | n/a | 0.50 | 0.32 |
| 2014 | -0.47 | 0.96 | 0.76 | 0.32 | -0.03 | 0.96 | 0.76 |
| 2015 | -0.52 | -0.22 | -0.39 | -1.15 | -1.32 | -0.22 | -0.39 |
| 2016 | -0.22 | -0.95 | -1.13 | -1.85 | -2.06 | -0.95 | -1.13 |
| 2017 | -0.18 | -0.70 | -0.94 | 0.72 | -0.18 | -0.70 | -0.94 |
| 2018 | 0.43 | 0.62 | 0.32 | 1.19 | 0.63 | 0.62 | 0.32 |
| 2019 | -0.04 | 0.49 | 0.29 | 0.36 | -0.02 | 0.49 | 0.29 |
| 2020 | -0.46 | -0.40 | -0.58 | -0.24 | -0.55 | -0.40 | -0.58 |
| 2021 | -0.18 | 1.74 | 1.48 | -0.92 | -1.36 | 1.74 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 97% of the gross P&L (24% of the absolute contributions); top 10 names: 104%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.58% against 0.65%).
- Against the market: long side 1.02% a year (Sharpe 0.32), short side -0.34% (Sharpe -0.10; positive = its names lagged the market); long share 151%. Raw: long 9.36%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 1.15% | 0.38 | 0.40 |
| mid | -124% | -0.80% | -0.43 | 0.26 |
| high | 47% | 0.30% | 0.21 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GB@2004-01-02 | ITGR | 0.510% | 78.9% | 757 |
| OCN@2004-01-02 | OCN | -0.389% | -60.1% | 310 |
| UHALQ@2004-01-02 | UHAL | 0.331% | 51.2% | 662 |
| BNFT@2013-09-18 | BNFT | -0.288% | -44.6% | 1172 |
| CSE@2004-01-02 | CSE | 0.283% | 43.7% | 310 |
| NNI@2004-01-02 | NNI | 0.261% | 40.3% | 1845 |
| R@2004-01-02 | R | -0.211% | -32.6% | 649 |
| AGX@2007-08-22 | AGX | -0.196% | -30.4% | 1169 |
| NYLD@2013-07-17 | CWEN | 0.196% | 30.3% | 62 |
| ASTM@2004-01-02 | VCEL | 0.179% | 27.6% | 367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | GB@2004-01-02 | GB | 0.22396 | 7.1% | 1.5800% | 24.5% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.01809 | -69.3% | 1.2544% | 19.4% |  |
| 2016-02-24 | BNFT@2013-09-18 | BNFT | -0.05848 | 20.5% | -1.1982% | -18.6% |  |
| 2014-02-19 | EBIX@2004-01-02 | EBIX | 0.11977 | 9.3% | 1.1103% | 17.2% |  |
| 2012-06-21 | SSRI@2004-01-02 | SSRI | 0.12848 | -8.3% | -1.0674% | -16.5% |  |
| 2013-06-20 | EBIX@2004-01-02 | EBIX | 0.02109 | -44.2% | -0.9324% | -14.4% |  |
| 2014-02-03 | GB@2004-01-02 | GB | 0.21030 | -4.1% | -0.8657% | -13.4% |  |
| 2012-06-28 | SSRI@2004-01-02 | SSRI | 0.13958 | -6.1% | -0.8563% | -13.3% |  |
| 2016-02-10 | BNFT@2013-09-18 | BNFT | -0.07846 | 10.9% | -0.8519% | -13.2% |  |
| 2016-01-19 | CWEI@2004-01-02 | CWEI | 0.03708 | -22.9% | -0.8503% | -13.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 74% of the gross P&L (21% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.77% against -1.65%).
- Against the market: long side -0.68% a year (Sharpe -0.30), short side -0.98% (Sharpe -0.30; positive = its names lagged the market); long share 41%. Raw: long 1.06%, short -2.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.29% | -0.13 | 0.03 |
| mid | 80% | -1.31% | -0.56 | 0.02 |
| high | 3% | -0.05% | -0.04 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CJES@2011-07-29 | CJES | -0.598% | 36.3% | 5 |
| SGY@2004-01-02 | SGY | 0.311% | -18.9% | 3 |
| OVAS@2013-04-30 | OVAS | -0.301% | 18.2% | 4 |
| KPTI@2013-11-06 | KPTI | 0.275% | -16.7% | 5 |
| VREX@2017-01-30 | VREX | -0.258% | 15.6% | 14 |
| BBG@2004-12-10 | BBG | -0.234% | 14.2% | 5 |
| BCEI@2011-12-15 | BCEI | -0.227% | 13.8% | 18 |
| PRIM@2008-08-04 | PRIM | -0.192% | 11.7% | 9 |
| TPLM@2010-11-05 | TPLM | -0.169% | 10.3% | 3 |
| RGLS@2012-10-04 | RGLS | 0.150% | -9.1% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.04127 | 69.6% | 2.8745% | -17.5% |  |
| 2015-08-28 | CJES@2011-07-29 | CJES | -0.11339 | 22.1% | -2.5107% | 15.3% |  |
| 2016-01-22 | CWEI@2004-01-02 | CWEI | -0.16263 | 14.8% | -2.4084% | 14.6% |  |
| 2021-02-05 | VREX@2017-01-30 | VREX | -0.12802 | 17.9% | -2.2914% | 13.9% |  |
| 2015-08-27 | CJES@2011-07-29 | CJES | -0.10808 | 20.0% | -2.1615% | 13.1% |  |
| 2016-11-04 | AMED@2004-01-02 | AMED | 0.11223 | -12.7% | -1.4304% | 8.7% |  |
| 2016-01-25 | UCO@2004-01-02 | AROC | 0.09271 | -14.9% | -1.3825% | 8.4% |  |
| 2015-08-26 | LPI@2011-12-15 | LPI | 0.17092 | -7.8% | -1.3409% | 8.1% |  |
| 2015-07-30 | SGY@2004-01-02 | SGY | -0.12406 | -10.6% | 1.3201% | -8.0% |  |
| 2015-08-27 | LPI@2011-12-15 | LPI | 0.21360 | 6.1% | 1.3120% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.29 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **9,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
