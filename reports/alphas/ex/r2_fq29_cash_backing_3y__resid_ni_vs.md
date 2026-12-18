# r2_fq29_cash_backing_3y__resid_ni_vs

__resid_ni sized by inverse volatility.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.39 / 1.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.30 / 1.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 11% / 17% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.90 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.42 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.30 | 1.02 |
| residual Sharpe after momentum and reversal | 1.39 | 1.29 |
| Sharpe, gross, returns clipped at ±30% | 1.30 | 1.03 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 3.61 | 3.72 |
| P&L t-stat, gross, unsmoothed | 3.90 | 3.14 |
| Sharpe, gross, best-net half-life | 1.30 | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.61 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.30 | **1.39** | 0.07 | -0.05 | 0.10 |
| unsmoothed (h0) | 1.30 | 1.39 | 0.07 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | 0.07 | 0.02 | 0.01 | 0.02 | 0.18 | 0.15 | 0.00 | 0.03 | -0.16 | -0.32 | -0.21 | -0.23 | 0.08 | 0.17 | 1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 1.30 | 1.01% | 0.37% | 2.9% |
| 2 | 0.77 | 1.24 | 0.96% | 0.34% | 2.7% |
| 5 | 0.75 | 1.21 | 0.94% | 0.33% | 2.6% |
| 10 | 0.74 | 1.19 | 0.93% | 0.32% | 2.5% |
| 20 | 0.73 | 1.18 | 0.92% | 0.31% | 2.5% |
| 40 | 0.69 | 1.13 | 0.87% | 0.31% | 2.5% |
| 60 | 0.66 | 1.10 | 0.83% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.73 | 0.11 | 0.73 | 0.11 | 0.73 | 0.11 |
| 2013 | 0.03 | 0.55 | -0.10 | 0.55 | -0.10 | 0.55 | -0.10 |
| 2014 | 0.48 | 2.03 | 1.49 | 2.03 | 1.49 | 2.03 | 1.49 |
| 2015 | 0.42 | 2.27 | 1.72 | 2.27 | 1.72 | 2.27 | 1.72 |
| 2016 | 0.09 | 0.82 | 0.34 | 0.82 | 0.34 | 0.82 | 0.34 |
| 2017 | 0.39 | 1.44 | 0.85 | 1.44 | 0.85 | 1.44 | 0.85 |
| 2018 | 0.72 | 3.01 | 2.57 | 3.01 | 2.57 | 3.01 | 2.57 |
| 2019 | -0.11 | -1.03 | -1.52 | -1.03 | -1.52 | -1.03 | -1.52 |
| 2020 | -0.21 | 0.35 | -0.06 | 0.35 | -0.06 | 0.35 | -0.06 |
| 2021 | 0.61 | 2.96 | 2.52 | 2.96 | 2.52 | 2.96 | 2.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.30

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.30 (return a year 1.61% against 1.63%).
- Against the market: long side 0.87% a year (Sharpe 0.60), short side 0.77% (Sharpe 0.64; positive = its names lagged the market); long share 53%. Raw: long 8.73%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.46% | 0.67 | 0.30 |
| mid | 27% | 0.45% | 0.66 | 0.32 |
| high | 44% | 0.72% | 1.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.060% | 3.6% | 2426 |
| CD@2004-01-02 | CAR | 0.054% | 3.3% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.046% | 2.8% | 2429 |
| FPL@2004-01-02 | NEE | 0.045% | 2.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.041% | 2.5% | 2517 |
| MRTN@2004-01-02 | MRTN | 0.040% | 2.4% | 2429 |
| NFLX@2004-01-02 | NFLX | -0.037% | -2.2% | 2517 |
| LOPE@2008-11-20 | LOPE | -0.035% | -2.1% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.035% | 2.1% | 2517 |
| WING@2015-06-12 | WING | 0.034% | 2.1% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2060% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00056 | 281.1% | 0.1580% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00065 | 230.9% | -0.1503% | -0.9% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | 0.00224 | 51.2% | 0.1147% | 0.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00103 | 108.3% | 0.1115% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00079 | 130.4% | -0.1033% | -0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00104 | 97.6% | -0.1017% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00057 | 172.2% | -0.0975% | -0.6% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | 0.00151 | -57.8% | -0.0870% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00051 | 170.8% | -0.0864% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **52,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
