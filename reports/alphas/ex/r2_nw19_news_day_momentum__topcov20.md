# r2_nw19_news_day_momentum__topcov20

Main (catalogue sign) among the 20% of names with the highest share of news days in their size half, gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.12** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.21 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -314% / 26% / -558% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -2.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -1.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.12 | -0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.23 |
| residual Sharpe after momentum and reversal | -0.19 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.18 |
| rank IC x 100 | -0.13 | -0.22 |
| IC t-stat | -2.99 | -4.23 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.65 |
| Sharpe, gross, best-net half-life | -0.12 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.12 | **-0.19** | 0.03 | 0.08 | 0.01 |
| unsmoothed (h0) | -0.22 | -0.26 | 0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.17 | -0.01 | -0.01 | 0.22 | 0.05 | -0.07 | 0.05 | -0.10 | -0.03 | -0.05 | -0.10 | -0.07 | 0.10 | 0.07 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.22 | -2.91% | 1.66% | 13.2% |
| 2 | -0.44 | -0.19 | -1.93% | 0.85% | 6.7% |
| 5 | -0.38 | -0.18 | -1.67% | 0.64% | 5.1% |
| 10 | -0.33 | -0.15 | -1.43% | 0.54% | 4.2% |
| 20 | -0.31 | -0.14 | -1.31% | 0.46% | 3.7% |
| 40 | -0.28 | -0.12 | -1.17% | 0.42% | 3.3% |
| 60 | -0.28 | -0.12 | -1.13% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.12 | -0.11 | -0.13 | -0.12 | -0.13 | -0.13 | -0.12 | -0.11 | -0.12 | -0.14 | -0.15 | -0.13 | -0.14 | -0.13 | -0.12 | -0.14 | -0.13 | -0.11 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -1.43 | -1.62 | 0.42 | -0.11 | -1.43 | -1.62 |
| 2013 | -0.16 | -1.65 | -1.83 | -1.05 | -1.59 | -1.65 | -1.83 |
| 2014 | -0.29 | 0.32 | 0.11 | -1.12 | -1.71 | 0.32 | 0.11 |
| 2015 | 0.01 | -2.08 | -2.25 | -1.16 | -1.61 | -2.08 | -2.25 |
| 2016 | -0.24 | -0.67 | -0.83 | -0.71 | -1.08 | -0.67 | -0.83 |
| 2017 | -0.29 | -0.93 | -1.11 | -2.28 | -2.77 | -0.93 | -1.11 |
| 2018 | -0.30 | 0.97 | 0.80 | -0.20 | -0.62 | 0.97 | 0.80 |
| 2019 | -0.04 | -0.50 | -0.66 | -0.61 | -1.05 | -0.50 | -0.66 |
| 2020 | 0.05 | 2.77 | 2.60 | 2.53 | 2.13 | 2.77 | 2.60 |
| 2021 | -0.07 | 0.59 | 0.47 | 0.58 | 0.28 | 0.59 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.12

- Top 1% of name-days: -314% of the gross P&L (26% of the absolute contributions); top 10 names: -558%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.78% against -0.48%).
- Against the market: long side 0.82% a year (Sharpe 0.17), short side -1.21% (Sharpe -0.30; positive = its names lagged the market); long share -209%. Raw: long 8.60%, short -9.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 251% | -1.20% | -0.70 | 0.10 |
| mid | 107% | -0.51% | -0.21 | 0.23 |
| high | -258% | 1.23% | 0.38 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.508% | -106.8% | 977 |
| MNK@2013-07-01 | MNK | 0.396% | -83.2% | 1302 |
| WFR@2004-01-02 | SUNE | -0.365% | 76.5% | 671 |
| AMD@2004-01-02 | AMD | 0.360% | -75.5% | 1359 |
| AVII@2004-01-02 | SRPT | 0.334% | -70.2% | 2300 |
| VRX@2004-01-02 | BHC | 0.332% | -69.8% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.316% | -66.3% | 693 |
| TSLA@2010-06-29 | TSLA | 0.260% | -54.5% | 2466 |
| BLNK@2018-02-14 | BLNK | 0.259% | -54.3% | 336 |
| AMC@2013-12-18 | AMC | 0.256% | -53.7% | 1189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01643 | 120.1% | -1.9734% | 41.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.01823 | -81.4% | 1.4839% | -31.2% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.01729 | 68.1% | -1.1771% | 24.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.01184 | 85.3% | 1.0104% | -21.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01343 | 70.5% | 0.9472% | -19.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01114 | -84.5% | 0.9419% | -19.8% | yes |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01734 | -54.2% | 0.9391% | -19.7% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | 0.01333 | -61.6% | -0.8220% | 17.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00728 | 112.4% | -0.8185% | 17.2% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.01470 | -54.9% | -0.8064% | 17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -256% of the gross P&L (16% of the absolute contributions); top 10 names: -101%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.39% against -1.00%).
- Against the market: long side 0.20% a year (Sharpe 0.04), short side -1.13% (Sharpe -0.26; positive = its names lagged the market); long share -22%. Raw: long 7.99%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 133% | -1.34% | -0.72 | 0.08 |
| mid | 57% | -0.57% | -0.22 | 0.22 |
| high | -90% | 0.91% | 0.24 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.535% | -53.4% | 974 |
| MU@2004-01-02 | MU | 0.353% | -35.3% | 2316 |
| MNK@2013-07-01 | MNK | 0.320% | -32.0% | 928 |
| AMC@2013-12-18 | AMC | 0.282% | -28.2% | 975 |
| PTCT@2013-06-20 | PTCT | -0.267% | 26.6% | 682 |
| AMD@2004-01-02 | AMD | 0.266% | -26.5% | 1353 |
| MYGN@2004-01-02 | MYGN | -0.251% | 25.1% | 1807 |
| FSLR@2006-11-17 | FSLR | 0.248% | -24.7% | 1657 |
| TLRY@2018-07-19 | TLRY | -0.241% | 24.1% | 446 |
| WFR@2004-01-02 | SUNE | -0.229% | 22.9% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.01916 | -81.4% | 1.5592% | -15.6% | yes |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | 0.01863 | -61.6% | -1.1485% | 11.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01013 | 112.4% | -1.1388% | 11.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01293 | -84.5% | 1.0931% | -10.9% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.01124 | 95.2% | 1.0706% | -10.7% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.01847 | -57.4% | 1.0596% | -10.6% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.01922 | -54.9% | -1.0541% | 10.5% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01913 | -54.2% | 1.0363% | -10.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01892 | -51.5% | 0.9738% | -9.7% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.01870 | 45.5% | 0.8511% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.12 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **71,689**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
