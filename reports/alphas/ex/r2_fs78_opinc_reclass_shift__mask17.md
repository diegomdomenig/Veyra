# r2_fs78_opinc_reclass_shift__mask17

As the main score, the mask also covering fiscal years starting in 2017 (early adopters).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.21 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 48% / -112% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0039 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.23 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.14 | 0.14 |
| residual Sharpe after momentum and reversal | 0.21 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.23 |
| rank IC x 100 | 0.23 | 0.18 |
| IC t-stat | 1.10 | 0.94 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.45 |
| Sharpe, gross, best-net half-life | 0.25 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.25 | **0.21** | 0.08 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.08 | 0.09 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.08 | -0.06 | 0.01 | 0.01 | 0.11 | 0.02 | 0.08 | -0.01 | -0.04 | -0.07 | -0.04 | -0.05 | 0.08 | 0.03 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.14 | -0.14% | 0.43% | 3.4% |
| 2 | 0.01 | 0.17 | 0.03% | 0.37% | 2.9% |
| 5 | 0.04 | 0.20 | 0.16% | 0.35% | 2.8% |
| 10 | 0.06 | 0.22 | 0.22% | 0.34% | 2.7% |
| 20 | 0.08 | 0.23 | 0.27% | 0.33% | 2.6% |
| 40 | 0.09 | 0.25 | 0.31% | 0.32% | 2.5% |
| 60 | 0.06 | 0.22 | 0.21% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.25 | 0.25 | 0.23 | 0.23 | 0.23 | 0.21 | 0.22 | 0.23 | 0.25 | 0.21 | 0.22 | 0.21 | 0.22 | 0.18 | 0.19 | 0.18 | 0.19 | 0.19 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.32 | 0.11 | 0.37 | 0.12 | 0.32 | 0.11 |
| 2013 | 0.42 | -0.21 | -0.45 | -0.41 | -0.71 | -0.21 | -0.45 |
| 2014 | -0.12 | 1.39 | 1.18 | 1.56 | 1.30 | 1.39 | 1.18 |
| 2015 | 0.72 | 0.75 | 0.53 | 0.47 | 0.23 | 0.75 | 0.53 |
| 2016 | 0.22 | 0.79 | 0.61 | 0.16 | -0.06 | 0.79 | 0.61 |
| 2017 | -0.44 | 2.16 | 2.00 | 2.41 | 2.23 | 2.16 | 2.00 |
| 2018 | -3.52 | 0.47 | 0.36 | -0.67 | -0.76 | 0.47 | 0.36 |
| 2019 | -0.23 | -0.67 | -0.77 | -0.80 | -0.91 | -0.67 | -0.77 |
| 2020 | 0.53 | -0.15 | -0.29 | -0.46 | -0.63 | -0.15 | -0.29 |
| 2021 | 1.09 | -1.44 | -1.58 | -0.79 | -0.94 | -1.44 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.25

- Top 1% of name-days: -68% of the gross P&L (48% of the absolute contributions); top 10 names: -112%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.82% against 0.86%).
- Against the market: long side 0.83% a year (Sharpe 0.34), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.76%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.09% | 0.04 | 0.27 |
| mid | 42% | 0.36% | 0.16 | 0.30 |
| high | 47% | 0.41% | 0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.352% | -41.1% | 1821 |
| BLNK@2018-02-14 | BLNK | 0.351% | 41.0% | 336 |
| DAR@2004-01-02 | DAR | -0.286% | -33.4% | 2240 |
| BCEI@2011-12-15 | BCEI | -0.258% | -30.1% | 1232 |
| TLRY@2018-07-19 | TLRY | -0.247% | -28.8% | 587 |
| SGMS@2004-01-02 | SGMS | 0.218% | 25.4% | 2240 |
| PANL@2004-01-02 | OLED | 0.198% | 23.2% | 2184 |
| FUL@2004-01-02 | FUL | -0.198% | -23.2% | 2240 |
| CBIZ@2004-01-02 | CBZ | -0.197% | -22.9% | 2188 |
| AXK@2004-01-02 | AXDX | -0.186% | -21.7% | 1025 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04455 | -33.3% | 1.4817% | 17.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01859 | 74.6% | -1.3864% | -16.2% |  |
| 2018-04-06 | NLNK@2011-11-11 | NLNK | -0.03074 | -42.6% | 1.3104% | 15.3% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02339 | 46.8% | -1.0955% | -12.8% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02519 | 38.3% | -0.9652% | -11.3% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.02920 | 31.1% | 0.9068% | 10.6% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.02323 | -39.0% | 0.9056% | 10.6% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01891 | -44.6% | 0.8443% | 9.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01649 | 48.3% | 0.7967% | 9.3% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.02136 | 37.0% | 0.7911% | 9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -87% of the gross P&L (51% of the absolute contributions); top 10 names: -202%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.54% against 0.50%).
- Against the market: long side 0.34% a year (Sharpe 0.13), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 68%. Raw: long 7.92%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.55% | 0.21 | 0.27 |
| mid | 16% | 0.08% | 0.03 | 0.29 |
| high | -27% | -0.13% | -0.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.398% | -79.6% | 1741 |
| NBR@2004-01-02 | NBR | 0.366% | 73.3% | 1867 |
| TLRY@2018-07-19 | TLRY | -0.366% | -73.2% | 587 |
| DAR@2004-01-02 | DAR | -0.327% | -65.4% | 2160 |
| EB@2018-09-20 | EB | 0.312% | 62.4% | 568 |
| PANL@2004-01-02 | OLED | 0.237% | 47.5% | 2104 |
| BCEI@2011-12-15 | BCEI | -0.212% | -42.5% | 1152 |
| COH@2004-01-02 | TPR | -0.212% | -42.4% | 2160 |
| MU@2004-01-02 | MU | -0.211% | -42.3% | 2160 |
| LEN@2004-01-02 | LEN | -0.200% | -40.0% | 2140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.02383 | 74.6% | -1.7774% | -35.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04459 | -33.3% | 1.4829% | 29.7% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.03274 | 31.1% | 1.0165% | 20.4% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02718 | 37.1% | 1.0094% | 20.2% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 19.6% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01939 | 46.8% | -0.9083% | -18.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01972 | -45.8% | -0.9040% | -18.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -17.8% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03310 | 25.7% | -0.8492% | -17.0% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02366 | 34.7% | -0.8210% | -16.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.11 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **39,146**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
