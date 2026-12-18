# r2_nw1_nonews_reversal__av

Main, only where dollar volume of t-1 is at least 1.5x its 63-session mean (volume without news).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.09** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.74 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.20 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 19% / -10% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 11.8% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.79 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.36 | 0.20 |
| residual Sharpe after momentum and reversal | 0.74 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.92 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 2.52 | 2.24 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.63 |
| Sharpe, gross, best-net half-life | 1.00 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.33 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.09 | **0.74** | 0.03 | 0.37 | 0.38 |
| unsmoothed (h0) | 0.36 | 0.09 | 0.01 | 0.61 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.17 | -0.01 | -0.01 | 0.03 | 0.18 | -0.01 | -0.53 | 0.07 | -0.11 | 0.04 | 0.13 | 0.11 | 0.10 | 0.08 | 0.33 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.23 | 0.36 | -20.97% | 23.05% | 183.0% |
| 2 | -1.40 | 0.89 | -4.61% | 7.28% | 57.8% |
| 5 | -0.49 | 1.05 | -1.26% | 3.69% | 29.3% |
| 10 | -0.04 | 1.09 | -0.10% | 2.26% | 17.9% |
| 20 | 0.16 | 1.00 | 0.32% | 1.49% | 11.8% |
| 40 | 0.12 | 0.77 | 0.24% | 1.11% | 8.8% |
| 60 | 0.07 | 0.64 | 0.15% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.05 | 0.14 | 0.04 | -0.02 | 0.05 | 0.08 | 0.11 | -0.00 | 0.01 | 0.11 | 0.04 | 0.13 | -0.00 | 0.07 | 0.01 | 0.00 | 0.04 | -0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.37 | 0.98 | 1.24 | -3.25 | 1.98 | 1.13 |
| 2013 | 0.28 | 0.56 | -1.46 | -0.11 | -6.49 | 0.45 | -0.97 |
| 2014 | -0.09 | -1.51 | -2.54 | -1.48 | -5.78 | -1.45 | -2.13 |
| 2015 | 0.35 | 2.84 | 1.31 | 2.07 | -2.16 | 2.62 | 1.46 |
| 2016 | -0.11 | 1.07 | -0.34 | 1.48 | -2.58 | 1.31 | 0.21 |
| 2017 | -0.08 | 3.00 | 1.41 | -0.60 | -5.30 | 3.24 | 2.09 |
| 2018 | 0.34 | 1.22 | -0.25 | 1.10 | -3.56 | 0.52 | -0.59 |
| 2019 | -0.08 | -0.16 | -1.58 | -0.55 | -4.01 | 0.39 | -0.78 |
| 2020 | 0.33 | 1.16 | 0.56 | 0.62 | -1.66 | 0.99 | 0.52 |
| 2021 | 0.21 | 1.90 | 0.93 | 0.05 | -2.47 | 1.76 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.09

- Top 1% of name-days: 46% of the gross P&L (19% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.50% against 2.41%).
- Against the market: long side 1.17% a year (Sharpe 0.85), short side 1.26% (Sharpe 0.72; positive = its names lagged the market); long share 48%. Raw: long 9.02%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.72% | 0.54 | 0.40 |
| mid | 33% | 0.78% | 0.62 | 0.35 |
| high | 38% | 0.91% | 1.03 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.141% | -5.8% | 2010 |
| AVII@2004-01-02 | SRPT | 0.110% | 4.6% | 2327 |
| PBYI@2012-10-19 | PBYI | -0.064% | -2.7% | 1943 |
| TCO@2004-01-02 |  | -0.056% | -2.3% | 2266 |
| IMGN@2004-01-02 | IMGN | -0.053% | -2.2% | 1504 |
| GBT@2015-08-12 | GBT | -0.050% | -2.1% | 1298 |
| ZAGG@2009-11-10 | ZAGG | 0.047% | 2.0% | 1077 |
| ANGI@2011-11-17 | ANGI | -0.047% | -2.0% | 2009 |
| ERII@2008-07-02 | ERII | 0.039% | 1.6% | 1297 |
| BLDP@2004-01-02 | BLDP | -0.039% | -1.6% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00448 | 281.1% | -1.2602% | -5.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00565 | 199.7% | 1.1280% | 4.7% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.01072 | 53.2% | -0.5704% | -2.4% |  |
| 2017-11-02 | ZAGG@2009-11-10 | ZAGG | 0.02114 | 20.1% | 0.4242% | 1.8% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00898 | 41.2% | -0.3696% | -1.5% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | -0.01116 | 30.3% | -0.3386% | -1.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00397 | 84.4% | 0.3347% | 1.4% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01564 | -20.0% | 0.3128% | 1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00175 | 172.2% | 0.3017% | 1.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00488 | 58.5% | 0.2854% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -22% of the gross P&L (18% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 2.75% against 2.33%).
- Against the market: long side 0.80% a year (Sharpe 0.16), short side 1.53% (Sharpe 0.31; positive = its names lagged the market); long share 34%. Raw: long 8.74%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.63% | 0.38 | 0.43 |
| mid | -16% | -0.38% | -0.09 | 0.35 |
| high | 46% | 1.08% | 0.48 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.586% | -25.1% | 24 |
| ICPT@2012-10-11 | ICPT | -0.245% | -10.5% | 95 |
| IMGN@2004-01-02 | IMGN | -0.225% | -9.6% | 108 |
| ITCI@2014-01-31 | ITCI | 0.215% | 9.2% | 120 |
| MSTR@2004-01-02 | MSTR | -0.203% | -8.7% | 229 |
| GLOB@2014-07-18 | GLOB | 0.199% | 8.5% | 160 |
| WVE@2015-11-11 | WVE | -0.187% | -8.0% | 57 |
| BLUE@2013-06-19 | BLUE | -0.180% | -7.7% | 115 |
| SODA@2010-11-03 |  | -0.177% | -7.6% | 120 |
| TCO@2004-01-02 | TCO | -0.175% | -7.5% | 214 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.08364 | -72.0% | -6.0207% | -25.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.02902 | 84.4% | 2.4478% | 10.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00858 | 281.1% | -2.4113% | -10.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.01114 | 193.5% | 2.1552% | 9.3% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.04304 | -46.8% | -2.0151% | -8.7% |  |
| 2020-07-14 | PRNB@2018-09-14 | PRNB | -0.17660 | 11.0% | -1.9387% | -8.3% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.02770 | 65.5% | -1.8144% | -7.8% |  |
| 2020-05-26 | CFCO@2016-07-20 | FG | 0.06948 | -25.1% | -1.7420% | -7.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02183 | 74.1% | 1.6187% | 7.0% |  |
| 2015-12-31 | SODA@2010-11-03 | SODA | 0.14568 | -8.6% | -1.2568% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.14 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **15,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
