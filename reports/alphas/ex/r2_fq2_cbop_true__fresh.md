# r2_fq2_cbop_true__fresh

The main score only in the 30 sessions after the filing that revealed it (names outside held at 0).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 18% / -22% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 5.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 5.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.07 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | -0.03 |
| residual Sharpe after momentum and reversal | 0.49 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.24 |
| rank IC x 100 | 0.36 | 0.41 |
| IC t-stat | 5.73 | 4.30 |
| P&L t-stat, gross, unsmoothed | 1.55 | -0.08 |
| Sharpe, gross, best-net half-life | 0.55 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.49** | 0.09 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.55 | 0.49 | 0.09 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.17 | -0.28 | 0.10 | 0.01 | -0.17 | 0.10 | 0.11 | 0.06 | 0.15 | -0.01 | -0.12 | 0.35 | -0.08 | -0.02 | 0.28 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.55 | -1.33% | 2.54% | 20.1% |
| 2 | -0.31 | 0.42 | -0.78% | 1.58% | 12.5% |
| 5 | -0.15 | 0.44 | -0.33% | 1.05% | 8.3% |
| 10 | 0.02 | 0.47 | 0.04% | 0.65% | 5.2% |
| 20 | 0.10 | 0.45 | 0.20% | 0.43% | 3.4% |
| 40 | 0.19 | 0.50 | 0.38% | 0.33% | 2.6% |
| 60 | 0.26 | 0.55 | 0.51% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.33 | 0.32 | 0.30 | 0.29 | 0.29 | 0.28 | 0.29 | 0.31 | 0.31 | 0.30 | 0.31 | 0.30 | 0.31 | 0.31 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.62 | -1.88 | -0.62 | -1.88 | -1.02 | -1.33 |
| 2013 | -0.04 | -1.43 | -2.85 | -1.43 | -2.85 | -0.82 | -1.18 |
| 2014 | 0.32 | 0.82 | -0.49 | 0.82 | -0.49 | -0.08 | -0.39 |
| 2015 | 0.35 | 1.35 | 0.09 | 1.35 | 0.09 | 2.07 | 1.73 |
| 2016 | 0.10 | -0.52 | -1.80 | -0.52 | -1.80 | 0.13 | -0.22 |
| 2017 | 0.46 | 0.20 | -0.96 | 0.20 | -0.96 | -0.42 | -0.76 |
| 2018 | 0.78 | 2.12 | 0.85 | 2.12 | 0.85 | 2.33 | 2.01 |
| 2019 | 0.29 | 2.09 | 0.80 | 2.09 | 0.80 | -0.92 | -1.27 |
| 2020 | 0.18 | -0.78 | -1.55 | -0.78 | -1.55 | 0.18 | -0.07 |
| 2021 | 0.91 | 2.04 | 1.34 | 2.04 | 1.34 | 2.60 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -37% of the gross P&L (18% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.98% against 1.45%).
- Against the market: long side 1.73% a year (Sharpe 0.66), short side -0.30% (Sharpe -0.10; positive = its names lagged the market); long share 121%. Raw: long 9.60%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.91% | 0.56 | 0.31 |
| mid | 49% | 0.72% | 0.44 | 0.33 |
| high | -12% | -0.18% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.242% | -16.6% | 930 |
| BLI@2004-01-02 | BIG | 0.180% | 12.4% | 1237 |
| CVM@2004-01-02 | CVM | -0.175% | -12.1% | 273 |
| FIZ@2004-01-02 | FIZZ | 0.160% | 11.0% | 696 |
| HIBB@2004-01-02 | HIBB | 0.157% | 10.8% | 1210 |
| CREE@2004-01-02 | WOLF | -0.137% | -9.4% | 1240 |
| KMX@2004-01-02 | KMX | -0.128% | -8.8% | 1183 |
| BBBY@2004-01-02 | BBBY | -0.127% | -8.8% | 988 |
| DBRN@2004-01-02 | ASNA | -0.117% | -8.1% | 508 |
| JCP@2004-01-02 | JCP | 0.105% | 7.2% | 668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02389 | 72.5% | -1.7328% | -11.9% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | 0.02881 | 40.2% | 1.1575% | 8.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00640 | 168.1% | -1.0751% | -7.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01022 | 92.7% | -0.9473% | -6.5% |  |
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.03347 | -26.4% | -0.8826% | -6.1% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.02996 | 28.6% | -0.8572% | -5.9% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01294 | 52.1% | 0.6746% | 4.6% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01195 | 55.5% | -0.6627% | -4.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.01383 | 43.4% | -0.6011% | -4.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01020 | 57.4% | -0.5854% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.30 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **54,140**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
