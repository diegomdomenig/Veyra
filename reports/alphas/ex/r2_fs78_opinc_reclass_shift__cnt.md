# r2_fs78_opinc_reclass_shift__cnt

Count of events: -1 per upward, +0.25 per downward recast (clipped +-3).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 43% / -134% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.08 |
| residual Sharpe after momentum and reversal | 0.17 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.20 |
| rank IC x 100 | 0.30 | 0.27 |
| IC t-stat | 1.66 | 1.66 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.27 |
| Sharpe, gross, best-net half-life | 0.22 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.17** | 0.07 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.04 | 0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.10 | -0.08 | 0.00 | 0.05 | 0.10 | -0.01 | 0.09 | -0.03 | -0.05 | -0.08 | -0.06 | -0.05 | 0.11 | 0.03 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.10 | -0.37% | 0.48% | 3.8% |
| 2 | -0.04 | 0.15 | -0.13% | 0.41% | 3.2% |
| 5 | -0.03 | 0.15 | -0.09% | 0.38% | 3.0% |
| 10 | -0.02 | 0.16 | -0.06% | 0.37% | 2.9% |
| 20 | -0.01 | 0.17 | -0.03% | 0.35% | 2.8% |
| 40 | 0.03 | 0.21 | 0.10% | 0.33% | 2.6% |
| 60 | 0.04 | 0.22 | 0.13% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.32 | 0.31 | 0.33 | 0.32 | 0.30 | 0.31 | 0.32 | 0.32 | 0.29 | 0.29 | 0.29 | 0.30 | 0.26 | 0.27 | 0.28 | 0.28 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.36 | 0.15 | 0.37 | 0.12 | 0.36 | 0.15 |
| 2013 | 0.43 | -0.19 | -0.42 | -0.49 | -0.78 | -0.19 | -0.42 |
| 2014 | -0.20 | 1.41 | 1.20 | 1.73 | 1.47 | 1.41 | 1.20 |
| 2015 | 0.84 | 0.61 | 0.38 | 0.35 | 0.11 | 0.61 | 0.38 |
| 2016 | 0.23 | 0.81 | 0.62 | 0.15 | -0.07 | 0.81 | 0.62 |
| 2017 | -0.36 | 2.22 | 2.04 | 2.79 | 2.56 | 2.22 | 2.04 |
| 2018 | -0.48 | -0.06 | -0.28 | -1.03 | -1.30 | -0.06 | -0.28 |
| 2019 | 0.76 | -0.51 | -0.72 | -0.47 | -0.69 | -0.51 | -0.72 |
| 2020 | 0.52 | -0.09 | -0.22 | -0.48 | -0.64 | -0.09 | -0.22 |
| 2021 | 1.09 | -1.42 | -1.56 | -0.79 | -0.94 | -1.42 | -1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -158% of the gross P&L (43% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.68% against 0.70%).
- Against the market: long side 0.76% a year (Sharpe 0.35), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share 110%. Raw: long 8.63%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.08% | 0.04 | 0.32 |
| mid | 50% | 0.35% | 0.17 | 0.34 |
| high | 39% | 0.27% | 0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.362% | 51.8% | 336 |
| BCEI@2011-12-15 |  | -0.276% | -39.4% | 1379 |
| REGI@2012-01-19 | REGI | -0.270% | -38.5% | 2098 |
| COHU@2004-01-02 | COHU | -0.269% | -38.5% | 1006 |
| DAR@2004-01-02 | DAR | -0.266% | -38.1% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.216% | 30.8% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.214% | -30.6% | 588 |
| AVLR@2018-06-15 | AVLR | -0.203% | -29.0% | 652 |
| FUL@2004-01-02 | FUL | -0.201% | -28.7% | 2517 |
| PANL@2004-01-02 | OLED | 0.184% | 26.2% | 2461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02652 | 38.3% | -1.0161% | -14.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01257 | 74.6% | -0.9375% | -13.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01944 | 46.8% | -0.9105% | -13.0% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01691 | 48.3% | 0.8166% | 11.7% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.01972 | -39.0% | 0.7685% | 11.0% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.01918 | 37.0% | 0.7103% | 10.2% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01630 | 42.6% | -0.6942% | -9.9% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01470 | -44.6% | 0.6563% | 9.4% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01914 | 33.2% | -0.6346% | -9.1% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.02960 | 19.7% | -0.5844% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -286% of the gross P&L (48% of the absolute contributions); top 10 names: -371%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.36% against 0.36%).
- Against the market: long side 0.25% a year (Sharpe 0.09), short side 0.12% (Sharpe 0.04; positive = its names lagged the market); long share 67%. Raw: long 8.10%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 205% | 0.73% | 0.29 | 0.32 |
| mid | -34% | -0.12% | -0.05 | 0.34 |
| high | -71% | -0.25% | -0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBR@2004-01-02 | NBR | 0.378% | 105.6% | 2037 |
| TLRY@2018-07-19 | TLRY | -0.364% | -101.8% | 588 |
| DAR@2004-01-02 | DAR | -0.325% | -90.9% | 2517 |
| EB@2018-09-20 | EB | 0.313% | 87.6% | 568 |
| REGI@2012-01-19 | REGI | -0.265% | -74.1% | 2098 |
| MDR@2004-01-02 | MDR | -0.229% | -64.1% | 1576 |
| COH@2004-01-02 | TPR | -0.211% | -59.1% | 2517 |
| BCEI@2011-12-15 | BCEI | -0.211% | -59.1% | 1259 |
| MU@2004-01-02 | MU | -0.210% | -58.8% | 2517 |
| LEN@2004-01-02 | LEN | -0.202% | -56.4% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03372 | -35.3% | -1.1910% | -33.3% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03066 | -33.3% | 1.0197% | 28.5% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02712 | 37.1% | 1.0072% | 28.2% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01339 | 74.6% | -0.9985% | -27.9% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03833 | 25.5% | 0.9774% | 27.3% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01937 | 46.8% | -0.9069% | -25.4% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02113 | 42.6% | -0.8998% | -25.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01952 | -45.8% | -0.8951% | -25.0% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03310 | 25.7% | -0.8492% | -23.8% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02372 | 34.7% | -0.8230% | -23.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.24 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **38,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
