# r2_nw2_news_day_continuation__small

As main, small half only (market-cap rank > 1,000).

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3100% / 26% / 2233% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 5.3% |
| cost-model cost a year | 3.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.08 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.31 | -0.01 |
| residual Sharpe after momentum and reversal | -0.05 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.04 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 1.01 | 1.77 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.02 |
| Sharpe, gross, best-net half-life | -0.01 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.33 |
| best-net half-life | 60 | 2 |
| style R² | 0.05 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **-0.05** | 0.15 | -0.03 | 0.03 |
| unsmoothed (h0) | -0.31 | -0.23 | 0.01 | -0.37 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.01 | 0.03 | -0.06 | 0.00 | 0.17 | 0.02 | 0.01 | 0.10 | -0.04 | -0.04 | -0.02 | 0.02 | 0.05 | 0.05 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.31 | -12.77% | 8.68% | 68.9% |
| 2 | -0.52 | -0.06 | -5.09% | 4.24% | 33.7% |
| 5 | -0.53 | -0.19 | -4.13% | 2.41% | 19.1% |
| 10 | -0.37 | -0.10 | -2.41% | 1.52% | 12.1% |
| 20 | -0.51 | -0.23 | -2.27% | 0.98% | 7.8% |
| 40 | -0.30 | -0.05 | -1.17% | 0.73% | 5.8% |
| 60 | -0.25 | -0.01 | -0.95% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | -0.02 | -0.02 | 0.03 | 0.01 | 0.05 | -0.01 | -0.08 | 0.11 | 0.00 | 0.00 | 0.01 | 0.09 | 0.01 | 0.05 | 0.02 | -0.06 | -0.10 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.71 | 0.43 | -0.26 | -1.04 | 0.71 | 0.43 |
| 2013 | 0.17 | 1.35 | 1.09 | -0.16 | -1.31 | 1.35 | 1.09 |
| 2014 | -0.05 | 0.03 | -0.19 | -1.41 | -2.43 | 0.03 | -0.19 |
| 2015 | 0.01 | -1.41 | -1.67 | -1.60 | -2.38 | -1.41 | -1.67 |
| 2016 | 0.12 | 1.29 | 1.01 | -0.23 | -0.97 | 1.29 | 1.01 |
| 2017 | 0.20 | 0.40 | 0.12 | 1.42 | 0.69 | 0.40 | 0.12 |
| 2018 | -0.17 | -0.13 | -0.37 | -1.74 | -2.55 | -0.13 | -0.37 |
| 2019 | 0.14 | 0.31 | 0.11 | -0.37 | -1.14 | 0.31 | 0.11 |
| 2020 | 0.13 | -1.14 | -1.33 | 0.60 | 0.24 | -1.14 | -1.33 |
| 2021 | -0.13 | -0.73 | -0.98 | -0.14 | -0.77 | -0.73 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: 3100% of the gross P&L (26% of the absolute contributions); top 10 names: 2233%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.21% against -0.03%).
- Against the market: long side 0.33% a year (Sharpe 0.08), short side -0.37% (Sharpe -0.08; positive = its names lagged the market); long share -953%. Raw: long 8.20%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2652% | 0.88% | 0.33 | 0.54 |
| mid | 2133% | -0.70% | -0.25 | 0.41 |
| high | 619% | -0.20% | -0.18 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.437% | 1323.0% | 1847 |
| TPTX@2019-04-17 | TPTX | -0.299% | 906.6% | 431 |
| SNTS@2004-04-01 |  | 0.261% | -790.3% | 353 |
| DCPH@2017-09-28 | DCPH | -0.231% | 699.0% | 754 |
| ITCI@2014-01-31 | ITCI | -0.193% | 585.7% | 1584 |
| CPRX@2006-11-08 | CPRX | 0.180% | -544.8% | 35 |
| GEB@2004-01-02 | INO | -0.171% | 517.8% | 1277 |
| ARWR@2004-09-03 | ARWR | -0.156% | 473.4% | 1397 |
| ITEK@2015-02-18 | RCKT | 0.155% | -469.8% | 450 |
| CASA@2017-12-15 | CASA | 0.154% | -467.4% | 218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01034 | 295.4% | -3.0553% | 926.9% |  |
| 2012-01-13 | IDIX@2004-07-22 | IDIX | 0.10265 | 13.5% | 1.3811% | -419.0% |  |
| 2019-01-07 | DCPH@2017-09-28 | DCPH | -0.10228 | 13.4% | -1.3719% | 416.2% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.07617 | -16.8% | 1.2771% | -387.4% |  |
| 2020-03-16 | RDNT@2007-02-14 | RDNT | 0.03851 | -28.8% | -1.1072% | 335.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.01042 | 103.9% | 1.0826% | -328.4% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | 0.03212 | -32.8% | -1.0544% | 319.9% |  |
| 2020-03-19 | RDNT@2007-02-14 | RDNT | 0.02891 | 33.4% | 0.9652% | -292.8% |  |
| 2015-12-14 | ATRA@2014-10-16 | ATRA | -0.02405 | -36.7% | 0.8836% | -268.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01184 | 72.9% | 0.8625% | -261.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 141% of the gross P&L (15% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -3.86% against -3.91%).
- Against the market: long side -3.76% a year (Sharpe -0.39), short side -0.14% (Sharpe -0.01; positive = its names lagged the market); long share 96%. Raw: long 2.46%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.67% | 0.08 | 0.39 |
| mid | 22% | -0.86% | -0.10 | 0.30 |
| high | 95% | -3.73% | -0.83 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITEK@2015-02-18 | RCKT | 1.236% | -31.6% | 51 |
| AVII@2004-01-02 | SRPT | -0.850% | 21.7% | 185 |
| TKMR@2010-11-15 | TKMR | -0.850% | 21.7% | 31 |
| HRTX@2014-01-23 | HRTX | -0.750% | 19.2% | 119 |
| VVUS@2004-01-02 | VVUS | -0.713% | 18.2% | 67 |
| ZFGN@2014-06-19 | ZFGN | -0.680% | 17.4% | 18 |
| RDUS@2014-06-06 | RDUS | 0.672% | -17.2% | 123 |
| CCXI@2012-02-08 | CCXI | 0.610% | -15.6% | 19 |
| INSY@2013-05-02 | INSY | 0.590% | -15.1% | 196 |
| RVNC@2014-02-06 | RVNC | -0.553% | 14.1% | 97 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.13168 | 83.4% | 10.9805% | -28.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.12988 | 77.5% | -10.0700% | 25.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.11539 | -61.9% | 7.1485% | -18.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.09289 | 73.9% | -6.8604% | 17.6% |  |
| 2015-09-28 | HRTX@2014-01-23 | HRTX | 0.23632 | -23.5% | -5.5517% | 14.2% |  |
| 2020-03-13 | HSTM@2004-01-02 | HSTM | -0.18509 | 23.0% | -4.2600% | 10.9% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | 0.14054 | 29.7% | 4.1699% | -10.7% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.08094 | -50.7% | -4.1047% | 10.5% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.10375 | -39.2% | -4.0660% | 10.4% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.12023 | -33.4% | 4.0217% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | -0.06 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **24,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
