# r2_nw7_large_move_no_news_reversal__nolist

As main with no LIST article on k either (complement of variant b).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.69** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.39 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.83 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 20% / -7% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.75% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.53 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.03 |
| residual Sharpe after momentum and reversal | 0.39 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.59 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 2.33 | 2.22 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.09 |
| Sharpe, gross, best-net half-life | 0.66 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.69 | **0.39** | -0.01 | 0.27 | 0.21 |
| unsmoothed (h0) | -0.17 | -0.56 | 0.05 | 0.60 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.19 | -0.02 | -0.09 | 0.07 | 0.17 | -0.13 | -0.41 | 0.09 | -0.13 | 0.09 | 0.13 | 0.21 | 0.14 | 0.07 | 0.30 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.17 | -7.19% | 6.03% | 47.9% |
| 2 | -0.67 | 0.07 | -3.23% | 3.30% | 26.2% |
| 5 | -0.25 | 0.45 | -0.83% | 2.12% | 16.8% |
| 10 | -0.00 | 0.61 | -0.01% | 1.39% | 11.0% |
| 20 | 0.18 | 0.69 | 0.40% | 0.90% | 7.2% |
| 40 | 0.23 | 0.67 | 0.46% | 0.62% | 4.9% |
| 60 | 0.25 | 0.66 | 0.47% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.19 | 0.14 | 0.14 | 0.12 | 0.12 | 0.14 | 0.12 | 0.10 | 0.14 | 0.17 | 0.16 | 0.09 | 0.12 | 0.04 | 0.02 | 0.06 | 0.11 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.43 | -0.28 | 0.95 | -0.70 | 0.26 | -0.24 |
| 2013 | 0.11 | -0.38 | -1.20 | -1.47 | -3.69 | -0.81 | -1.41 |
| 2014 | -0.10 | 0.32 | -0.33 | -0.35 | -1.87 | -0.01 | -0.50 |
| 2015 | 0.14 | 1.58 | 0.97 | 1.29 | -0.23 | 1.62 | 1.17 |
| 2016 | 0.19 | 0.37 | -0.28 | -0.54 | -1.61 | 0.62 | 0.08 |
| 2017 | -0.02 | -0.22 | -0.84 | -1.91 | -3.36 | 0.18 | -0.32 |
| 2018 | 0.38 | 0.57 | -0.20 | 0.27 | -1.43 | 0.84 | 0.26 |
| 2019 | 0.21 | 0.87 | 0.34 | -1.43 | -2.43 | 0.94 | 0.46 |
| 2020 | 0.13 | 0.45 | 0.18 | 0.29 | -0.37 | 0.47 | 0.24 |
| 2021 | 0.25 | 3.22 | 2.67 | 0.72 | -0.34 | 2.90 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.69

- Top 1% of name-days: 23% of the gross P&L (20% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.76% against 1.55%).
- Against the market: long side 0.77% a year (Sharpe 0.50), short side 0.78% (Sharpe 0.51; positive = its names lagged the market); long share 50%. Raw: long 8.63%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.12% | 0.10 | 0.40 |
| mid | 57% | 0.88% | 0.71 | 0.35 |
| high | 35% | 0.54% | 0.63 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.054% | -3.5% | 943 |
| AT@2010-07-23 | AT | -0.050% | -3.3% | 311 |
| TWOU@2014-03-28 | TWOU | 0.049% | 3.2% | 1573 |
| ITCI@2014-01-31 | ITCI | -0.048% | -3.1% | 1486 |
| ENDP@2004-01-02 | ENDP | -0.048% | -3.1% | 1881 |
| NLNK@2011-11-11 | NLNK | 0.045% | 2.9% | 1049 |
| AER@2006-11-21 | AER | -0.044% | -2.8% | 2517 |
| SFL@2004-06-17 | SFL | 0.043% | 2.8% | 2517 |
| IMPV@2011-11-09 |  | -0.043% | -2.8% | 1459 |
| TMSTw@2014-06-19 | TMST | 0.043% | 2.8% | 1174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00348 | 193.5% | -0.6736% | -4.4% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00819 | -60.0% | -0.4915% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00269 | 172.2% | -0.4636% | -3.0% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01050 | 41.2% | -0.4325% | -2.8% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00554 | 68.1% | -0.3769% | -2.4% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00519 | -69.3% | -0.3599% | -2.3% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00746 | -40.3% | 0.3007% | 1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00129 | 230.9% | -0.2977% | -1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00222 | 121.7% | 0.2699% | 1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00226 | 106.0% | -0.2396% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 223% of the gross P&L (16% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.12% against -0.91%).
- Against the market: long side -0.32% a year (Sharpe -0.08), short side -0.58% (Sharpe -0.15; positive = its names lagged the market); long share 36%. Raw: long 7.03%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 200% | -1.83% | -0.47 | 0.42 |
| mid | -2% | 0.02% | 0.01 | 0.34 |
| high | -97% | 0.89% | 0.46 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVT@2013-08-09 | CVT | -0.373% | 40.7% | 21 |
| IMGN@2004-01-02 | IMGN | -0.281% | 30.7% | 143 |
| ARDX@2014-06-19 | ARDX | 0.251% | -27.4% | 37 |
| ASPS@2009-08-10 | ASPS | -0.236% | 25.8% | 349 |
| HIIQ@2013-02-08 | BFYT | 0.206% | -22.5% | 40 |
| TRIP@2011-12-21 | TRIP | -0.181% | 19.8% | 115 |
| DPII@2004-01-02 | INFI | -0.169% | 18.5% | 79 |
| TDCw@2007-09-12 | TDC | 0.168% | -18.4% | 186 |
| STM@2004-01-02 | STM | 0.165% | -18.0% | 294 |
| RNT@2004-01-02 | PRG | -0.157% | 17.2% | 192 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.05392 | 65.4% | -3.5265% | 38.6% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.05906 | -46.8% | -2.7655% | 30.3% |  |
| 2020-05-26 | ASPS@2009-08-10 | ASPS | -0.06889 | 24.1% | -1.6585% | 18.1% |  |
| 2020-05-26 | TRIP@2011-12-21 | TRIP | -0.10338 | 15.6% | -1.6092% | 17.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.02186 | -69.2% | -1.5115% | 16.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01486 | -87.3% | -1.2975% | 14.2% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00652 | 193.5% | -1.2621% | 13.8% |  |
| 2020-05-06 | AKCA@2017-07-14 | AKCA | 0.14448 | -8.0% | -1.1597% | 12.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01790 | -62.2% | -1.1124% | 12.2% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | 0.02914 | 37.7% | 1.0982% | -12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.20 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **52,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
