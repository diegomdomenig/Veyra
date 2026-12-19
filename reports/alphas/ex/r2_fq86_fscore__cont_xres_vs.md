# r2_fq86_fscore__cont_xres_vs

__cont_xres sized by inverse volatility.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -124% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 7.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 7.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.15 |
| residual Sharpe after momentum and reversal | 0.44 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.21 |
| rank IC x 100 | 0.72 | 0.82 |
| IC t-stat | 7.40 | 6.31 |
| P&L t-stat, gross, unsmoothed | 1.79 | 0.45 |
| Sharpe, gross, best-net half-life | 0.54 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.14 |
| best-net half-life | 60 | 0 |
| style R² | 0.37 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.44** | 0.22 | -0.01 | 0.38 |
| unsmoothed (h0) | 0.56 | 0.44 | 0.22 | -0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.03 | 0.07 | -0.02 | -0.09 | 0.42 | 0.09 | 0.30 | 0.13 | -0.19 | -0.33 | 0.05 | -0.31 | 0.22 | 0.37 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.56 | 0.20% | 0.46% | 3.7% |
| 2 | 0.09 | 0.50 | 0.15% | 0.40% | 3.2% |
| 5 | 0.07 | 0.47 | 0.11% | 0.38% | 3.0% |
| 10 | 0.04 | 0.43 | 0.06% | 0.36% | 2.9% |
| 20 | 0.03 | 0.42 | 0.05% | 0.35% | 2.8% |
| 40 | 0.11 | 0.49 | 0.16% | 0.33% | 2.6% |
| 60 | 0.16 | 0.54 | 0.23% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.69 | 0.66 | 0.65 | 0.65 | 0.64 | 0.62 | 0.61 | 0.60 | 0.58 | 0.58 | 0.57 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.53 | 0.52 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 0.00 | -0.62 | 0.00 | -0.62 | -0.34 | -0.82 |
| 2013 | 0.42 | -0.65 | -1.37 | -0.65 | -1.37 | -0.83 | -1.40 |
| 2014 | 1.04 | 1.86 | 1.10 | 1.86 | 1.10 | 1.42 | 0.82 |
| 2015 | 1.17 | 1.78 | 1.32 | 1.78 | 1.32 | 1.47 | 1.07 |
| 2016 | 0.34 | -0.62 | -1.05 | -0.62 | -1.05 | -0.78 | -1.14 |
| 2017 | 1.26 | 1.83 | 1.32 | 1.83 | 1.32 | 1.07 | 0.60 |
| 2018 | 0.88 | 1.44 | 0.96 | 1.44 | 0.96 | 1.17 | 0.78 |
| 2019 | -0.13 | -2.10 | -2.63 | -2.10 | -2.63 | -1.64 | -2.08 |
| 2020 | 0.16 | -0.45 | -0.75 | -0.45 | -0.75 | 0.56 | 0.25 |
| 2021 | 1.40 | 2.76 | 2.42 | 2.76 | 2.42 | 2.39 | 2.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -124% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.01% against 0.92%).
- Against the market: long side 0.79% a year (Sharpe 0.45), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 8.67%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.19% | 0.26 | 0.29 |
| mid | 70% | 0.64% | 0.83 | 0.32 |
| high | 9% | 0.08% | 0.10 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.052% | 5.6% | 2477 |
| NFLX@2004-01-02 | NFLX | -0.042% | -4.5% | 2517 |
| INTU@2004-01-02 | INTU | 0.041% | 4.5% | 2517 |
| CPRT@2004-01-02 | CPRT | 0.040% | 4.4% | 2517 |
| SAM@2004-01-02 | SAM | 0.038% | 4.1% | 2481 |
| IDXX@2004-01-02 | IDXX | 0.034% | 3.7% | 2517 |
| POOL@2004-01-02 | POOL | 0.034% | 3.7% | 2517 |
| FLT@2010-12-15 | FLT | -0.033% | -3.7% | 2413 |
| ADP@2004-01-02 | ADP | -0.033% | -3.6% | 2517 |
| MED@2004-01-02 | MED | 0.033% | 3.6% | 2402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00203 | 66.2% | 0.1344% | 1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00112 | 81.1% | -0.0908% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00078 | 114.4% | -0.0888% | -1.0% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00198 | -44.4% | -0.0880% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00086 | 91.1% | 0.0787% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00065 | 120.1% | -0.0782% | -0.9% |  |
| 2015-02-06 | XLS@2011-11-01 | XLS | -0.00215 | 36.3% | -0.0779% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00062 | 124.5% | -0.0776% | -0.8% |  |
| 2019-08-07 | CBM@2004-01-02 | CBM | -0.00164 | 47.1% | -0.0773% | -0.8% |  |
| 2012-07-16 | PRX@2004-01-02 | PRX | -0.00205 | 36.7% | -0.0753% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.83 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **83,827**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
