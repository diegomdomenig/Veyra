# r2_fs78_opinc_reclass_shift__nomask_sym

No adoption mask, both legs at full weight (-ro).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 37% / 25% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.35 |
| residual Sharpe after momentum and reversal | 0.56 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.61 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 1.02 | 1.36 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.15 |
| Sharpe, gross, best-net half-life | 0.59 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.56** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.36 | 0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.10 | -0.07 | -0.01 | 0.04 | 0.09 | 0.02 | 0.07 | -0.02 | -0.02 | -0.03 | -0.03 | -0.06 | 0.06 | 0.03 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.37 | 0.43% | 0.47% | 3.7% |
| 2 | 0.19 | 0.40 | 0.59% | 0.39% | 3.1% |
| 5 | 0.22 | 0.42 | 0.65% | 0.37% | 2.9% |
| 10 | 0.26 | 0.47 | 0.79% | 0.35% | 2.8% |
| 20 | 0.31 | 0.52 | 0.91% | 0.34% | 2.7% |
| 40 | 0.37 | 0.58 | 1.02% | 0.32% | 2.5% |
| 60 | 0.37 | 0.59 | 0.98% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.15 | 0.14 | 0.15 | 0.16 | 0.13 | 0.13 | 0.14 | 0.14 | 0.10 | 0.08 | 0.07 | 0.06 | 0.06 | 0.09 | 0.11 | 0.11 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.36 | 0.15 | 0.37 | 0.12 | 0.36 | 0.15 |
| 2013 | 0.55 | -0.29 | -0.52 | -0.65 | -0.95 | -0.29 | -0.52 |
| 2014 | 0.43 | 1.02 | 0.81 | 1.40 | 1.13 | 1.02 | 0.81 |
| 2015 | 0.53 | 0.92 | 0.70 | 0.74 | 0.52 | 0.92 | 0.70 |
| 2016 | 0.19 | 0.92 | 0.73 | 0.23 | 0.01 | 0.92 | 0.73 |
| 2017 | -0.37 | 2.20 | 2.01 | 2.79 | 2.56 | 2.20 | 2.01 |
| 2018 | -0.63 | 0.23 | -0.03 | -0.16 | -0.54 | 0.23 | -0.03 |
| 2019 | -0.11 | -0.16 | -0.46 | 0.08 | -0.28 | -0.16 | -0.46 |
| 2020 | -0.10 | 1.50 | 1.25 | 0.13 | -0.12 | 1.50 | 1.25 |
| 2021 | 0.94 | -1.04 | -1.22 | -0.71 | -0.87 | -1.04 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 9% of the gross P&L (37% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.53% against 1.54%).
- Against the market: long side 0.68% a year (Sharpe 0.33), short side 0.87% (Sharpe 0.36; positive = its names lagged the market); long share 44%. Raw: long 8.54%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.24% | 0.14 | 0.30 |
| mid | 31% | 0.47% | 0.27 | 0.33 |
| high | 54% | 0.83% | 0.54 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.213% | 13.9% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.191% | 12.4% | 336 |
| TLRY@2018-07-19 | TLRY | -0.187% | -12.2% | 588 |
| PANL@2004-01-02 | OLED | 0.181% | 11.7% | 2461 |
| BCEI@2011-12-15 |  | -0.180% | -11.7% | 1379 |
| ENDP@2004-01-02 | ENDP | 0.167% | 10.9% | 1927 |
| AXK@2004-01-02 | AXDX | -0.163% | -10.6% | 1302 |
| CLF@2004-01-02 | CLF | 0.161% | 10.4% | 2223 |
| VVI@2004-01-02 | VVI | 0.153% | 9.9% | 2219 |
| MU@2004-01-02 | MU | -0.147% | -9.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02654 | 38.3% | -1.0167% | -6.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01266 | 74.6% | -0.9442% | -6.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01613 | 42.6% | -0.6870% | -4.5% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01897 | 33.2% | -0.6292% | -4.1% |  |
| 2012-02-28 | CECO@2004-01-02 | CECO | -0.03035 | -18.8% | 0.5690% | 3.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00310 | 172.2% | -0.5344% | -3.5% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.02548 | 19.7% | -0.5032% | -3.3% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | -0.02288 | -21.7% | 0.4954% | 3.2% |  |
| 2016-02-26 | HSC@2004-01-02 | HSC | -0.01322 | -37.3% | 0.4931% | 3.2% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.01906 | 25.8% | 0.4912% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 5% of the gross P&L (44% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.17% against 1.14%).
- Against the market: long side 0.39% a year (Sharpe 0.16), short side 0.76% (Sharpe 0.28; positive = its names lagged the market); long share 34%. Raw: long 8.25%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.90% | 0.42 | 0.30 |
| mid | 6% | 0.07% | 0.03 | 0.34 |
| high | 15% | 0.17% | 0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.357% | -31.2% | 588 |
| NBR@2004-01-02 | NBR | 0.348% | 30.5% | 2037 |
| DAR@2004-01-02 | DAR | -0.233% | -20.4% | 2517 |
| EB@2018-09-20 | EB | 0.226% | 19.8% | 568 |
| MU@2004-01-02 | MU | -0.212% | -18.6% | 2517 |
| COH@2004-01-02 | TPR | -0.194% | -17.0% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.192% | 16.8% | 2517 |
| PANL@2004-01-02 | OLED | 0.189% | 16.6% | 2461 |
| DGI@2009-05-14 |  | 0.188% | 16.4% | 1428 |
| DVN@2004-01-02 | DVN | -0.172% | -15.1% | 1247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01355 | 74.6% | -1.0106% | -8.9% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02669 | 37.1% | 0.9910% | 8.7% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 8.6% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -7.8% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03239 | 25.7% | -0.8310% | -7.3% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02085 | 38.3% | -0.7986% | -7.0% |  |
| 2021-07-28 | TLRY@2018-07-19 | TLRY | 0.03016 | 25.8% | 0.7771% | 6.8% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01707 | -42.6% | 0.7270% | 6.4% |  |
| 2021-03-11 | TLRY@2018-07-19 | TLRY | 0.04173 | 17.0% | 0.7090% | 6.2% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.01930 | 34.7% | -0.6695% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.06 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **40,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
