# r2_fs29_cover_vs_bs_gap__inq

Comparison: -(cover-to-cover change - X), the part of the change inside the quarter (also in the cash-flow statement), held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -67% / 15% / 110% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -1.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.05 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.10 | 0.04 |
| residual Sharpe after momentum and reversal | 0.45 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.09 |
| rank IC x 100 | -0.06 | 0.04 |
| IC t-stat | -0.83 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.14 |
| Sharpe, gross, best-net half-life | -0.07 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.45** | -0.35 | -0.08 | 0.29 |
| unsmoothed (h0) | 0.10 | 0.45 | -0.35 | -0.08 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.36 | -0.01 | 0.03 | -0.19 | -0.58 | 0.06 | -0.47 | 0.03 | 0.41 | 0.40 | 0.48 | 0.38 | -0.41 | 0.63 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.10 | -1.90% | 1.96% | 15.5% |
| 2 | -0.45 | 0.08 | -1.25% | 1.24% | 9.8% |
| 5 | -0.40 | 0.02 | -1.03% | 0.82% | 6.5% |
| 10 | -0.36 | -0.04 | -0.91% | 0.57% | 4.5% |
| 20 | -0.32 | -0.05 | -0.83% | 0.44% | 3.5% |
| 40 | -0.29 | -0.06 | -0.78% | 0.37% | 2.9% |
| 60 | -0.28 | -0.07 | -0.79% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.09 | -0.10 | -0.10 | -0.08 | -0.09 | -0.11 | -0.10 | -0.12 | -0.14 | -0.12 | -0.12 | -0.12 | -0.12 | -0.11 | -0.10 | -0.10 | -0.08 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.20 | 0.22 | 1.20 | 0.22 | 0.93 | 0.62 |
| 2013 | 0.19 | 1.00 | -0.21 | 1.00 | -0.21 | 1.13 | 0.75 |
| 2014 | 0.01 | 0.37 | -0.56 | 0.37 | -0.56 | -0.48 | -0.80 |
| 2015 | -0.35 | -0.99 | -1.82 | -0.99 | -1.82 | -1.01 | -1.23 |
| 2016 | 0.13 | 1.53 | 0.62 | 1.53 | 0.62 | 1.37 | 1.14 |
| 2017 | -0.12 | 1.14 | 0.09 | 1.14 | 0.09 | -0.49 | -0.75 |
| 2018 | -0.18 | -0.23 | -1.07 | -0.23 | -1.07 | -1.01 | -1.25 |
| 2019 | -0.03 | -0.88 | -1.64 | -0.88 | -1.64 | 0.15 | -0.06 |
| 2020 | -0.82 | -1.64 | -2.16 | -1.64 | -2.16 | -1.79 | -1.94 |
| 2021 | 0.28 | 1.08 | 0.59 | 1.08 | 0.59 | 1.60 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -67% of the gross P&L (15% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.27% against 0.30%).
- Against the market: long side 1.06% a year (Sharpe 0.50), short side -0.82% (Sharpe -0.35; positive = its names lagged the market); long share 433%. Raw: long 8.95%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.19% | 0.14 | 0.33 |
| mid | 14% | 0.04% | 0.03 | 0.36 |
| high | 22% | 0.07% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.210% | 69.7% | 1403 |
| BLI@2004-01-02 | BIG | 0.122% | 40.4% | 1680 |
| DBRN@2004-01-02 | ASNA | 0.114% | 37.7% | 854 |
| WDC@2004-01-02 | WDC | -0.104% | -34.5% | 1592 |
| CREE@2004-01-02 | WOLF | -0.100% | -33.1% | 1125 |
| AVGO@2009-08-06 | AVGO | -0.097% | -32.2% | 1092 |
| COHR@2004-01-02 | COHR | 0.093% | 31.0% | 1575 |
| RH@2012-11-02 | RH | 0.091% | 30.3% | 1310 |
| FLEX@2004-01-02 | FLEX | 0.088% | 29.1% | 1601 |
| TSLA@2010-06-29 | TSLA | -0.086% | -28.7% | 1691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00766 | 134.8% | 1.0327% | 34.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.01184 | 67.9% | 0.8038% | 26.7% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01835 | 40.2% | -0.7379% | -24.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.01084 | -60.0% | -0.6503% | -21.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00668 | 92.7% | 0.6193% | 20.6% |  |
| 2021-02-04 | GME@2004-01-02 | GME | 0.01431 | -42.1% | -0.6024% | -20.0% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | 0.02316 | 23.6% | 0.5454% | 18.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00238 | 199.7% | 0.4751% | 15.8% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | -0.01600 | -28.6% | 0.4573% | 15.2% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.00990 | 45.4% | 0.4492% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.15 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **10,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
