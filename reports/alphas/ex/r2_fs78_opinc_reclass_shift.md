# r2_fs78_opinc_reclass_shift

Sum over the last 252 sessions of comparative-column recasts of a prior period's operating income with revenue and net income unchanged (|dRev| < 0.5%, |dNI| < 0.1% of first-reported revenue): -ro for upward recasts (ro = (restated - first-reported op_income) / |first-reported revenue| > 0.2%), +0.25|ro| for downward ones; ASU 2017-07 / ASC 606 adoption year masked; clipped +-0.05; known at filed + 1; other names 0; sessions with under 10 event names NaN.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 43% / -64% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0031 / -0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.09 |
| residual Sharpe after momentum and reversal | 0.20 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.24 |
| rank IC x 100 | 0.29 | 0.20 |
| IC t-stat | 1.63 | 1.22 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.29 |
| Sharpe, gross, best-net half-life | 0.25 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.25 | **0.20** | 0.08 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.11 | 0.05 | 0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.11 | -0.08 | 0.00 | 0.04 | 0.11 | -0.01 | 0.10 | -0.02 | -0.05 | -0.08 | -0.06 | -0.05 | 0.11 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.11 | -0.34% | 0.49% | 3.9% |
| 2 | -0.02 | 0.16 | -0.08% | 0.41% | 3.2% |
| 5 | -0.01 | 0.17 | -0.04% | 0.38% | 3.1% |
| 10 | 0.00 | 0.18 | 0.00% | 0.37% | 2.9% |
| 20 | 0.02 | 0.19 | 0.06% | 0.35% | 2.8% |
| 40 | 0.06 | 0.24 | 0.20% | 0.33% | 2.6% |
| 60 | 0.07 | 0.25 | 0.22% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.32 | 0.31 | 0.33 | 0.32 | 0.31 | 0.31 | 0.32 | 0.33 | 0.30 | 0.29 | 0.29 | 0.30 | 0.26 | 0.26 | 0.26 | 0.27 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.36 | 0.15 | 0.37 | 0.12 | 0.36 | 0.15 |
| 2013 | 0.42 | -0.15 | -0.39 | -0.41 | -0.71 | -0.15 | -0.39 |
| 2014 | -0.12 | 1.41 | 1.21 | 1.56 | 1.30 | 1.41 | 1.21 |
| 2015 | 0.72 | 0.81 | 0.60 | 0.47 | 0.23 | 0.81 | 0.60 |
| 2016 | 0.22 | 0.77 | 0.58 | 0.16 | -0.06 | 0.77 | 0.58 |
| 2017 | -0.37 | 2.21 | 2.02 | 2.79 | 2.56 | 2.21 | 2.02 |
| 2018 | -0.60 | -0.06 | -0.28 | -1.01 | -1.28 | -0.06 | -0.28 |
| 2019 | 0.88 | -0.47 | -0.69 | -0.45 | -0.67 | -0.47 | -0.69 |
| 2020 | 0.53 | -0.02 | -0.15 | -0.46 | -0.63 | -0.02 | -0.15 |
| 2021 | 1.09 | -1.43 | -1.58 | -0.79 | -0.94 | -1.43 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.25

- Top 1% of name-days: -125% of the gross P&L (43% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.78% against 0.80%).
- Against the market: long side 0.80% a year (Sharpe 0.36), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.66%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.16% | 0.07 | 0.32 |
| mid | 40% | 0.32% | 0.15 | 0.34 |
| high | 41% | 0.33% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.367% | 46.1% | 336 |
| BCEI@2011-12-15 |  | -0.280% | -35.2% | 1379 |
| REGI@2012-01-19 | REGI | -0.274% | -34.5% | 2098 |
| DAR@2004-01-02 | DAR | -0.270% | -34.0% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.218% | 27.3% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.215% | -26.9% | 588 |
| AVLR@2018-06-15 | AVLR | -0.204% | -25.6% | 652 |
| FUL@2004-01-02 | FUL | -0.202% | -25.3% | 2517 |
| PANL@2004-01-02 | OLED | 0.183% | 23.0% | 2461 |
| ENDP@2004-01-02 | ENDP | 0.170% | 21.4% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02654 | 38.3% | -1.0167% | -12.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01268 | 74.6% | -0.9456% | -11.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01946 | 46.8% | -0.9112% | -11.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01712 | 48.3% | 0.8269% | 10.4% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.01969 | -39.0% | 0.7673% | 9.6% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.01909 | 37.0% | 0.7068% | 8.9% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01613 | 42.6% | -0.6870% | -8.6% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01465 | -44.6% | 0.6539% | 8.2% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.01898 | 33.2% | -0.6293% | -7.9% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.01685 | 34.7% | -0.5845% | -7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -240% of the gross P&L (48% of the absolute contributions); top 10 names: -338%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.39% against 0.39%).
- Against the market: long side 0.28% a year (Sharpe 0.11), short side 0.12% (Sharpe 0.04; positive = its names lagged the market); long share 71%. Raw: long 8.14%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 0.72% | 0.28 | 0.32 |
| mid | -30% | -0.12% | -0.05 | 0.34 |
| high | -54% | -0.21% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBR@2004-01-02 | NBR | 0.378% | 96.4% | 2037 |
| TLRY@2018-07-19 | TLRY | -0.365% | -93.0% | 588 |
| DAR@2004-01-02 | DAR | -0.324% | -82.7% | 2517 |
| EB@2018-09-20 | EB | 0.311% | 79.4% | 568 |
| REGI@2012-01-19 | REGI | -0.265% | -67.5% | 2098 |
| MDR@2004-01-02 | MDR | -0.229% | -58.4% | 1576 |
| BCEI@2011-12-15 | BCEI | -0.212% | -54.0% | 1259 |
| COH@2004-01-02 | TPR | -0.211% | -53.8% | 2517 |
| MU@2004-01-02 | MU | -0.210% | -53.6% | 2517 |
| LEN@2004-01-02 | LEN | -0.200% | -51.0% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-30 | MDR@2004-01-02 | MDR | 0.03371 | -35.3% | -1.1904% | -30.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03071 | -33.3% | 1.0215% | 26.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01355 | 74.6% | -1.0106% | -25.8% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | 0.02718 | 37.1% | 1.0094% | 25.8% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03835 | 25.5% | 0.9779% | 25.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01939 | 46.8% | -0.9083% | -23.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01972 | -45.8% | -0.9040% | -23.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02087 | 42.6% | -0.8889% | -22.7% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03310 | 25.7% | -0.8492% | -21.7% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02366 | 34.7% | -0.8210% | -20.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.22 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **38,586**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
