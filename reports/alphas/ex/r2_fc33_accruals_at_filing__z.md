# r2_fc33_accruals_at_filing__z

The main, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 27% / -1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 4.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.79 |
| residual Sharpe after momentum and reversal | 0.90 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.79 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 4.93 | 4.78 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.55 |
| Sharpe, gross, best-net half-life | 0.70 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.37 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.90** | -0.04 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.92 | 0.90 | -0.04 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.07 | 0.00 | -0.02 | -0.07 | -0.11 | -0.03 | -0.14 | -0.02 | 0.10 | 0.11 | 0.04 | 0.10 | -0.10 | 0.05 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.92 | -0.59% | 3.70% | 29.4% |
| 2 | -0.23 | 0.48 | -0.79% | 2.17% | 17.2% |
| 5 | -0.10 | 0.47 | -0.29% | 1.37% | 10.9% |
| 10 | 0.17 | 0.72 | 0.34% | 0.88% | 7.0% |
| 20 | 0.26 | 0.72 | 0.49% | 0.62% | 4.9% |
| 40 | 0.30 | 0.70 | 0.59% | 0.51% | 4.0% |
| 60 | 0.27 | 0.63 | 0.54% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.16 | 0.13 | 0.11 | 0.13 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 | 0.08 | 0.07 | 0.10 | 0.08 | 0.08 | 0.09 | 0.11 | 0.08 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 1.84 | 0.67 | 1.84 | 0.67 | 1.27 | 0.91 |
| 2013 | 0.32 | 1.90 | 0.57 | 1.90 | 0.57 | 1.93 | 1.34 |
| 2014 | 0.28 | 0.13 | -1.30 | 0.13 | -1.30 | -0.50 | -0.90 |
| 2015 | 0.18 | -0.82 | -2.08 | -0.82 | -2.08 | -0.80 | -1.21 |
| 2016 | 0.43 | 1.29 | 0.22 | 1.29 | 0.22 | 1.90 | 1.48 |
| 2017 | 0.06 | 2.07 | 1.05 | 2.07 | 1.05 | 1.65 | 1.29 |
| 2018 | 0.25 | 1.81 | 0.61 | 1.81 | 0.61 | 2.22 | 1.80 |
| 2019 | 0.35 | 1.60 | 0.24 | 1.60 | 0.24 | 2.27 | 1.83 |
| 2020 | 0.03 | -0.49 | -1.39 | -0.49 | -1.39 | -2.10 | -2.44 |
| 2021 | 0.21 | 0.63 | -0.17 | 0.63 | -0.17 | 0.78 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 20% of the gross P&L (27% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.23% against 3.35%).
- Against the market: long side 0.60% a year (Sharpe 0.18), short side 2.74% (Sharpe 0.77; positive = its names lagged the market); long share 18%. Raw: long 7.57%, short -4.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.26% | 0.94 | 0.30 |
| mid | 22% | 0.75% | 0.33 | 0.30 |
| high | 10% | 0.34% | 0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GCO@2004-01-02 | GCO | -0.244% | -7.3% | 714 |
| CODX@2017-07-12 | CODX | -0.242% | -7.2% | 159 |
| PAY@2005-04-29 | PAY | 0.241% | 7.2% | 440 |
| SFIX@2017-11-17 | SFIX | 0.209% | 6.2% | 171 |
| KMRT@2004-01-02 | SHLD | -0.176% | -5.3% | 459 |
| PDCO@2004-01-02 | PDCO | 0.168% | 5.0% | 715 |
| MJES@2005-01-26 | PTE | 0.163% | 4.9% | 46 |
| JOYG@2004-01-02 | JOY | -0.159% | -4.7% | 414 |
| STRP@2013-08-01 | STRP | 0.150% | 4.5% | 108 |
| ZUMZ@2005-05-06 | ZUMZ | -0.149% | -4.5% | 656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | CVM@2004-01-02 | CVM | -0.08681 | -22.4% | 1.9445% | 5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01228 | 151.2% | 1.8566% | 5.6% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.05094 | 28.6% | -1.4573% | -4.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04153 | 27.8% | -1.1536% | -3.4% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.05636 | 20.1% | -1.1302% | -3.4% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.02160 | 50.7% | -1.0951% | -3.3% |  |
| 2020-04-06 | CODX@2017-07-12 | CODX | -0.03079 | 25.7% | -0.7924% | -2.4% |  |
| 2016-01-19 | JOYG@2004-01-02 | JOY | 0.11515 | -6.5% | -0.7441% | -2.2% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.03649 | 20.2% | -0.7380% | -2.2% |  |
| 2018-10-12 | MJES@2005-01-26 | PTE | -0.07517 | -9.8% | 0.7373% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.15 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **80,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
