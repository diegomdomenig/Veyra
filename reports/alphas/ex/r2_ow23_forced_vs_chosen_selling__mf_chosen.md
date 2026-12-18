# r2_ow23_forced_vs_chosen_selling__mf_chosen

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, chosen leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -272% / 22% / -65% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -2.14 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 53% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.54 |
| residual Sharpe after momentum and reversal | 0.34 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.55 |
| rank IC x 100 | -0.24 | -0.03 |
| IC t-stat | -2.14 | -0.31 |
| P&L t-stat, gross, unsmoothed | 1.06 | 1.76 |
| Sharpe, gross, best-net half-life | 0.25 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.07 |
| best-net half-life | 20 | 2 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.32 | **0.34** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.34 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.07 | -0.04 | 0.05 | -0.11 | 0.00 | 0.12 | -0.14 | 0.04 | 0.13 | 0.05 | 0.02 | 0.07 | -0.11 | 0.06 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.32 | -0.39% | 0.73% | 5.8% |
| 2 | -0.18 | 0.26 | -0.32% | 0.54% | 4.3% |
| 5 | -0.17 | 0.25 | -0.29% | 0.48% | 3.8% |
| 10 | -0.13 | 0.26 | -0.23% | 0.43% | 3.4% |
| 20 | -0.13 | 0.25 | -0.22% | 0.39% | 3.1% |
| 40 | -0.17 | 0.20 | -0.27% | 0.34% | 2.7% |
| 60 | -0.14 | 0.22 | -0.22% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.25 | -0.27 | -0.25 | -0.24 | -0.24 | -0.23 | -0.17 | -0.17 | -0.18 | -0.19 | -0.20 | -0.16 | -0.14 | -0.11 | -0.09 | -0.10 | -0.12 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.05 | -0.64 | 0.05 | -0.64 | -0.01 | -0.49 |
| 2013 | -0.31 | 1.38 | 0.65 | 1.38 | 0.65 | 1.85 | 1.40 |
| 2014 | -0.27 | -0.34 | -1.04 | -0.34 | -1.04 | -0.24 | -0.72 |
| 2015 | -0.54 | -0.67 | -1.32 | -0.67 | -1.32 | 0.42 | -0.02 |
| 2016 | -0.20 | 0.34 | -0.24 | 0.34 | -0.24 | -1.22 | -1.64 |
| 2017 | 0.26 | 0.90 | 0.27 | 0.90 | 0.27 | 1.09 | 0.63 |
| 2018 | 0.01 | 0.22 | -0.37 | 0.22 | -0.37 | -0.46 | -0.87 |
| 2019 | -0.10 | 0.71 | 0.14 | 0.71 | 0.14 | -0.20 | -0.61 |
| 2020 | 0.06 | -0.16 | -0.59 | -0.16 | -0.59 | 0.51 | 0.19 |
| 2021 | -1.10 | 0.84 | 0.49 | 0.84 | 0.49 | 0.69 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.32

- Top 1% of name-days: -272% of the gross P&L (22% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.53% against 0.59%).
- Against the market: long side -0.31% a year (Sharpe -0.33), short side 0.88% (Sharpe 0.44; positive = its names lagged the market); long share -54%. Raw: long 7.56%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 188% | 1.10% | 0.79 | 0.34 |
| mid | -83% | -0.49% | -0.34 | 0.36 |
| high | -5% | -0.03% | -0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | -0.084% | -14.3% | 945 |
| CCXI@2012-02-08 | CCXI | -0.070% | -11.8% | 483 |
| NTLA@2016-05-06 | NTLA | -0.066% | -11.3% | 1048 |
| TTD@2016-09-21 | TTD | -0.060% | -10.2% | 1070 |
| TWOU@2014-03-28 | TWOU | -0.060% | -10.2% | 1595 |
| SGY@2004-01-02 | SGY | 0.059% | 10.1% | 1027 |
| GEB@2004-01-02 | INO | -0.058% | -9.9% | 1305 |
| CATM@2007-12-11 |  | 0.057% | 9.6% | 2390 |
| SAGE@2014-07-18 | SAGE | -0.052% | -8.9% | 1638 |
| TWP@2004-01-02 | TREX | -0.050% | -8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00535 | 171.6% | -0.9182% | -15.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00502 | 83.4% | -0.4185% | -7.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00417 | 96.0% | -0.4000% | -6.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00513 | -72.0% | 0.3696% | 6.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00535 | 68.1% | -0.3640% | -6.2% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00555 | -61.8% | 0.3430% | 5.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00468 | 65.2% | -0.3048% | -5.2% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00451 | -67.2% | 0.3029% | 5.2% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00441 | 65.0% | -0.2863% | -4.9% |  |
| 2021-06-28 | NTLA@2016-05-06 | NTLA | -0.00568 | 50.2% | -0.2854% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.21 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **25,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
