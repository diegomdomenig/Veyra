# r2_nw2_news_day_continuation__1530_news_z15_h5

[1530] as __1530_news_z2_h5 with |z1530[t]| >= 1.5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.99 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.53 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 112% / 47% / -6% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.09% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.44 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.44 |
| residual Sharpe after momentum and reversal | 0.99 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.47 |
| rank IC x 100 | -0.06 | -0.09 |
| IC t-stat | -1.16 | -1.46 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.42 |
| Sharpe, gross, best-net half-life | 0.05 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.39 |
| best-net half-life | 60 | 5 |
| style R² | 0.34 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.99** | 0.05 | -0.65 | 0.23 |
| unsmoothed (h0) | 0.42 | 0.72 | 0.00 | -0.68 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.36 | -0.33 | -0.02 | 0.12 | -0.04 | -0.15 | 0.36 | 0.29 | 0.13 | 0.20 | -0.17 | -0.24 | -0.15 | -0.20 | 0.09 | 0.34 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.42 | -7.11% | 10.18% | 80.8% |
| 2 | -0.48 | 0.51 | -2.43% | 4.73% | 37.5% |
| 5 | -0.43 | 0.37 | -1.60% | 2.72% | 21.6% |
| 10 | -0.47 | 0.18 | -1.40% | 1.69% | 13.4% |
| 20 | -0.44 | 0.07 | -1.11% | 1.05% | 8.3% |
| 40 | -0.37 | 0.04 | -0.88% | 0.72% | 5.7% |
| 60 | -0.33 | 0.05 | -0.76% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | 0.04 | 0.04 | 0.03 | 0.05 | -0.12 | -0.03 | -0.11 | -0.08 | -0.10 | -0.03 | -0.02 | 0.03 | 0.03 | 0.04 | 0.01 | -0.05 | -0.12 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.43 | -0.72 | 0.18 | -1.55 | 0.23 | -0.17 |
| 2013 | 0.02 | 1.31 | -0.34 | 1.69 | -0.41 | 0.17 | -0.35 |
| 2014 | -0.09 | 0.61 | -0.76 | -0.01 | -2.03 | 0.05 | -0.35 |
| 2015 | 0.13 | 0.07 | -1.00 | 0.15 | -1.18 | 1.34 | 0.92 |
| 2016 | -0.29 | -0.25 | -1.32 | -0.79 | -2.10 | -2.12 | -2.56 |
| 2017 | -0.12 | 1.57 | 0.38 | 1.64 | 0.10 | 1.70 | 1.26 |
| 2018 | -0.23 | -0.53 | -1.80 | -0.65 | -2.40 | 0.34 | -0.07 |
| 2019 | 0.08 | 2.11 | 1.06 | 1.78 | 0.39 | 0.22 | -0.21 |
| 2020 | -0.16 | 0.00 | -0.60 | 0.01 | -0.87 | -0.90 | -1.14 |
| 2021 | 0.00 | 0.56 | -0.20 | 0.73 | -0.21 | 0.41 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 112% of the gross P&L (47% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.53% against 2.54%).
- Against the market: long side 0.58% a year (Sharpe 0.15), short side 1.96% (Sharpe 0.48; positive = its names lagged the market); long share 23%. Raw: long 8.45%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.85% | 0.34 | 0.22 |
| mid | 73% | 1.85% | 0.60 | 0.32 |
| high | -6% | -0.16% | -0.06 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.314% | 12.4% | 754 |
| HRTX@2014-01-23 | HRTX | -0.185% | -7.3% | 1580 |
| NVAX@2004-01-02 | NVAX | -0.167% | -6.6% | 865 |
| MRNA@2018-12-07 | MRNA | 0.160% | 6.3% | 524 |
| XENT@2014-07-24 | XENT | -0.140% | -5.5% | 1576 |
| AVII@2004-01-02 | SRPT | -0.138% | -5.4% | 2326 |
| MDCO@2004-01-02 |  | 0.136% | 5.4% | 2034 |
| ALLK@2018-07-19 | ALLK | -0.133% | -5.2% | 513 |
| EBS@2006-11-15 | EBS | 0.131% | 5.1% | 2517 |
| GBT@2015-08-12 | GBT | -0.130% | -5.1% | 1277 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03100 | -61.9% | 1.9206% | 7.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02022 | 77.5% | -1.5678% | -6.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01257 | 95.2% | 1.1968% | 4.7% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.01970 | 52.9% | -1.0425% | -4.1% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.01979 | 51.7% | 1.0230% | 4.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.02509 | 37.5% | -0.9421% | -3.7% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.02789 | 32.6% | -0.9094% | -3.6% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.03190 | 27.9% | 0.8915% | 3.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01517 | 57.0% | 0.8648% | 3.4% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.02995 | -28.7% | -0.8609% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 79% of the gross P&L (17% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 3.56% against 3.32%).
- Against the market: long side 0.67% a year (Sharpe 0.12), short side 2.62% (Sharpe 0.45; positive = its names lagged the market); long share 20%. Raw: long 8.52%, short -5.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.25% | 0.30 | 0.22 |
| mid | 66% | 2.20% | 0.47 | 0.31 |
| high | -4% | -0.13% | -0.03 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.542% | -16.3% | 330 |
| RETA@2016-05-26 | RETA | 0.376% | 11.3% | 60 |
| MRNA@2018-12-07 | MRNA | 0.337% | 10.1% | 170 |
| HRTX@2014-01-23 | HRTX | -0.289% | -8.7% | 115 |
| NVAX@2004-01-02 | NVAX | -0.250% | -7.5% | 165 |
| ITCI@2014-01-31 | ITCI | 0.228% | 6.9% | 80 |
| EBIX@2004-01-02 | EBIX | 0.222% | 6.7% | 150 |
| MYOK@2015-10-29 | MYOK | 0.213% | 6.4% | 71 |
| NLNK@2011-11-11 | NLNK | 0.210% | 6.3% | 105 |
| EBS@2006-11-15 | EBS | 0.209% | 6.3% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.04127 | 68.1% | 2.8088% | 8.5% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.07820 | 35.7% | -2.7888% | -8.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.05299 | -49.7% | -2.6324% | -7.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02862 | 72.0% | 2.0612% | 6.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01476 | 134.8% | 1.9895% | 6.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.03068 | 62.5% | -1.9185% | -5.8% |  |
| 2020-05-12 | MYOK@2015-10-29 | MYOK | 0.11096 | 15.9% | 1.7623% | 5.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.02844 | -61.9% | 1.7621% | 5.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.03311 | 52.9% | -1.7518% | -5.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02235 | 77.5% | -1.7331% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.04 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **25,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
