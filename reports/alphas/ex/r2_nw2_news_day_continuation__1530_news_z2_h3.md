# r2_nw2_news_day_continuation__1530_news_z2_h3

[1530] as __1530_news_z2_h5 with H = 3.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.03 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.82 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 114% / 37% / 10% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -3.79 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 40.1% |
| cost-model cost a year | 34.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.48% / 2.98% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.71 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.71 |
| residual Sharpe after momentum and reversal | 1.03 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.87 |
| rank IC x 100 | 0.03 | -0.02 |
| IC t-stat | 0.43 | -0.30 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.30 |
| Sharpe, gross, best-net half-life | 0.74 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.13 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.74 | **1.03** | 0.04 | -0.63 | 0.10 |
| unsmoothed (h0) | 0.66 | 0.79 | 0.04 | -0.55 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.12 | -0.01 | 0.00 | -0.01 | -0.03 | 0.02 | 0.35 | -0.07 | 0.04 | -0.00 | -0.03 | -0.03 | -0.03 | -0.04 | 0.13 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.66 | -4.12% | 11.86% | 94.1% |
| 2 | 0.03 | 0.74 | 0.19% | 5.06% | 40.1% |
| 5 | -0.03 | 0.47 | -0.17% | 2.61% | 20.8% |
| 10 | -0.09 | 0.27 | -0.46% | 1.55% | 12.3% |
| 20 | -0.61 | -0.25 | -2.04% | 0.95% | 7.6% |
| 40 | -0.49 | -0.15 | -1.29% | 0.64% | 5.1% |
| 60 | -0.50 | -0.18 | -1.28% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.02 | 0.04 | 0.01 | -0.03 | -0.04 | -0.06 | -0.06 | -0.09 | -0.05 | -0.09 | -0.03 | -0.05 | 0.01 | 0.07 | 0.00 | 0.00 | -0.07 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.05 | -0.78 | 0.22 | -0.74 | -0.05 | -0.78 |
| 2013 | 0.13 | 2.18 | 0.85 | 1.95 | 0.30 | 2.18 | 0.85 |
| 2014 | -0.20 | 1.16 | 0.03 | 0.69 | -0.95 | 1.16 | 0.03 |
| 2015 | 0.11 | 0.38 | -0.49 | 0.95 | -0.01 | 0.38 | -0.49 |
| 2016 | -0.27 | -0.07 | -0.90 | -0.95 | -2.02 | -0.07 | -0.90 |
| 2017 | 0.07 | 1.47 | 0.58 | 1.44 | 0.19 | 1.47 | 0.58 |
| 2018 | -0.30 | -0.26 | -1.21 | 0.07 | -1.13 | -0.26 | -1.21 |
| 2019 | 0.03 | 2.09 | 1.45 | 1.26 | 0.40 | 2.09 | 1.45 |
| 2020 | 0.23 | -0.28 | -0.68 | 0.56 | -0.05 | -0.28 | -0.68 |
| 2021 | 0.44 | 1.46 | 1.06 | 0.73 | 0.11 | 1.46 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.74

- Top 1% of name-days: 114% of the gross P&L (37% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 5.33% against 5.48%).
- Against the market: long side 2.48% a year (Sharpe 0.47), short side 2.98% (Sharpe 0.47; positive = its names lagged the market); long share 45%. Raw: long 8.80%, short -3.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 2.54% | 0.67 | 0.21 |
| mid | 48% | 2.61% | 0.49 | 0.30 |
| high | 6% | 0.34% | 0.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.627% | -11.4% | 519 |
| CCXI@2012-02-08 | CCXI | 0.553% | 10.1% | 150 |
| RETA@2016-05-26 | RETA | 0.536% | 9.8% | 106 |
| VVUS@2004-01-02 | VVUS | -0.456% | -8.3% | 247 |
| AMC@2013-12-18 | AMC | 0.381% | 7.0% | 210 |
| HRTX@2014-01-23 | HRTX | -0.346% | -6.3% | 454 |
| GBT@2015-08-12 | GBT | -0.274% | -5.0% | 594 |
| OMER@2009-10-08 | OMER | 0.271% | 4.9% | 547 |
| MRTX@2013-07-15 | MRTX | 0.267% | 4.9% | 419 |
| CLVS@2011-11-16 | CLVS | 0.253% | 4.6% | 774 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.12640 | -61.9% | 7.8302% | 14.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.06429 | 77.5% | -4.9850% | -9.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.04059 | 95.2% | 3.8656% | 7.1% |  |
| 2021-05-11 | DTC@2004-01-02 | UFS | 0.13685 | 16.9% | 2.3106% | 4.2% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.04345 | 52.9% | -2.2988% | -4.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02153 | 99.8% | -2.1489% | -3.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.02767 | 72.0% | 1.9927% | 3.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.03186 | -60.0% | -1.9114% | -3.5% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.05510 | -32.3% | 1.7823% | 3.3% |  |
| 2021-05-11 | NVAX@2004-01-02 | NVAX | 0.12645 | -13.9% | -1.7584% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 65% of the gross P&L (16% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 9.09% against 7.92%).
- Against the market: long side 2.30% a year (Sharpe 0.27), short side 5.58% (Sharpe 0.62; positive = its names lagged the market); long share 29%. Raw: long 7.49%, short 0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 4.12% | 0.61 | 0.18 |
| mid | 39% | 3.12% | 0.42 | 0.25 |
| high | 9% | 0.68% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.745% | 9.4% | 50 |
| TLRY@2018-07-19 | TLRY | -0.611% | -7.7% | 20 |
| CLVS@2011-11-16 | CLVS | 0.610% | 7.7% | 68 |
| VVUS@2004-01-02 | VVUS | -0.532% | -6.7% | 35 |
| RETA@2016-05-26 | RETA | 0.522% | 6.6% | 20 |
| EBIX@2004-01-02 | EBIX | 0.474% | 6.0% | 64 |
| GBT@2015-08-12 | GBT | -0.454% | -5.7% | 69 |
| ISIS@2004-01-02 | IONS | 0.441% | 5.6% | 94 |
| HRTX@2014-01-23 | HRTX | -0.415% | -5.2% | 46 |
| I@2013-04-18 | I | 0.415% | 5.2% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.11056 | 77.5% | -8.5722% | -10.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.10979 | 72.0% | 7.9082% | 10.0% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.13823 | -49.7% | -6.8671% | -8.7% |  |
| 2019-11-19 | I@2013-04-18 | I | -0.17681 | -24.2% | 4.2717% | 5.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | -0.07034 | 52.9% | -3.7216% | -4.7% |  |
| 2021-08-04 | ARCT@2017-11-16 | ARCT | 0.15280 | -23.2% | -3.5388% | -4.5% |  |
| 2021-07-06 | ALEC@2019-02-07 | ALEC | 0.29116 | 12.0% | 3.4979% | 4.4% |  |
| 2017-04-28 | SNCR@2006-06-15 | SNCR | -0.16897 | 20.4% | -3.4455% | -4.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.03715 | -86.4% | -3.2078% | -4.1% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | 0.04714 | 67.9% | 3.1997% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.00 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **25,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
