# r2_nw7_large_move_no_news_reversal__rank

As main with the rank transform among live event names.

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.97 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 20% / -0% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 1.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.62 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.04 | 0.06 |
| residual Sharpe after momentum and reversal | 0.61 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.68 |
| rank IC x 100 | 0.19 | 0.22 |
| IC t-stat | 2.98 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.20 |
| Sharpe, gross, best-net half-life | 0.82 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.28 |
| best-net half-life | 40 | 40 |
| style R² | 0.32 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.89 | **0.61** | -0.03 | 0.29 | 0.23 |
| unsmoothed (h0) | 0.04 | -0.39 | 0.06 | 0.65 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.20 | -0.03 | -0.09 | 0.06 | 0.18 | -0.12 | -0.45 | 0.06 | -0.14 | 0.08 | 0.15 | 0.19 | 0.14 | 0.08 | 0.32 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.04 | -6.09% | 6.07% | 48.2% |
| 2 | -0.47 | 0.35 | -2.09% | 3.38% | 26.9% |
| 5 | -0.13 | 0.58 | -0.43% | 2.17% | 17.2% |
| 10 | 0.14 | 0.76 | 0.40% | 1.43% | 11.4% |
| 20 | 0.38 | 0.89 | 0.86% | 0.93% | 7.4% |
| 40 | 0.38 | 0.82 | 0.78% | 0.64% | 5.1% |
| 60 | 0.35 | 0.77 | 0.69% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.15 | 0.16 | 0.11 | 0.12 | 0.11 | 0.14 | 0.10 | 0.15 | 0.17 | 0.16 | 0.08 | 0.10 | 0.02 | 0.03 | 0.07 | 0.11 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.36 | -0.38 | 0.78 | -0.94 | 0.15 | -0.44 |
| 2013 | 0.11 | -0.54 | -1.33 | -1.23 | -3.60 | -0.70 | -1.35 |
| 2014 | -0.15 | 0.55 | -0.09 | -0.94 | -2.36 | 0.18 | -0.33 |
| 2015 | 0.17 | 1.42 | 0.82 | 0.81 | -0.68 | 1.45 | 0.97 |
| 2016 | 0.29 | 0.73 | 0.03 | 0.18 | -1.08 | 0.75 | 0.15 |
| 2017 | 0.13 | -0.09 | -0.73 | -1.74 | -3.15 | 0.33 | -0.20 |
| 2018 | 0.38 | 0.97 | 0.17 | 1.34 | -0.38 | 0.99 | 0.36 |
| 2019 | 0.07 | 1.40 | 0.84 | -1.49 | -2.63 | 1.22 | 0.71 |
| 2020 | 0.28 | 0.84 | 0.57 | 0.59 | -0.12 | 0.91 | 0.67 |
| 2021 | 0.44 | 3.36 | 2.83 | 1.35 | 0.23 | 2.94 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.89

- Top 1% of name-days: 26% of the gross P&L (20% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.14% against 2.04%).
- Against the market: long side 0.74% a year (Sharpe 0.47), short side 1.30% (Sharpe 0.90; positive = its names lagged the market); long share 36%. Raw: long 8.61%, short -6.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.35% | 0.28 | 0.39 |
| mid | 52% | 1.07% | 0.85 | 0.35 |
| high | 31% | 0.62% | 0.67 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.060% | -2.9% | 943 |
| TMSTw@2014-06-19 | TMST | 0.046% | 2.3% | 1174 |
| AT@2010-07-23 | AT | -0.045% | -2.2% | 311 |
| SSW@2005-08-09 | ATCO | 0.045% | 2.2% | 2517 |
| AMC@2013-12-18 | AMC | 0.044% | 2.2% | 1430 |
| ITCI@2014-01-31 | ITCI | 0.044% | 2.2% | 1486 |
| PBYI@2012-10-19 | PBYI | -0.044% | -2.2% | 1704 |
| VNDA@2006-04-12 | VNDA | 0.043% | 2.1% | 2057 |
| IMPV@2011-11-09 |  | -0.039% | -1.9% | 1459 |
| AER@2006-11-21 | AER | -0.039% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00238 | 172.2% | -0.4102% | -2.0% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00925 | 41.2% | -0.3809% | -1.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00632 | -60.0% | -0.3791% | -1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00319 | 95.9% | 0.3061% | 1.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00435 | 68.1% | -0.2960% | -1.4% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00712 | -40.3% | 0.2870% | 1.4% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.01767 | 15.9% | 0.2815% | 1.4% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00774 | 36.2% | 0.2803% | 1.4% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00382 | -69.3% | -0.2649% | -1.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00279 | 92.5% | -0.2580% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -730% of the gross P&L (16% of the absolute contributions); top 10 names: -406%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 1.02% against 0.23%).
- Against the market: long side -0.97% a year (Sharpe -0.26), short side 1.22% (Sharpe 0.32; positive = its names lagged the market); long share -386%. Raw: long 6.97%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -925% | -2.12% | -0.60 | 0.41 |
| mid | 594% | 1.36% | 0.44 | 0.34 |
| high | 431% | 0.99% | 0.49 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.278% | 121.5% | 185 |
| CVT@2013-08-09 |  | -0.266% | -116.3% | 31 |
| CRON@2018-02-27 | CRON | 0.225% | 98.2% | 82 |
| IMGN@2004-01-02 | IMGN | -0.222% | -96.9% | 173 |
| DLX@2004-01-02 | DLX | -0.167% | -72.8% | 269 |
| WVE@2015-11-11 | WVE | -0.165% | -72.2% | 123 |
| PCRX@2011-02-03 | PCRX | -0.157% | -68.7% | 227 |
| OSG@2004-01-02 | OSG | -0.153% | -66.9% | 39 |
| AVN@2004-01-02 | AVNR | -0.153% | -66.7% | 10 |
| LGND@2004-01-02 | LGND | -0.150% | -65.4% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.03778 | 65.4% | -2.4711% | -108.1% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.04819 | -46.8% | -2.2565% | -98.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01991 | 85.3% | -1.6982% | -74.3% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.10436 | -15.4% | 1.6087% | 70.4% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.03947 | 33.8% | -1.3341% | -58.4% |  |
| 2020-06-18 | SGMO@2004-01-02 | SGMO | -0.08863 | -13.2% | 1.1682% | 51.1% |  |
| 2021-04-26 | AXSM@2015-11-19 | AXSM | -0.09695 | 11.0% | -1.0669% | -46.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01161 | -87.3% | -1.0135% | -44.3% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01499 | -62.2% | -0.9317% | -40.8% |  |
| 2020-06-19 | AKCA@2017-07-14 | AKCA | 0.08715 | 10.4% | 0.9089% | 39.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.25 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **53,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
