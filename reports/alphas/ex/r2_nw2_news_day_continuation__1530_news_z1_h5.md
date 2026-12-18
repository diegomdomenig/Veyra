# r2_nw2_news_day_continuation__1530_news_z1_h5

[1530] any non-LIST article known by 15:30 of t (not earnings), |z1530[t]| >= 1, H = 5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.07 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 109% / 37% / 18% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.45% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.46 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.46 |
| residual Sharpe after momentum and reversal | 1.07 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.49 |
| rank IC x 100 | -0.02 | -0.06 |
| IC t-stat | -0.40 | -0.98 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.51 |
| Sharpe, gross, best-net half-life | 0.24 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.43 | **1.07** | 0.03 | -0.62 | 0.34 |
| unsmoothed (h0) | 0.41 | 0.80 | 0.01 | -0.63 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.35 | -0.34 | -0.02 | 0.12 | -0.05 | -0.15 | 0.44 | 0.30 | 0.17 | 0.23 | -0.22 | -0.27 | -0.17 | -0.21 | 0.12 | 0.41 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.41 | -7.70% | 9.82% | 77.9% |
| 2 | -0.81 | 0.43 | -3.22% | 4.66% | 37.0% |
| 5 | -0.64 | 0.34 | -1.95% | 2.75% | 21.8% |
| 10 | -0.56 | 0.21 | -1.45% | 1.74% | 13.8% |
| 20 | -0.42 | 0.17 | -0.97% | 1.11% | 8.8% |
| 40 | -0.26 | 0.21 | -0.56% | 0.77% | 6.1% |
| 60 | -0.17 | 0.24 | -0.38% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.02 | 0.05 | 0.02 | 0.05 | 0.06 | -0.01 | -0.03 | -0.02 | 0.01 | -0.03 | 0.03 | 0.02 | 0.03 | 0.04 | 0.05 | 0.04 | -0.07 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.25 | -1.40 | -0.20 | -2.40 | 0.02 | -0.43 |
| 2013 | -0.02 | 1.19 | -0.90 | 1.94 | -0.86 | 0.70 | 0.13 |
| 2014 | -0.12 | 1.23 | -0.58 | 0.40 | -2.27 | 0.64 | 0.17 |
| 2015 | 0.22 | 0.30 | -1.06 | 0.15 | -1.61 | 1.54 | 1.10 |
| 2016 | -0.07 | -0.61 | -2.07 | -0.81 | -2.58 | -2.24 | -2.74 |
| 2017 | -0.12 | 1.51 | -0.10 | 1.59 | -0.54 | 2.17 | 1.68 |
| 2018 | -0.07 | -0.41 | -2.08 | -0.40 | -2.78 | 0.43 | 0.00 |
| 2019 | -0.10 | 1.54 | 0.14 | 1.69 | -0.18 | 0.07 | -0.42 |
| 2020 | -0.18 | -0.41 | -1.06 | -0.64 | -1.68 | -0.82 | -1.09 |
| 2021 | 0.16 | 1.07 | 0.09 | 1.50 | 0.14 | 1.09 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.43

- Top 1% of name-days: 109% of the gross P&L (37% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.73% against 1.70%).
- Against the market: long side 0.09% a year (Sharpe 0.03), short side 1.59% (Sharpe 0.51; positive = its names lagged the market); long share 5%. Raw: long 7.96%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.04% | 0.57 | 0.21 |
| mid | 55% | 0.94% | 0.41 | 0.31 |
| high | -17% | -0.28% | -0.12 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.209% | 12.3% | 754 |
| CLVS@2011-11-16 | CLVS | 0.126% | 7.4% | 1765 |
| HRTX@2014-01-23 | HRTX | -0.115% | -6.8% | 1583 |
| AIMT@2015-08-06 |  | -0.113% | -6.7% | 849 |
| MDCO@2004-01-02 |  | 0.104% | 6.1% | 2034 |
| NKTR@2004-01-02 | NKTR | 0.102% | 6.0% | 2477 |
| XENT@2014-07-24 | XENT | -0.096% | -5.7% | 1576 |
| NVAX@2004-01-02 | NVAX | -0.092% | -5.4% | 972 |
| MNK@2013-07-01 | MNK | 0.089% | 5.3% | 1295 |
| ANGI@2011-11-17 | ANGI | 0.088% | 5.2% | 1969 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00687 | 171.6% | -1.1792% | -7.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01612 | -61.9% | 0.9985% | 5.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01137 | 77.5% | -0.8817% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00906 | 95.2% | 0.8629% | 5.1% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.01403 | 52.9% | -0.7421% | -4.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.01109 | 57.0% | 0.6322% | 3.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01654 | 37.5% | -0.6209% | -3.7% |  |
| 2015-12-01 | TERP@2014-07-18 | TERP | -0.01900 | 32.6% | -0.6194% | -3.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01142 | -49.7% | -0.5675% | -3.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00454 | 121.7% | 0.5521% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 93% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.53% against 2.38%).
- Against the market: long side -0.16% a year (Sharpe -0.04), short side 2.52% (Sharpe 0.59; positive = its names lagged the market); long share -7%. Raw: long 7.70%, short -5.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.68% | 0.58 | 0.20 |
| mid | 27% | 0.63% | 0.19 | 0.30 |
| high | 3% | 0.06% | 0.02 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.257% | 10.8% | 73 |
| AIMT@2015-08-06 | AIMT | -0.186% | -7.8% | 95 |
| AVII@2004-01-02 | SRPT | -0.173% | -7.3% | 462 |
| CLVS@2011-11-16 | CLVS | 0.167% | 7.0% | 301 |
| GME@2004-01-02 | GME | 0.159% | 6.7% | 261 |
| HRTX@2014-01-23 | HRTX | -0.156% | -6.6% | 140 |
| AERI@2013-10-25 | AERI | 0.156% | 6.6% | 183 |
| PTCT@2013-06-20 | PTCT | -0.149% | -6.3% | 305 |
| NLNK@2011-11-11 | NLNK | 0.145% | 6.1% | 151 |
| SRNE@2013-10-25 | SRNE | -0.144% | -6.1% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.01145 | 171.6% | -1.9645% | -8.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.02400 | 68.1% | 1.6335% | 6.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02111 | 72.0% | 1.5202% | 6.4% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.04240 | 35.7% | -1.5121% | -6.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01081 | 134.8% | 1.4576% | 6.1% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.02843 | -49.7% | -1.4125% | -6.0% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.02582 | 52.9% | -1.3662% | -5.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01653 | 77.5% | -1.2817% | -5.4% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.04314 | 28.3% | -1.2220% | -5.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01859 | -61.9% | 1.1519% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.06 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **25,328**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
