# r2_nw2_news_day_continuation__1530_news_z2_h10

[1530] as __1530_news_z2_h5 with H = 10.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 16% / -0% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -2.42 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 26.6% |
| cost-model cost a year | 14.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 1.73% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.81 |
| residual Sharpe after momentum and reversal | 0.95 | 1.19 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.84 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.20 | 0.20 |
| P&L t-stat, gross, unsmoothed | 2.14 | 2.71 |
| Sharpe, gross, best-net half-life | 0.57 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.21 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.95** | 0.04 | -0.62 | 0.12 |
| unsmoothed (h0) | 0.63 | 0.95 | 0.04 | -0.62 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.17 | -0.03 | 0.03 | -0.01 | -0.08 | 0.04 | 0.44 | -0.06 | 0.12 | -0.04 | -0.08 | -0.04 | -0.06 | -0.06 | 0.21 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.63 | -2.14% | 6.17% | 49.0% |
| 2 | -0.15 | 0.57 | -0.76% | 3.35% | 26.6% |
| 5 | -0.28 | 0.34 | -1.09% | 2.15% | 17.1% |
| 10 | -0.44 | 0.10 | -1.36% | 1.42% | 11.3% |
| 20 | -0.51 | -0.07 | -1.34% | 0.92% | 7.3% |
| 40 | -0.54 | -0.16 | -1.26% | 0.63% | 5.0% |
| 60 | -0.55 | -0.20 | -1.24% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.06 | -0.00 | -0.03 | -0.07 | -0.10 | -0.06 | -0.07 | -0.01 | -0.03 | -0.09 | -0.07 | -0.07 | -0.06 | -0.03 | -0.03 | -0.12 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 1.03 | -0.10 | 1.03 | -0.10 | 1.61 | 0.76 |
| 2013 | 0.33 | 2.29 | 0.91 | 2.29 | 0.91 | 1.98 | 0.88 |
| 2014 | 0.05 | 1.03 | -0.31 | 1.03 | -0.31 | 0.93 | -0.08 |
| 2015 | 0.01 | -0.46 | -1.55 | -0.46 | -1.55 | -0.03 | -0.95 |
| 2016 | -0.25 | -0.74 | -1.66 | -0.74 | -1.66 | -0.21 | -0.95 |
| 2017 | -0.28 | 1.32 | 0.23 | 1.32 | 0.23 | 1.27 | 0.44 |
| 2018 | -0.30 | -0.93 | -2.17 | -0.93 | -2.17 | -0.82 | -1.72 |
| 2019 | 0.01 | 1.62 | 0.69 | 1.62 | 0.69 | 1.27 | 0.56 |
| 2020 | 0.11 | 0.65 | 0.04 | 0.65 | 0.04 | 0.06 | -0.39 |
| 2021 | 0.01 | 0.97 | 0.24 | 0.97 | 0.24 | 0.59 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: 60% of the gross P&L (16% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 4.50% against 4.28%).
- Against the market: long side 1.59% a year (Sharpe 0.31), short side 2.66% (Sharpe 0.50; positive = its names lagged the market); long share 37%. Raw: long 9.48%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 2.28% | 0.61 | 0.24 |
| mid | 66% | 2.82% | 0.65 | 0.33 |
| high | -19% | -0.82% | -0.21 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.452% | -10.6% | 434 |
| RETA@2016-05-26 | RETA | 0.441% | 10.3% | 96 |
| NVAX@2004-01-02 | NVAX | -0.437% | -10.2% | 195 |
| HRTX@2014-01-23 | HRTX | -0.318% | -7.4% | 204 |
| TSLA@2010-06-29 | TSLA | -0.256% | -6.0% | 732 |
| CYRX@2015-07-24 | CYRX | 0.221% | 5.2% | 45 |
| RTRX@2014-01-10 | TVTX | 0.205% | 4.8% | 138 |
| ANGI@2011-11-17 | ANGI | 0.203% | 4.7% | 163 |
| I@2013-04-18 | I | 0.192% | 4.5% | 55 |
| PBYI@2012-10-19 | PBYI | 0.188% | 4.4% | 266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.03958 | 62.5% | -2.4750% | -5.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03809 | -61.9% | 2.3598% | 5.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03345 | 68.1% | 2.2767% | 5.3% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.06137 | 35.7% | -2.1884% | -5.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.02584 | 67.9% | 1.7541% | 4.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02244 | 77.5% | -1.7399% | -4.1% |  |
| 2020-06-18 | ENPH@2012-03-30 | ENPH | -0.08502 | 17.1% | -1.4547% | -3.4% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.08117 | 17.8% | -1.4446% | -3.4% |  |
| 2020-05-12 | MYOK@2015-10-29 | MYOK | 0.08891 | 15.9% | 1.4121% | 3.3% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | 0.05031 | 27.9% | 1.4058% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.01 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **25,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
