# r2_nw2_news_day_continuation__1530_z1

[1530] as __1530 with |z1530[t]| >= 1.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.50 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.26 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 47% / 39% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.31 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.31 |
| residual Sharpe after momentum and reversal | 0.50 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.34 |
| rank IC x 100 | -0.06 | 0.03 |
| IC t-stat | -1.37 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.97 |
| Sharpe, gross, best-net half-life | 0.11 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.28 | **0.50** | 0.07 | -0.37 | 0.09 |
| unsmoothed (h0) | 0.14 | 0.31 | 0.11 | -0.66 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.01 | 0.11 | -0.08 | -0.03 | 0.29 | 0.15 | 0.10 | 0.13 | -0.09 | -0.11 | -0.07 | -0.06 | 0.10 | 0.14 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.14 | -9.10% | 10.45% | 82.9% |
| 2 | -0.46 | 0.28 | -3.14% | 4.78% | 37.9% |
| 5 | -0.33 | 0.28 | -1.62% | 2.72% | 21.6% |
| 10 | -0.40 | 0.11 | -1.50% | 1.65% | 13.1% |
| 20 | -0.38 | 0.05 | -1.13% | 1.02% | 8.1% |
| 40 | -0.25 | 0.11 | -0.67% | 0.70% | 5.6% |
| 60 | -0.23 | 0.11 | -0.58% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.05 | 0.00 | 0.01 | -0.01 | 0.00 | -0.01 | -0.03 | -0.02 | -0.05 | -0.04 | 0.03 | 0.03 | 0.11 | 0.00 | 0.07 | 0.03 | 0.00 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | -0.55 | -1.30 | -0.72 | -1.89 | 0.16 | -0.25 |
| 2013 | -0.09 | 0.35 | -0.63 | 1.41 | -0.04 | 0.80 | 0.38 |
| 2014 | -0.24 | -1.26 | -2.15 | -1.79 | -3.25 | -0.64 | -0.92 |
| 2015 | -0.01 | 0.16 | -0.59 | 0.16 | -0.79 | -0.57 | -0.97 |
| 2016 | -0.09 | -1.40 | -2.05 | -1.04 | -1.92 | -1.48 | -1.91 |
| 2017 | 0.19 | 1.67 | 1.02 | 2.57 | 1.45 | 1.61 | 1.26 |
| 2018 | -0.06 | -0.87 | -1.56 | -0.93 | -2.16 | 0.78 | 0.44 |
| 2019 | -0.22 | 1.45 | 0.93 | 0.55 | -0.41 | 1.21 | 0.89 |
| 2020 | -0.01 | 1.08 | 0.69 | 0.54 | -0.09 | -0.80 | -1.08 |
| 2021 | -0.07 | 0.81 | 0.34 | 0.37 | -0.33 | 0.29 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.28

- Top 1% of name-days: 102% of the gross P&L (47% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.18% against 1.35%).
- Against the market: long side -0.93% a year (Sharpe -0.22), short side 2.28% (Sharpe 0.52; positive = its names lagged the market); long share -69%. Raw: long 6.94%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 1.59% | 0.61 | 0.24 |
| mid | 103% | 1.39% | 0.41 | 0.32 |
| high | -120% | -1.63% | -0.65 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.542% | 40.1% | 611 |
| MNK@2013-07-01 | MNK | 0.345% | 25.5% | 1258 |
| VVUS@2004-01-02 | VVUS | -0.261% | -19.3% | 606 |
| CCXI@2012-02-08 | CCXI | 0.242% | 17.9% | 168 |
| VRX@2004-01-02 | BHC | 0.201% | 14.8% | 2346 |
| RLYP@2013-11-15 |  | -0.197% | -14.6% | 289 |
| FSLR@2006-11-17 | FSLR | -0.183% | -13.6% | 2427 |
| ICPT@2012-10-11 | ICPT | 0.183% | 13.5% | 1897 |
| HRTX@2014-01-23 | HRTX | -0.182% | -13.4% | 1500 |
| HZNP@2011-07-28 | HZNP | -0.168% | -12.4% | 1831 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03970 | -61.9% | 2.4593% | 18.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03021 | 77.5% | -2.3425% | -17.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03082 | 57.0% | 1.7566% | 13.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01251 | 103.9% | 1.2998% | 9.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01064 | 121.7% | 1.2941% | 9.6% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.02661 | 45.5% | 1.2120% | 9.0% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01823 | 61.6% | 1.1230% | 8.3% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.03771 | -28.7% | -1.0840% | -8.0% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.02015 | 51.7% | -1.0419% | -7.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01440 | 72.0% | 1.0375% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 224% of the gross P&L (17% of the absolute contributions); top 10 names: 131%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 1.64% against 1.59%).
- Against the market: long side -0.89% a year (Sharpe -0.11), short side 2.46% (Sharpe 0.29; positive = its names lagged the market); long share -57%. Raw: long 6.65%, short -5.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 307% | 4.87% | 0.73 | 0.23 |
| mid | 46% | 0.73% | 0.10 | 0.30 |
| high | -253% | -4.01% | -0.75 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 1.191% | 75.0% | 41 |
| AVII@2004-01-02 | SRPT | -0.837% | -52.7% | 225 |
| ARCT@2017-11-16 | ARCT | 0.659% | 41.6% | 19 |
| IMMU@2004-01-02 | IMMU | -0.597% | -37.6% | 52 |
| SOLR@2008-07-24 |  | -0.541% | -34.1% | 30 |
| OMER@2009-10-08 | OMER | 0.475% | 29.9% | 135 |
| BA@2004-01-02 | BA | 0.473% | 29.8% | 522 |
| ARDX@2014-06-19 | ARDX | 0.437% | 27.5% | 30 |
| ITCI@2014-01-31 | ITCI | 0.412% | 26.0% | 73 |
| CCXI@2012-02-08 | CCXI | 0.405% | 25.6% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.11043 | 68.1% | 7.5161% | 47.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.06965 | 99.8% | -6.9501% | -43.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.08458 | 72.0% | 6.0918% | 38.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.06440 | 77.5% | -4.9932% | -31.5% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.13007 | 35.7% | -4.6387% | -29.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.07002 | -61.9% | 4.3380% | 27.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.07489 | 57.0% | 4.2681% | 26.9% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.17594 | -19.5% | -3.4269% | -21.6% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.10692 | 28.3% | -3.0282% | -19.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03807 | 73.9% | -2.8113% | -17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.02 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **24,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
