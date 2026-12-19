# r2_an14_rc_valuation_vs_fundamental__h21

As main, DECAY over 21 sessions.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.22 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.38 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 27% / 13% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.26 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.15 |
| residual Sharpe after momentum and reversal | 0.22 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.33 |
| rank IC x 100 | 0.13 | 0.17 |
| IC t-stat | 2.50 | 2.97 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.47 |
| Sharpe, gross, best-net half-life | 0.33 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.36 | **0.22** | 0.41 | -0.05 | 0.33 |
| unsmoothed (h0) | 0.18 | 0.21 | 0.30 | -0.20 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | 0.10 | 0.07 | -0.05 | -0.04 | 0.68 | 0.00 | 0.29 | 0.16 | -0.30 | -0.28 | -0.25 | -0.20 | 0.23 | 0.52 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.18 | -2.70% | 3.26% | 25.9% |
| 2 | -0.41 | 0.12 | -1.75% | 2.05% | 16.3% |
| 5 | -0.31 | 0.13 | -1.22% | 1.49% | 11.8% |
| 10 | -0.17 | 0.20 | -0.63% | 1.10% | 8.8% |
| 20 | 0.04 | 0.36 | 0.13% | 0.77% | 6.1% |
| 40 | -0.05 | 0.24 | -0.13% | 0.53% | 4.2% |
| 60 | 0.07 | 0.33 | 0.18% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.16 | 0.12 | 0.14 | 0.14 | 0.15 | 0.14 | 0.11 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.17 | 0.17 | 0.17 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.83 | 0.40 | 1.70 | 0.70 | 0.61 | 0.28 |
| 2013 | 0.38 | 1.48 | 1.05 | 1.85 | 0.78 | 1.33 | 0.99 |
| 2014 | 0.16 | 1.08 | 0.63 | 1.61 | 0.53 | 1.41 | 1.02 |
| 2015 | 0.23 | 0.46 | 0.07 | 1.47 | 0.53 | 0.64 | 0.34 |
| 2016 | 0.03 | -1.20 | -1.55 | -0.23 | -0.91 | -1.50 | -1.78 |
| 2017 | -0.16 | 0.01 | -0.27 | -0.85 | -1.40 | 0.39 | 0.11 |
| 2018 | 0.17 | 0.88 | 0.62 | -0.87 | -1.65 | -0.36 | -0.64 |
| 2019 | 0.08 | -0.16 | -0.45 | 0.28 | -0.60 | -0.22 | -0.45 |
| 2020 | 0.05 | -0.03 | -0.28 | -0.75 | -1.36 | 0.42 | 0.23 |
| 2021 | 0.12 | 0.67 | 0.37 | -0.82 | -1.62 | 1.19 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.36

- Top 1% of name-days: -71% of the gross P&L (27% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.22% against 1.14%).
- Against the market: long side 0.49% a year (Sharpe 0.21), short side 0.64% (Sharpe 0.26; positive = its names lagged the market); long share 43%. Raw: long 8.41%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.28% | 0.22 | 0.14 |
| mid | 29% | 0.33% | 0.21 | 0.29 |
| high | 47% | 0.53% | 0.23 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.396% | 34.6% | 1932 |
| ARWR@2004-09-03 | ARWR | 0.244% | 21.4% | 1247 |
| APA@2004-01-02 | APA | -0.150% | -13.1% | 2099 |
| CWEI@2004-01-02 |  | -0.144% | -12.6% | 1340 |
| TLRY@2018-07-19 | TLRY | -0.122% | -10.7% | 447 |
| NVCR@2015-10-02 | NVCR | 0.115% | 10.1% | 923 |
| FSLR@2006-11-17 | FSLR | 0.111% | 9.7% | 2486 |
| URBN@2004-01-02 | URBN | -0.102% | -8.9% | 2338 |
| X@2004-01-02 | X | -0.102% | -8.9% | 2428 |
| MRO@2004-01-02 | MRO | -0.096% | -8.4% | 2109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-08 | VRX@2004-01-02 | VRX | 0.13521 | 8.9% | 1.1987% | 10.5% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.04459 | 24.0% | 1.0714% | 9.4% |  |
| 2018-05-14 | PRTA@2012-12-21 | PRTA | -0.11140 | 8.2% | -0.9142% | -8.0% |  |
| 2018-05-10 | PRTA@2012-12-21 | PRTA | -0.09996 | 9.1% | -0.9068% | -7.9% |  |
| 2018-05-11 | PRTA@2012-12-21 | PRTA | -0.10616 | 6.3% | -0.6675% | -5.8% |  |
| 2018-05-17 | PRTA@2012-12-21 | PRTA | -0.13114 | -5.1% | 0.6625% | 5.8% |  |
| 2018-05-04 | PRTA@2012-12-21 | PRTA | -0.10096 | 6.2% | -0.6277% | -5.5% |  |
| 2018-06-11 | ARWR@2004-09-03 | ARWR | 0.07371 | 7.8% | 0.5720% | 5.0% |  |
| 2018-05-21 | PRTA@2012-12-21 | PRTA | -0.13778 | -4.1% | 0.5681% | 5.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00496 | 103.9% | -0.5158% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: 24% of the gross P&L (14% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.89% against 0.79%).
- Against the market: long side 1.75% a year (Sharpe 0.54), short side -0.95% (Sharpe -0.26; positive = its names lagged the market); long share 220%. Raw: long 8.87%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.49% | 0.26 | 0.12 |
| mid | 1% | 0.01% | 0.00 | 0.27 |
| high | 38% | 0.30% | 0.09 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.254% | -32.2% | 95 |
| LPI@2011-12-15 | LPI | 0.210% | 26.6% | 191 |
| APA@2004-01-02 | APA | -0.199% | -25.1% | 497 |
| VRX@2004-01-02 | BHC | 0.180% | 22.8% | 310 |
| RIMM@2004-01-02 | BB | 0.176% | 22.3% | 510 |
| ZONA@2004-01-02 | RPRX | 0.176% | 22.2% | 21 |
| ATHN@2007-09-20 | ATHN | 0.169% | 21.4% | 359 |
| HCA@2011-03-10 | HCA | -0.165% | -20.9% | 190 |
| ARWR@2004-09-03 | ARWR | 0.158% | 20.0% | 64 |
| ARCT@2017-11-16 | ARCT | -0.152% | -19.3% | 54 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-11 | ARWR@2004-09-03 | ARWR | 0.17690 | 8.3% | 1.4742% | 18.7% |  |
| 2016-09-21 | NVAX@2004-01-02 | NVAX | -0.04378 | 32.9% | -1.4393% | -18.3% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.02453 | -57.4% | 1.4075% | 17.8% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | -0.03023 | 35.4% | -1.0693% | -13.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00756 | 130.4% | -0.9856% | -12.5% |  |
| 2018-05-11 | PRTA@2012-12-21 | PRTA | -0.15471 | 6.3% | -0.9728% | -12.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00932 | 103.9% | -0.9682% | -12.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01021 | 87.0% | -0.8879% | -11.3% |  |
| 2016-09-19 | NVAX@2004-01-02 | NVAX | -0.05619 | 15.5% | -0.8712% | -11.0% |  |
| 2017-10-03 | LUV@2004-01-02 | LUV | 0.18386 | 4.5% | 0.8275% | 10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **89,231**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
