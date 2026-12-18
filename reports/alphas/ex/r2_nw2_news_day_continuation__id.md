# r2_nw2_news_day_continuation__id

As main with x = zi[k], the industry-adjusted open -> close move of k over its own sigma63.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.46** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.51 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 23% / 65% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 5.8% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.29 |
| best-gross half-life | 40 | 2 |
| Sharpe, gross, unsmoothed | -0.05 | 0.24 |
| residual Sharpe after momentum and reversal | 0.51 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.29 |
| rank IC x 100 | -0.02 | 0.02 |
| IC t-stat | -0.52 | 0.40 |
| P&L t-stat, gross, unsmoothed | -0.14 | 0.73 |
| Sharpe, gross, best-net half-life | 0.46 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.16 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.46 | **0.51** | 0.12 | -0.09 | 0.09 |
| unsmoothed (h0) | -0.05 | 0.18 | 0.01 | -0.54 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | -0.03 | 0.07 | -0.06 | -0.10 | 0.24 | 0.13 | 0.11 | 0.16 | -0.11 | -0.10 | -0.06 | -0.06 | 0.05 | 0.11 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | -0.05 | -10.70% | 10.11% | 80.3% |
| 2 | -0.86 | 0.15 | -4.24% | 4.75% | 37.7% |
| 5 | -0.57 | 0.25 | -2.09% | 2.75% | 21.8% |
| 10 | -0.37 | 0.31 | -1.07% | 1.71% | 13.5% |
| 20 | -0.16 | 0.40 | -0.37% | 1.06% | 8.4% |
| 40 | -0.01 | 0.46 | -0.01% | 0.72% | 5.8% |
| 60 | -0.01 | 0.41 | -0.02% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | -0.02 | 0.06 | 0.11 | 0.01 | 0.05 | 0.09 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | 0.02 | 0.03 | 0.06 | 0.05 | -0.01 | 0.00 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.29 | -0.37 | -1.09 | -2.76 | 0.29 | -0.37 |
| 2013 | 0.02 | -0.29 | -0.95 | -0.40 | -2.52 | -0.29 | -0.95 |
| 2014 | -0.15 | 0.05 | -0.48 | -2.30 | -4.38 | 0.05 | -0.48 |
| 2015 | -0.07 | -0.44 | -0.94 | -1.12 | -3.00 | -0.44 | -0.94 |
| 2016 | 0.06 | 0.91 | 0.41 | 0.07 | -1.39 | 0.91 | 0.41 |
| 2017 | 0.13 | 0.38 | -0.14 | 1.38 | -0.39 | 0.38 | -0.14 |
| 2018 | 0.02 | 1.17 | 0.68 | -0.49 | -2.05 | 1.17 | 0.68 |
| 2019 | -0.01 | 0.96 | 0.56 | 0.26 | -1.08 | 0.96 | 0.56 |
| 2020 | 0.10 | 0.44 | 0.09 | 1.12 | 0.19 | 0.44 | 0.09 |
| 2021 | -0.13 | 0.69 | 0.29 | 0.33 | -0.93 | 0.69 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.46

- Top 1% of name-days: 26% of the gross P&L (23% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.97% against 0.96%).
- Against the market: long side 0.08% a year (Sharpe 0.04), short side 0.86% (Sharpe 0.41; positive = its names lagged the market); long share 9%. Raw: long 7.96%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.62% | 0.50 | 0.26 |
| mid | 30% | 0.29% | 0.22 | 0.32 |
| high | 5% | 0.05% | 0.05 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.134% | 13.9% | 1257 |
| ITCI@2014-01-31 | ITCI | -0.114% | -11.9% | 1584 |
| VRX@2004-01-02 | BHC | 0.100% | 10.4% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.087% | 9.0% | 1852 |
| TXG@2019-09-12 | TXG | 0.077% | 8.0% | 330 |
| PLUG@2004-01-02 | PLUG | 0.071% | 7.4% | 419 |
| WFR@2004-01-02 | SUNE | 0.069% | 7.2% | 578 |
| ACAD@2004-05-27 | ACAD | 0.067% | 7.0% | 2211 |
| DPII@2004-01-02 | INFI | 0.067% | 7.0% | 914 |
| ERII@2008-07-02 | ERII | 0.066% | 6.9% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.04487 | -22.6% | 1.0120% | 10.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00221 | 295.4% | -0.6523% | -6.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00832 | 64.4% | 0.5355% | 5.6% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01507 | -30.0% | -0.4518% | -4.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00413 | 103.9% | 0.4294% | 4.5% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.02390 | -16.8% | 0.4008% | 4.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00446 | -86.4% | -0.3853% | -4.0% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00470 | -75.9% | 0.3567% | 3.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00572 | 51.7% | -0.2958% | -3.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00427 | -68.0% | 0.2902% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 208% of the gross P&L (16% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.17% against -0.34%).
- Against the market: long side -0.34% a year (Sharpe -0.06), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 113%. Raw: long 7.64%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -402% | 1.35% | 0.33 | 0.23 |
| mid | -355% | 1.19% | 0.24 | 0.30 |
| high | 857% | -2.87% | -0.76 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.589% | -175.8% | 56 |
| VVUS@2004-01-02 | VVUS | -0.477% | 142.4% | 133 |
| TKMR@2010-11-15 | TKMR | -0.370% | 110.4% | 39 |
| ITEK@2015-02-18 | RCKT | 0.338% | -100.8% | 57 |
| FLR@2004-01-02 | FLR | -0.314% | 93.9% | 246 |
| ZFGN@2014-06-19 | ZFGN | -0.296% | 88.4% | 23 |
| VRX@2004-01-02 | BHC | -0.294% | 87.7% | 514 |
| INSY@2013-05-02 | INSY | 0.289% | -86.4% | 234 |
| BIIB@2004-01-02 | BIIB | -0.285% | 85.1% | 432 |
| CARA@2014-01-31 | CARA | 0.281% | -83.9% | 116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04724 | 77.5% | -3.6630% | 109.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04918 | -61.9% | 3.0466% | -91.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.03576 | 83.4% | 2.9819% | -89.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.04779 | 57.0% | 2.7236% | -81.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03838 | 68.1% | 2.6124% | -78.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.05047 | 44.0% | -2.2195% | 66.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.03936 | -50.7% | -1.9961% | 59.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.03477 | 57.0% | -1.9810% | 59.2% |  |
| 2021-01-29 | NABI@2004-01-02 | VXRT | -0.05740 | 34.3% | -1.9692% | 58.9% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.07196 | -26.7% | -1.9184% | 57.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.03 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **24,180**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
