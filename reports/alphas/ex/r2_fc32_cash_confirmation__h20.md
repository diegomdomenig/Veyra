# r2_fc32_cash_confirmation__h20

The main held 20 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC32 e).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 22% / -5% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 5.35 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0080 / 4.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.45 |
| residual Sharpe after momentum and reversal | 0.33 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.48 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 5.35 | 5.21 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.38 |
| Sharpe, gross, best-net half-life | 0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.30 |
| best-net half-life | 60 | 40 |
| style R² | 0.51 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.33** | 0.26 | -0.02 | 0.16 |
| unsmoothed (h0) | 0.44 | 0.33 | 0.26 | -0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | -0.03 | 0.03 | -0.01 | -0.07 | 0.60 | -0.03 | 0.19 | 0.21 | -0.22 | -0.26 | 0.02 | -0.12 | 0.31 | 0.51 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.44 | -2.47% | 3.52% | 27.9% |
| 2 | -0.56 | 0.35 | -1.45% | 2.12% | 16.8% |
| 5 | -0.62 | 0.12 | -1.29% | 1.29% | 10.2% |
| 10 | -0.50 | 0.08 | -0.91% | 0.80% | 6.3% |
| 20 | -0.40 | 0.03 | -0.72% | 0.53% | 4.2% |
| 40 | -0.31 | 0.05 | -0.58% | 0.42% | 3.4% |
| 60 | -0.27 | 0.06 | -0.51% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.29 | 0.28 | 0.24 | 0.22 | 0.22 | 0.22 | 0.17 | 0.20 | 0.19 | 0.20 | 0.18 | 0.22 | 0.20 | 0.18 | 0.21 | 0.18 | 0.18 | 0.19 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.48 | -0.10 | 1.48 | -0.10 | 0.87 | 0.49 |
| 2013 | 0.12 | -1.04 | -2.53 | -1.04 | -2.53 | -1.24 | -1.79 |
| 2014 | 0.44 | 0.11 | -1.56 | 0.11 | -1.56 | 0.65 | 0.08 |
| 2015 | 0.78 | 2.18 | 0.69 | 2.18 | 0.69 | 1.34 | 1.00 |
| 2016 | 0.40 | 1.19 | -0.40 | 1.19 | -0.40 | -1.16 | -1.50 |
| 2017 | 0.80 | 2.28 | 0.79 | 2.28 | 0.79 | 0.62 | 0.24 |
| 2018 | 0.22 | -0.85 | -2.34 | -0.85 | -2.34 | -0.03 | -0.44 |
| 2019 | 0.07 | -0.84 | -2.17 | -0.84 | -2.17 | -1.77 | -2.18 |
| 2020 | -0.14 | -0.51 | -1.29 | -0.51 | -1.29 | -0.67 | -0.88 |
| 2021 | 0.39 | 1.63 | 0.46 | 1.63 | 0.46 | 1.99 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 14% of the gross P&L (22% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.34% against 1.29%).
- Against the market: long side 0.39% a year (Sharpe 0.15), short side 0.86% (Sharpe 0.33; positive = its names lagged the market); long share 31%. Raw: long 7.95%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.17% | 0.10 | 0.27 |
| mid | 11% | 0.14% | 0.08 | 0.30 |
| high | 75% | 0.97% | 0.53 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.190% | -14.8% | 724 |
| ADTN@2004-01-02 | ADTN | -0.171% | -13.3% | 757 |
| PVH@2004-01-02 | PVH | -0.164% | -12.7% | 753 |
| JCP@2004-01-02 | JCP | 0.157% | 12.2% | 404 |
| FRED@2004-01-02 | FRED | 0.139% | 10.8% | 271 |
| UNFI@2004-01-02 | UNFI | 0.135% | 10.5% | 208 |
| JOYG@2004-01-02 | JOY | 0.122% | 9.5% | 414 |
| ORCL@2004-01-02 | ORCL | 0.106% | 8.2% | 731 |
| SFIX@2017-11-17 | SFIX | -0.105% | -8.2% | 163 |
| CMC@2004-01-02 | CMC | -0.097% | -7.6% | 553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.07611 | -19.2% | -1.4650% | -11.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04050 | 27.8% | -1.1252% | -8.8% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.02676 | -22.8% | 0.6104% | 4.8% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.02002 | 28.6% | -0.5729% | -4.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00707 | 72.9% | -0.5151% | -4.0% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.01887 | 27.1% | 0.5123% | 4.0% |  |
| 2016-01-26 | GBX@2004-01-02 | GBX | 0.06403 | 7.7% | 0.4921% | 3.8% |  |
| 2020-04-22 | LTD@2004-01-02 | LB | -0.02978 | -15.5% | 0.4617% | 3.6% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02297 | 20.1% | 0.4607% | 3.6% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.01631 | 28.1% | -0.4588% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.33 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **77,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
