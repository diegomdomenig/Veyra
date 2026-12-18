# r2_fs78_opinc_reclass_shift__acc

As the main score, events known by the acceptance rule.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 43% / -64% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.13 |
| residual Sharpe after momentum and reversal | 0.20 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.24 |
| rank IC x 100 | 0.29 | 0.18 |
| IC t-stat | 1.60 | 1.11 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.41 |
| Sharpe, gross, best-net half-life | 0.25 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.20** | 0.08 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.09 | 0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.11 | -0.08 | 0.00 | 0.04 | 0.11 | -0.01 | 0.10 | -0.02 | -0.05 | -0.08 | -0.06 | -0.05 | 0.11 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.15 | -0.19% | 0.48% | 3.8% |
| 2 | -0.02 | 0.16 | -0.08% | 0.41% | 3.2% |
| 5 | -0.01 | 0.17 | -0.05% | 0.38% | 3.1% |
| 10 | -0.00 | 0.18 | -0.01% | 0.37% | 2.9% |
| 20 | 0.02 | 0.19 | 0.05% | 0.35% | 2.8% |
| 40 | 0.06 | 0.24 | 0.20% | 0.33% | 2.6% |
| 60 | 0.07 | 0.25 | 0.22% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.32 | 0.31 | 0.31 | 0.32 | 0.30 | 0.30 | 0.32 | 0.32 | 0.29 | 0.29 | 0.30 | 0.31 | 0.27 | 0.27 | 0.27 | 0.25 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.36 | 0.15 | 0.43 | 0.18 | 0.36 | 0.15 |
| 2013 | 0.48 | -0.15 | -0.39 | -0.47 | -0.76 | -0.15 | -0.39 |
| 2014 | -0.15 | 1.41 | 1.21 | 1.61 | 1.35 | 1.41 | 1.21 |
| 2015 | 0.70 | 0.81 | 0.59 | 0.54 | 0.31 | 0.81 | 0.59 |
| 2016 | 0.14 | 0.76 | 0.58 | 0.14 | -0.08 | 0.76 | 0.58 |
| 2017 | -0.37 | 2.22 | 2.03 | 2.94 | 2.71 | 2.22 | 2.03 |
| 2018 | -0.65 | -0.07 | -0.29 | -0.97 | -1.24 | -0.07 | -0.29 |
| 2019 | 0.94 | -0.48 | -0.70 | -0.45 | -0.67 | -0.48 | -0.70 |
| 2020 | 0.47 | -0.02 | -0.16 | -0.47 | -0.63 | -0.02 | -0.16 |
| 2021 | 1.14 | -1.42 | -1.57 | -0.66 | -0.82 | -1.42 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -122% of the gross P&L (43% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.78% against 0.80%).
- Against the market: long side 0.79% a year (Sharpe 0.36), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.65%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.16% | 0.07 | 0.32 |
| mid | 39% | 0.31% | 0.15 | 0.34 |
| high | 41% | 0.33% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.361% | 45.2% | 336 |
| BCEI@2011-12-15 |  | -0.280% | -35.1% | 1379 |
| REGI@2012-01-19 | REGI | -0.274% | -34.4% | 2098 |
| DAR@2004-01-02 | DAR | -0.271% | -34.0% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.218% | 27.3% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.215% | -26.9% | 588 |
| AVLR@2018-06-15 | AVLR | -0.204% | -25.6% | 652 |
| FUL@2004-01-02 | FUL | -0.201% | -25.3% | 2517 |
| PANL@2004-01-02 | OLED | 0.183% | 23.0% | 2461 |
| ENDP@2004-01-02 | ENDP | 0.170% | 21.4% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02650 | 38.3% | -1.0153% | -12.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01272 | 74.6% | -0.9486% | -11.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01945 | 46.8% | -0.9109% | -11.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01673 | 48.3% | 0.8080% | 10.2% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.01973 | -39.0% | 0.7691% | 9.7% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.01908 | 37.0% | 0.7066% | 8.9% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01624 | 42.6% | -0.6917% | -8.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01464 | -44.6% | 0.6536% | 8.2% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01895 | 33.2% | -0.6285% | -7.9% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.01689 | 34.7% | -0.5859% | -7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -145% of the gross P&L (48% of the absolute contributions); top 10 names: -184%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.54% against 0.54%).
- Against the market: long side 0.38% a year (Sharpe 0.15), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 70%. Raw: long 8.24%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 0.81% | 0.32 | 0.32 |
| mid | -13% | -0.07% | -0.03 | 0.34 |
| high | -35% | -0.19% | -0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBR@2004-01-02 | NBR | 0.368% | 67.6% | 2037 |
| TLRY@2018-07-19 | TLRY | -0.361% | -66.4% | 588 |
| DAR@2004-01-02 | DAR | -0.327% | -60.1% | 2517 |
| EB@2018-09-20 | EB | 0.321% | 59.1% | 568 |
| MDR@2004-01-02 | MDR | -0.267% | -49.1% | 1576 |
| REGI@2012-01-19 | REGI | -0.264% | -48.5% | 2098 |
| BCEI@2011-12-15 | BCEI | -0.250% | -45.9% | 1259 |
| COH@2004-01-02 | TPR | -0.214% | -39.3% | 2517 |
| MU@2004-01-02 | MU | -0.210% | -38.5% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.202% | 37.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03773 | -35.3% | -1.3325% | -24.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03071 | -33.3% | 1.0215% | 18.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01355 | 74.6% | -1.0106% | -18.6% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02718 | 37.1% | 1.0094% | 18.6% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 18.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01939 | 46.8% | -0.9083% | -16.7% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01972 | -45.8% | -0.9040% | -16.6% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -16.4% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03310 | 25.7% | -0.8492% | -15.6% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02366 | 34.7% | -0.8210% | -15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.21 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **39,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
