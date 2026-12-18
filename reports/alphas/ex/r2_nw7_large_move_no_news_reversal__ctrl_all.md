# r2_nw7_large_move_no_news_reversal__ctrl_all

Control (tail reversal): minus z[k] on every name with |z[k]| >= 2.5, news or not, decayed over k+1 .. k+10.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.40 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.76 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 17% / 8% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 7.4% |
| cost-model cost a year | 2.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.68% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.40 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.03 | -0.07 |
| residual Sharpe after momentum and reversal | 0.40 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.46 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 1.68 | 1.49 |
| P&L t-stat, gross, unsmoothed | 0.09 | -0.22 |
| Sharpe, gross, best-net half-life | 0.64 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.44 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.69 | **0.40** | -0.11 | 0.37 | 0.36 |
| unsmoothed (h0) | 0.03 | -0.62 | -0.02 | 0.68 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.31 | -0.02 | -0.11 | 0.05 | 0.25 | -0.31 | -0.45 | -0.02 | -0.24 | 0.17 | 0.25 | 0.21 | 0.19 | 0.00 | 0.44 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.47 | 0.03 | -5.70% | 5.58% | 44.2% |
| 2 | -0.59 | 0.43 | -1.97% | 3.16% | 25.0% |
| 5 | -0.20 | 0.61 | -0.58% | 2.06% | 16.3% |
| 10 | 0.03 | 0.69 | 0.07% | 1.38% | 11.0% |
| 20 | 0.12 | 0.64 | 0.26% | 0.93% | 7.4% |
| 40 | 0.01 | 0.43 | 0.03% | 0.69% | 5.4% |
| 60 | -0.07 | 0.30 | -0.16% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.17 | 0.17 | 0.16 | 0.13 | 0.11 | 0.09 | 0.06 | 0.08 | 0.12 | 0.13 | 0.06 | 0.06 | 0.06 | 0.09 | 0.10 | 0.16 | 0.13 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.51 | 0.51 | 1.10 | -1.25 | 1.34 | 0.61 |
| 2013 | -0.01 | -1.72 | -3.00 | -3.05 | -5.81 | -1.29 | -2.23 |
| 2014 | -0.16 | -0.37 | -1.27 | -2.63 | -4.50 | -0.38 | -1.04 |
| 2015 | -0.30 | -0.29 | -1.14 | -0.11 | -1.87 | -0.02 | -0.63 |
| 2016 | 0.24 | 0.50 | -0.37 | 0.11 | -1.68 | 0.98 | 0.30 |
| 2017 | 0.07 | -0.89 | -1.88 | -1.17 | -3.12 | -0.87 | -1.57 |
| 2018 | 0.54 | 0.62 | -0.38 | 1.92 | -0.19 | 0.11 | -0.62 |
| 2019 | 0.07 | 0.88 | 0.07 | -0.47 | -2.38 | 0.93 | 0.31 |
| 2020 | 0.45 | 1.56 | 1.26 | 0.87 | 0.09 | 1.59 | 1.33 |
| 2021 | 0.17 | 3.05 | 2.31 | 1.19 | -0.12 | 2.21 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.69

- Top 1% of name-days: 76% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.83% against 1.71%).
- Against the market: long side 0.94% a year (Sharpe 0.58), short side 0.77% (Sharpe 0.54; positive = its names lagged the market); long share 55%. Raw: long 8.81%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.25% | 0.23 | 0.34 |
| mid | 35% | 0.60% | 0.51 | 0.34 |
| high | 50% | 0.86% | 0.74 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.045% | -2.6% | 1984 |
| SGMO@2004-01-02 | SGMO | 0.041% | 2.4% | 1872 |
| AVII@2004-01-02 | SRPT | 0.041% | 2.4% | 2325 |
| OSTK@2004-01-02 | OSTK | -0.038% | -2.2% | 2153 |
| VSTO@2015-02-10 | VSTO | 0.037% | 2.2% | 1447 |
| AERI@2013-10-25 | AERI | 0.036% | 2.1% | 1693 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 2.0% | 2282 |
| CCXI@2012-02-08 | CCXI | 0.035% | 2.0% | 453 |
| AAOI@2013-09-26 | AAOI | -0.033% | -2.0% | 1553 |
| EBS@2006-11-15 | EBS | 0.033% | 1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00219 | 172.2% | -0.3772% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00135 | 230.9% | -0.3120% | -1.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00613 | -41.2% | 0.2526% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2517% | 1.5% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00356 | -60.0% | -0.2139% | -1.3% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | 0.01008 | -21.1% | -0.2122% | -1.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00428 | -49.5% | -0.2119% | -1.2% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00604 | 34.8% | -0.2105% | -1.2% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00301 | 65.4% | -0.1972% | -1.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00211 | -91.8% | -0.1935% | -1.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: -799% of the gross P&L (15% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.29% against 0.12%).
- Against the market: long side -0.10% a year (Sharpe -0.04), short side 0.23% (Sharpe 0.08; positive = its names lagged the market); long share -74%. Raw: long 7.77%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 323% | 0.40% | 0.20 | 0.34 |
| mid | 169% | 0.21% | 0.10 | 0.34 |
| high | -392% | -0.49% | -0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.164% | 131.6% | 409 |
| OSTK@2004-01-02 | OSTK | -0.135% | -108.4% | 451 |
| RETA@2016-05-26 | RETA | -0.127% | -101.6% | 185 |
| WVE@2015-11-11 | WVE | -0.103% | -82.2% | 174 |
| PRVB@2018-07-24 | PRVB | 0.094% | 75.1% | 105 |
| MNTA@2004-06-22 | MNTA | 0.091% | 72.5% | 530 |
| AVN@2004-01-02 | AVNR | -0.088% | -70.4% | 25 |
| RECN@2004-01-02 | RGP | 0.086% | 69.1% | 484 |
| ARCT@2017-11-16 | ARCT | 0.084% | 67.4% | 88 |
| HRTX@2014-01-23 | HRTX | 0.081% | 64.8% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-25 | GEB@2004-01-02 | INO | -0.03593 | 30.9% | -1.1109% | -89.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00864 | 95.2% | -0.8224% | -65.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00945 | 85.3% | -0.8064% | -64.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01159 | 65.4% | -0.7577% | -60.7% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | -0.02356 | -28.7% | 0.6773% | 54.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00708 | -87.3% | -0.6185% | -49.6% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00789 | 73.9% | -0.5830% | -46.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00477 | 121.7% | 0.5806% | 46.5% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.02045 | 27.9% | -0.5715% | -45.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00306 | 172.2% | -0.5275% | -42.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.09 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **52,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
