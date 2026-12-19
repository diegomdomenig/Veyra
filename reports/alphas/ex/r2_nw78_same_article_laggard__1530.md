# r2_nw78_same_article_laggard__1530

[1530] two-company articles known by 15:30 of t: roles and (z_lead - z_lag) / 2 from z1530[t] at row t, then from the full-day z[t] of the same roles decayed over t+1 .. t+2.

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.15 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 293% / 50% / 35% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0279 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.85% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.19 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.08 | 0.11 |
| residual Sharpe after momentum and reversal | 0.15 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.22 |
| rank IC x 100 | -0.05 | 0.11 |
| IC t-stat | -0.22 | 0.64 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.36 |
| Sharpe, gross, best-net half-life | 0.04 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.17 | **0.15** | 0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.08 | 0.07 | 0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.00 | 0.05 | -0.09 | 0.11 | -0.01 | -0.00 | 0.02 | -0.01 | -0.07 | -0.06 | 0.01 | -0.04 | 0.00 | 0.00 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.08 | -9.28% | 9.67% | 76.8% |
| 2 | -0.79 | 0.17 | -4.22% | 4.88% | 38.7% |
| 5 | -0.61 | 0.12 | -2.62% | 2.87% | 22.8% |
| 10 | -0.54 | 0.03 | -1.94% | 1.81% | 14.4% |
| 20 | -0.44 | 0.02 | -1.34% | 1.14% | 9.1% |
| 40 | -0.34 | 0.04 | -0.91% | 0.77% | 6.1% |
| 60 | -0.31 | 0.04 | -0.78% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.18 | -0.34 | -0.62 | -0.64 | -0.25 | -0.12 | 0.00 | 0.07 | -0.04 | -0.15 | 0.03 | 0.04 | 0.03 | -0.06 | -0.02 | -0.05 | -0.06 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.07 | -1.06 | -0.73 | -2.74 | 1.63 | 1.17 |
| 2013 | -0.48 | -1.11 | -2.60 | -1.38 | -3.72 | 0.39 | -0.16 |
| 2014 | 0.71 | 0.90 | -0.26 | 1.62 | 0.16 | -0.77 | -1.32 |
| 2015 | -0.61 | -0.60 | -1.78 | -0.93 | -2.37 | -1.47 | -1.91 |
| 2016 | -1.08 | -0.40 | -1.64 | -0.97 | -2.19 | 0.50 | 0.10 |
| 2017 | -0.76 | 0.74 | -0.18 | 0.86 | -0.25 | 0.53 | 0.13 |
| 2018 | -0.15 | 1.32 | 0.42 | 1.47 | 0.28 | -0.33 | -0.67 |
| 2019 | -0.76 | -1.24 | -2.19 | -0.78 | -2.73 | -1.65 | -1.99 |
| 2020 | 0.97 | 0.55 | -0.09 | 0.64 | -0.44 | 0.66 | 0.42 |
| 2021 | 1.42 | 0.52 | -0.28 | -0.26 | -1.21 | 0.38 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.17

- Top 1% of name-days: 293% of the gross P&L (50% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.98% against 0.91%).
- Against the market: long side 0.57% a year (Sharpe 0.14), short side 0.54% (Sharpe 0.12; positive = its names lagged the market); long share 52%. Raw: long 8.21%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -97% | -0.88% | -0.42 | 0.19 |
| mid | 121% | 1.10% | 0.35 | 0.22 |
| high | 76% | 0.69% | 0.16 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.576% | 63.2% | 2515 |
| TWTR@2013-11-07 | TWTR | -0.369% | -40.5% | 1802 |
| ONCE@2015-01-30 |  | 0.359% | 39.4% | 987 |
| PCG@2004-01-02 | PCG | 0.323% | 35.5% | 2515 |
| TSLA@2010-06-29 | TSLA | -0.319% | -35.0% | 2515 |
| BA@2004-01-02 | BA | -0.298% | -32.7% | 2515 |
| KSS@2004-01-02 | KSS | 0.294% | 32.2% | 2515 |
| TACX@2004-01-27 | HMNY | 0.277% | 30.5% | 81 |
| TCB@2004-01-02 |  | -0.264% | -29.0% | 2388 |
| ZM@2019-04-18 | ZM | -0.257% | -28.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.10368 | -35.0% | 3.6254% | 39.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.04521 | 68.6% | 3.1017% | 34.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.03133 | 92.6% | -2.9014% | -31.9% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.06350 | 40.8% | -2.5898% | -28.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.06453 | 37.5% | 2.4188% | 26.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.02161 | 103.9% | -2.2461% | -24.7% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.06339 | -32.0% | 2.0309% | 22.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.04166 | -47.8% | 1.9894% | 21.9% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.04943 | 35.8% | 1.7697% | 19.5% |  |
| 2020-03-25 | APO@2011-03-30 | APO | 0.06019 | 26.2% | 1.5791% | 17.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 263% of the gross P&L (49% of the absolute contributions); top 10 names: 246%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.44% against 0.63%).
- Against the market: long side 0.60% a year (Sharpe 0.12), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 95%. Raw: long 8.25%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -251% | -1.58% | -0.45 | 0.21 |
| mid | 249% | 1.57% | 0.36 | 0.21 |
| high | 102% | 0.64% | 0.11 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | -1.003% | -159.3% | 1704 |
| VRX@2004-01-02 | BHC | 0.953% | 151.3% | 2380 |
| AMKR@2004-01-02 | AMKR | -0.922% | -146.3% | 1810 |
| ONCE@2015-01-30 |  | 0.709% | 112.6% | 928 |
| TACX@2004-01-27 | HMNY | 0.500% | 79.4% | 75 |
| OCGN@2019-09-30 | OCGN | 0.466% | 73.9% | 207 |
| GME@2004-01-02 | GME | 0.460% | 73.1% | 2162 |
| AVII@2004-01-02 | SRPT | 0.403% | 64.0% | 2210 |
| PFE@2004-01-02 | PFE | -0.387% | -61.4% | 2380 |
| APO@2011-03-30 | APO | 0.372% | 59.0% | 534 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-11 | AMKR@2004-01-02 | AMKR | -0.35989 | 22.0% | -7.9210% | -125.9% |  |
| 2017-12-11 | ONCE@2015-01-30 | ONCE | -0.20109 | -35.0% | 7.0320% | 111.8% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.27782 | 21.4% | -5.9500% | -94.6% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.14655 | -32.0% | 4.6953% | 74.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.06095 | -55.0% | 3.3523% | 53.3% |  |
| 2020-09-08 | TSLA@2010-06-29 | TSLA | -0.13952 | -21.1% | 2.9386% | 46.7% |  |
| 2015-10-01 | AVII@2004-01-02 | SRPT | 0.09643 | 22.3% | 2.1533% | 34.2% |  |
| 2020-03-16 | NVAX@2004-01-02 | NVAX | 0.11989 | -17.8% | -2.1384% | -34.0% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.05648 | 37.5% | 2.1171% | 33.7% |  |
| 2018-11-01 | TSRO@2012-06-28 | TSRO | 0.19716 | 10.4% | 2.0481% | 32.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.03 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **86,473**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
