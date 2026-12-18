# r2_fc22_profit_crossing__up

Up-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; down-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.17** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.27 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.10 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -508% / 34% / -247% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0032 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.17 | -0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.13 |
| residual Sharpe after momentum and reversal | -0.27 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.10 |
| rank IC x 100 | 0.29 | -0.15 |
| IC t-stat | 0.86 | -0.59 |
| P&L t-stat, gross, unsmoothed | -1.05 | -0.46 |
| Sharpe, gross, best-net half-life | -0.17 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.17 | **-0.27** | 0.15 | 0.01 | 0.06 |
| unsmoothed (h0) | -0.31 | -0.36 | 0.12 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.16 | -0.02 | 0.04 | 0.10 | 0.22 | -0.03 | 0.05 | -0.07 | -0.10 | -0.10 | -0.14 | -0.06 | 0.21 | 0.11 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.31 | -1.37% | 0.48% | 3.8% |
| 2 | -0.53 | -0.33 | -1.38% | 0.40% | 3.2% |
| 5 | -0.64 | -0.45 | -1.70% | 0.37% | 2.9% |
| 10 | -0.63 | -0.45 | -1.74% | 0.35% | 2.7% |
| 20 | -0.59 | -0.42 | -1.68% | 0.33% | 2.6% |
| 40 | -0.48 | -0.31 | -1.38% | 0.32% | 2.5% |
| 60 | -0.35 | -0.17 | -0.98% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.29 | 0.39 | 0.37 | 0.50 | 0.51 | 0.43 | 0.38 | 0.43 | 0.51 | 0.51 | 0.50 | 0.58 | 0.52 | 0.53 | 0.47 | 0.46 | 0.48 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.61 | -0.65 | -0.82 | 0.99 | 0.65 | -0.65 | -0.82 |
| 2014 | 2.10 | 1.10 | 0.90 | 0.33 | 0.05 | 1.10 | 0.90 |
| 2015 | 0.81 | 0.69 | 0.51 | 1.13 | 0.87 | 0.69 | 0.51 |
| 2016 | -0.07 | -0.03 | -0.20 | 0.31 | 0.04 | -0.03 | -0.20 |
| 2017 | -0.04 | -1.31 | -1.52 | -1.19 | -1.48 | -1.31 | -1.52 |
| 2018 | -1.34 | 0.54 | 0.29 | 0.57 | 0.29 | 0.54 | 0.29 |
| 2019 | 0.59 | 0.35 | 0.15 | 0.73 | 0.49 | 0.35 | 0.15 |
| 2020 | -0.79 | -0.29 | -0.47 | -1.97 | -2.20 | -0.29 | -0.47 |
| 2021 | 1.42 | -2.42 | -2.66 | -0.83 | -1.12 | -2.42 | -2.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.17

- Top 1% of name-days: -508% of the gross P&L (34% of the absolute contributions); top 10 names: -247%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.26% against -0.47%).
- Against the market: long side -0.18% a year (Sharpe -0.04), short side -0.29% (Sharpe -0.11; positive = its names lagged the market); long share 38%. Raw: long 5.24%, short -5.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | -0.66% | -0.39 | 0.26 |
| mid | 57% | -0.26% | -0.15 | 0.28 |
| high | -99% | 0.46% | 0.32 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.174% | -37.1% | 989 |
| OMI@2004-01-02 | OMI | 0.158% | -33.8% | 1755 |
| ARIA@2004-01-02 |  | 0.156% | -33.4% | 688 |
| SIG@2004-11-16 | SIG | 0.146% | -31.2% | 1938 |
| GME@2004-01-02 | GME | -0.139% | 29.7% | 1705 |
| GPAC@2015-10-29 | PRPL | 0.139% | -29.7% | 442 |
| NAV@2004-01-02 |  | 0.135% | -28.7% | 1832 |
| TQNT@2004-01-02 |  | 0.131% | -28.0% | 378 |
| CDLX@2018-02-09 | CDLX | 0.131% | -28.0% | 512 |
| FIVN@2014-04-04 | FIVN | 0.126% | -26.9% | 1289 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00878 | 130.4% | 1.1454% | -24.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01159 | 72.9% | 0.8443% | -18.1% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.01417 | -48.1% | -0.6822% | 14.6% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.01288 | 52.3% | 0.6731% | -14.4% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.01133 | -53.9% | -0.6108% | 13.1% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.01454 | 40.7% | 0.5909% | -12.6% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.01199 | 48.2% | 0.5776% | -12.4% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00987 | 55.3% | 0.5453% | -11.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00698 | -69.4% | -0.4842% | 10.4% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | 0.01088 | 44.3% | 0.4818% | -10.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: -441% of the gross P&L (39% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.51% against -0.77%).
- Against the market: long side -0.12% a year (Sharpe -0.03), short side -0.63% (Sharpe -0.29; positive = its names lagged the market); long share 16%. Raw: long 4.93%, short -5.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | -0.76% | -0.49 | 0.16 |
| mid | -8% | 0.06% | 0.03 | 0.17 |
| high | 9% | -0.07% | -0.05 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSTO@2015-02-10 | VSTO | 0.174% | -22.6% | 957 |
| ENPH@2012-03-30 | ENPH | 0.168% | -21.8% | 711 |
| ARIA@2004-01-02 |  | 0.151% | -19.6% | 283 |
| BAS@2005-12-09 | BAS | -0.124% | 16.1% | 505 |
| VTUS@2010-12-17 | ASMB | -0.122% | 15.8% | 251 |
| GLUU@2007-03-22 |  | -0.119% | 15.4% | 517 |
| GME@2004-01-02 | GME | -0.117% | 15.2% | 1029 |
| EHTH@2006-10-13 | EHTH | 0.106% | -13.7% | 811 |
| AGS@2018-01-26 | AGS | -0.101% | 13.1% | 136 |
| AA@2016-11-01 | AA | 0.100% | -13.0% | 706 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.01347 | -69.4% | -0.9346% | 12.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01087 | 72.9% | 0.7919% | -10.3% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.01247 | 52.3% | 0.6520% | -8.5% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | 0.01533 | 42.0% | 0.6438% | -8.4% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.01159 | 55.3% | 0.6406% | -8.3% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01014 | 51.9% | 0.5258% | -6.8% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00971 | -53.9% | -0.5233% | 6.8% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.01044 | 48.2% | 0.5029% | -6.5% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | 0.01199 | -41.3% | -0.4956% | 6.4% |  |
| 2020-03-17 | VSTO@2015-02-10 | VSTO | 0.01272 | 37.6% | 0.4787% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.13 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **67,853**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
