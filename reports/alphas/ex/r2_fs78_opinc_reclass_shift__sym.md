# r2_fs78_opinc_reclass_shift__sym

Both legs at full weight: -ro for every recast (the downward leg at 1 instead of 0.25).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 43% / -45% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0022 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.20 |
| residual Sharpe after momentum and reversal | 0.24 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.31 |
| rank IC x 100 | 0.34 | 0.24 |
| IC t-stat | 1.90 | 1.51 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.67 |
| Sharpe, gross, best-net half-life | 0.31 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.16 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.24** | 0.10 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.22 | 0.17 | 0.09 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.01 | 0.11 | -0.08 | 0.01 | 0.03 | 0.14 | 0.01 | 0.09 | -0.04 | -0.06 | -0.08 | -0.06 | -0.06 | 0.09 | 0.04 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.22 | 0.04% | 0.49% | 3.9% |
| 2 | 0.09 | 0.27 | 0.30% | 0.41% | 3.3% |
| 5 | 0.10 | 0.28 | 0.34% | 0.39% | 3.1% |
| 10 | 0.10 | 0.28 | 0.35% | 0.37% | 2.9% |
| 20 | 0.10 | 0.28 | 0.34% | 0.35% | 2.8% |
| 40 | 0.13 | 0.31 | 0.41% | 0.34% | 2.7% |
| 60 | 0.13 | 0.31 | 0.40% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.36 | 0.36 | 0.37 | 0.40 | 0.41 | 0.39 | 0.39 | 0.40 | 0.39 | 0.35 | 0.33 | 0.33 | 0.32 | 0.29 | 0.33 | 0.33 | 0.33 | 0.30 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.36 | 0.15 | 0.37 | 0.12 | 0.32 | 0.11 |
| 2013 | 0.55 | -0.29 | -0.52 | -0.65 | -0.95 | -0.38 | -0.62 |
| 2014 | 0.43 | 1.02 | 0.81 | 1.40 | 1.13 | 0.97 | 0.76 |
| 2015 | 0.53 | 0.92 | 0.70 | 0.74 | 0.52 | 0.99 | 0.78 |
| 2016 | 0.19 | 0.92 | 0.73 | 0.23 | 0.01 | 0.89 | 0.71 |
| 2017 | -0.37 | 2.20 | 2.01 | 2.79 | 2.56 | 2.64 | 2.45 |
| 2018 | -0.52 | -0.07 | -0.29 | -0.71 | -0.99 | -0.19 | -0.41 |
| 2019 | 1.15 | 0.22 | 0.02 | 0.24 | 0.02 | 0.11 | -0.07 |
| 2020 | 0.32 | 0.07 | -0.07 | -0.51 | -0.67 | 0.01 | -0.13 |
| 2021 | 0.94 | -1.43 | -1.58 | -0.70 | -0.85 | -1.40 | -1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -71% of the gross P&L (43% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.96% against 0.97%).
- Against the market: long side 0.87% a year (Sharpe 0.39), short side 0.09% (Sharpe 0.03; positive = its names lagged the market); long share 90%. Raw: long 8.73%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.35% | 0.16 | 0.31 |
| mid | 29% | 0.28% | 0.13 | 0.34 |
| high | 35% | 0.34% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.361% | 37.2% | 336 |
| BCEI@2011-12-15 |  | -0.274% | -28.2% | 1379 |
| REGI@2012-01-19 | REGI | -0.271% | -27.9% | 2098 |
| DAR@2004-01-02 | DAR | -0.266% | -27.3% | 2517 |
| COHU@2004-01-02 | COHU | 0.227% | 23.4% | 1006 |
| SGMS@2004-01-02 | SGMS | 0.212% | 21.8% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.209% | -21.5% | 588 |
| FUL@2004-01-02 | FUL | -0.202% | -20.8% | 2517 |
| AVLR@2018-06-15 | AVLR | -0.202% | -20.8% | 652 |
| PANL@2004-01-02 | OLED | 0.184% | 18.9% | 2461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02654 | 38.3% | -1.0167% | -10.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01266 | 74.6% | -0.9442% | -9.7% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01994 | 46.8% | -0.9339% | -9.6% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01688 | 48.3% | 0.8151% | 8.4% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.02010 | -39.0% | 0.7834% | 8.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.01942 | 37.0% | 0.7189% | 7.4% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01613 | 42.6% | -0.6870% | -7.1% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01493 | -44.6% | 0.6666% | 6.9% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01897 | 33.2% | -0.6292% | -6.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.01130 | 54.5% | 0.6154% | 6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -61% of the gross P&L (48% of the absolute contributions); top 10 names: -109%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.79% against 0.78%).
- Against the market: long side 0.50% a year (Sharpe 0.19), short side 0.28% (Sharpe 0.09; positive = its names lagged the market); long share 64%. Raw: long 8.36%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 1.01% | 0.38 | 0.32 |
| mid | 3% | 0.02% | 0.01 | 0.34 |
| high | -31% | -0.25% | -0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBR@2004-01-02 | NBR | 0.379% | 48.4% | 2037 |
| TLRY@2018-07-19 | TLRY | -0.359% | -45.8% | 588 |
| DAR@2004-01-02 | DAR | -0.324% | -41.4% | 2517 |
| EB@2018-09-20 | EB | 0.310% | 39.6% | 568 |
| COHU@2004-01-02 | COHU | 0.264% | 33.7% | 1006 |
| REGI@2012-01-19 | REGI | -0.262% | -33.4% | 2098 |
| MDR@2004-01-02 | MDR | -0.231% | -29.5% | 1576 |
| COH@2004-01-02 | TPR | -0.212% | -27.1% | 2517 |
| MU@2004-01-02 | MU | -0.210% | -26.8% | 2517 |
| BCEI@2011-12-15 | BCEI | -0.209% | -26.8% | 1259 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03371 | -35.3% | -1.1904% | -15.2% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03071 | -33.3% | 1.0215% | 13.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01355 | 74.6% | -1.0106% | -12.9% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02669 | 37.1% | 0.9910% | 12.7% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 12.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01935 | 46.8% | -0.9061% | -11.6% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01953 | -45.8% | -0.8953% | -11.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -11.4% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03239 | 25.7% | -0.8310% | -10.6% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02366 | 34.7% | -0.8209% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **39,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
