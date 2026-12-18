# r2_pr17_predicted_jump_premium__signed

Main score times the sign of the mean residual on the matched past events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -265% / 15% / 185% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.50 | -0.46 |
| residual Sharpe after momentum and reversal | -0.20 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.15 |
| rank IC x 100 | -0.16 | -0.13 |
| IC t-stat | -1.09 | -0.97 |
| P&L t-stat, gross, unsmoothed | -1.57 | -1.44 |
| Sharpe, gross, best-net half-life | 0.10 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **-0.20** | 0.23 | 0.01 | 0.40 |
| unsmoothed (h0) | -0.50 | -0.50 | 0.15 | -0.10 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.15 | -0.00 | 0.00 | 0.05 | 0.61 | -0.01 | 0.28 | 0.10 | -0.25 | -0.25 | -0.20 | -0.20 | 0.15 | 0.40 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.13 | -0.50 | -7.59% | 5.58% | 44.3% |
| 2 | -1.79 | -0.68 | -5.79% | 3.33% | 26.4% |
| 5 | -1.55 | -0.63 | -4.01% | 2.14% | 17.0% |
| 10 | -1.22 | -0.41 | -2.43% | 1.36% | 10.8% |
| 20 | -0.81 | -0.16 | -1.38% | 0.85% | 6.7% |
| 40 | -0.51 | -0.01 | -0.84% | 0.57% | 4.5% |
| 60 | -0.34 | 0.10 | -0.56% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.01 | -0.15 | -0.07 | 0.01 | 0.03 | 0.04 | -0.06 | -0.13 | -0.05 | -0.09 | 0.02 | -0.08 | -0.01 | -0.11 | -0.31 | -0.13 | -0.09 | -0.09 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | -0.94 | -1.43 | 0.85 | -1.03 | -0.94 | -1.43 |
| 2013 | -0.21 | -0.69 | -1.27 | -0.14 | -2.27 | -0.69 | -1.27 |
| 2014 | 0.49 | -0.63 | -1.19 | 0.54 | -1.63 | -0.63 | -1.19 |
| 2015 | -0.85 | 0.33 | -0.13 | 1.13 | -0.84 | 0.33 | -0.13 |
| 2016 | -0.50 | -1.18 | -1.59 | -1.24 | -3.06 | -1.18 | -1.59 |
| 2017 | 0.40 | 0.01 | -0.42 | -1.28 | -2.97 | 0.01 | -0.42 |
| 2018 | -0.36 | 0.17 | -0.24 | -1.73 | -3.83 | 0.17 | -0.24 |
| 2019 | -0.53 | 0.28 | -0.14 | -4.12 | -5.78 | 0.28 | -0.14 |
| 2020 | -0.71 | -0.43 | -0.81 | -0.29 | -1.43 | -0.43 | -0.81 |
| 2021 | 0.31 | 3.46 | 3.05 | 0.90 | -0.33 | 3.46 | 3.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: -265% of the gross P&L (15% of the absolute contributions); top 10 names: 185%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.07% against 0.17%).
- Against the market: long side 0.58% a year (Sharpe 0.46), short side -0.41% (Sharpe -0.38; positive = its names lagged the market); long share 339%. Raw: long 8.44%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -132% | -0.22% | -0.26 | 0.31 |
| mid | 213% | 0.35% | 0.38 | 0.34 |
| high | 18% | 0.03% | 0.03 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.167% | 101.0% | 2285 |
| PLUG@2004-01-02 | PLUG | 0.053% | 32.3% | 379 |
| SYNA@2004-01-02 | SYNA | 0.047% | 28.7% | 2517 |
| PI@2016-07-21 | PI | -0.046% | -28.1% | 930 |
| P@2011-06-15 |  | -0.045% | -27.1% | 1452 |
| EHTH@2006-10-13 | EHTH | 0.045% | 27.0% | 1824 |
| SCST@2004-01-02 | SAIA | 0.043% | 25.8% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.042% | 25.4% | 1993 |
| TUP@2004-01-02 | TUP | 0.041% | 24.8% | 2368 |
| PLT@2004-01-02 | POLY | -0.041% | -24.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00359 | 134.8% | 0.4836% | 29.3% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00897 | -41.2% | -0.3697% | -22.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00383 | 92.7% | 0.3553% | 21.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00476 | 57.4% | 0.2735% | 16.6% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | 0.00982 | 26.7% | 0.2621% | 15.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00273 | 95.2% | 0.2600% | 15.8% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.01218 | -19.1% | 0.2331% | 14.1% |  |
| 2020-03-12 | PTIE@2004-01-02 | SAVA | 0.00952 | -23.1% | -0.2201% | -13.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00427 | 51.1% | 0.2183% | 13.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00311 | 67.9% | 0.2110% | 12.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 35% of the gross P&L (40% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.72% against -1.76%).
- Against the market: long side -0.29% a year (Sharpe -0.10), short side -1.45% (Sharpe -0.51; positive = its names lagged the market); long share 17%. Raw: long 7.56%, short -9.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.51% | -0.23 | 0.30 |
| mid | 31% | -0.54% | -0.26 | 0.33 |
| high | 40% | -0.70% | -0.34 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.184% | -10.4% | 405 |
| BBBY@2004-01-02 | BBBY | -0.173% | 9.8% | 2496 |
| PLUG@2004-01-02 | PLUG | 0.165% | -9.4% | 379 |
| GIII@2004-01-02 | GIII | 0.155% | -8.8% | 2517 |
| JBL@2004-01-02 | JBL | -0.146% | 8.3% | 2517 |
| DPII@2004-01-02 | INFI | 0.144% | -8.2% | 779 |
| MW@2004-01-02 | TLRD | -0.133% | 7.5% | 1948 |
| KRYS@2017-09-20 | KRYS | 0.120% | -6.8% | 405 |
| SWB@2004-01-02 |  | -0.118% | 6.7% | 2055 |
| ARNA@2004-01-02 | ARNA | -0.117% | 6.6% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.01273 | 124.5% | -1.5850% | 9.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01179 | 121.7% | 1.4348% | -8.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.02155 | 58.7% | 1.2640% | -7.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.01257 | 84.4% | -1.0606% | 6.0% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.01502 | -69.2% | 1.0385% | -5.9% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01596 | -58.3% | 0.9305% | -5.3% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.01421 | 52.8% | -0.7500% | 4.3% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01411 | 52.7% | 0.7435% | -4.2% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00986 | 72.9% | -0.7185% | 4.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00939 | 70.0% | -0.6574% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.26 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **7,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
