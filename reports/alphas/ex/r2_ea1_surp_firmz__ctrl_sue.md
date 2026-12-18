# r2_ea1_surp_firmz__ctrl_sue

EA1 consensus-free pair (decision 2): SEC seasonal EPS surprise eps_sue, from the session it changes, linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 14% / 14% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0069 / 6.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.56 |
| residual Sharpe after momentum and reversal | 0.66 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.56 |
| rank IC x 100 | 0.50 | 0.57 |
| IC t-stat | 6.45 | 6.32 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.79 |
| Sharpe, gross, best-net half-life | 0.18 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.66** | 0.27 | -0.02 | 0.38 |
| unsmoothed (h0) | 0.72 | 0.66 | 0.27 | -0.02 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | -0.02 | 0.02 | -0.00 | -0.06 | 0.61 | -0.02 | 0.20 | 0.22 | -0.23 | -0.27 | 0.02 | -0.13 | 0.32 | 0.53 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.72 | -0.67% | 1.83% | 14.5% |
| 2 | -0.31 | 0.49 | -0.57% | 1.21% | 9.6% |
| 5 | -0.31 | 0.31 | -0.54% | 0.83% | 6.6% |
| 10 | -0.32 | 0.16 | -0.55% | 0.58% | 4.6% |
| 20 | -0.28 | 0.11 | -0.51% | 0.45% | 3.5% |
| 40 | -0.20 | 0.14 | -0.37% | 0.37% | 2.9% |
| 60 | -0.14 | 0.18 | -0.27% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.44 | 0.42 | 0.40 | 0.37 | 0.38 | 0.38 | 0.38 | 0.39 | 0.39 | 0.38 | 0.37 | 0.39 | 0.36 | 0.36 | 0.34 | 0.32 | 0.30 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.62 | 0.32 | 1.62 | 0.32 | 0.70 | 0.33 |
| 2013 | 0.45 | 0.65 | -1.00 | 0.65 | -1.00 | -0.94 | -1.44 |
| 2014 | 0.51 | 1.82 | 0.22 | 1.82 | 0.22 | 1.10 | 0.57 |
| 2015 | 1.23 | 2.76 | 1.57 | 2.76 | 1.57 | 1.40 | 1.08 |
| 2016 | 0.37 | -0.53 | -1.79 | -0.53 | -1.79 | -0.70 | -1.02 |
| 2017 | 0.90 | 2.17 | 0.82 | 2.17 | 0.82 | 0.51 | 0.14 |
| 2018 | 0.29 | 0.66 | -0.74 | 0.66 | -0.74 | -0.36 | -0.76 |
| 2019 | 0.07 | 0.33 | -0.87 | 0.33 | -0.87 | -1.17 | -1.55 |
| 2020 | 0.02 | -1.07 | -1.62 | -1.07 | -1.62 | -0.40 | -0.62 |
| 2021 | 0.59 | 1.87 | 0.84 | 1.87 | 0.84 | 1.79 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -55% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.30% against 1.41%).
- Against the market: long side 1.36% a year (Sharpe 0.84), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 97%. Raw: long 9.23%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.64% | 0.66 | 0.31 |
| mid | -6% | -0.08% | -0.08 | 0.33 |
| high | 60% | 0.85% | 0.79 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAV@2007-01-23 | AVAV | -0.076% | -5.4% | 1569 |
| AVII@2004-01-02 | SRPT | 0.061% | 4.4% | 1558 |
| UNFI@2004-01-02 | UNFI | 0.056% | 4.0% | 761 |
| CVM@2004-01-02 | CVM | 0.054% | 3.8% | 356 |
| SIG@2004-11-16 | SIG | 0.051% | 3.6% | 1668 |
| GME@2004-01-02 | GME | 0.050% | 3.5% | 1389 |
| RHAT@2004-01-02 |  | 0.048% | 3.4% | 1281 |
| TRXC@2014-04-15 | TRXC | -0.044% | -3.1% | 60 |
| BLI@2004-01-02 | BIG | -0.043% | -3.0% | 1682 |
| ICPT@2012-10-11 | ICPT | 0.042% | 3.0% | 1347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00324 | 199.7% | 0.6464% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00178 | 281.1% | 0.5009% | 3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00255 | 134.8% | 0.3441% | 2.4% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.01313 | -19.2% | -0.2527% | -1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00262 | 96.0% | -0.2519% | -1.8% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.00778 | 31.5% | 0.2445% | 1.7% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.00604 | 40.2% | -0.2427% | -1.7% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.01057 | 22.9% | 0.2424% | 1.7% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.01096 | 21.6% | -0.2365% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00250 | 92.7% | 0.2320% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.37 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **12,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
