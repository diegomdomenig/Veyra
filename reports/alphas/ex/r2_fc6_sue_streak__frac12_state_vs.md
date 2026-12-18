# r2_fc6_sue_streak__frac12_state_vs

__frac12 as a state signal, sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.92 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.07 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 7.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0068 / 7.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 0.58% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.99 | 0.51 |
| residual Sharpe after momentum and reversal | 0.92 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.66 |
| rank IC x 100 | 0.62 | 0.81 |
| IC t-stat | 7.78 | 7.27 |
| P&L t-stat, gross, unsmoothed | 3.08 | 1.62 |
| Sharpe, gross, best-net half-life | 1.00 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.00 | **0.92** | 0.07 | 0.00 | 0.07 |
| unsmoothed (h0) | 0.99 | 0.85 | 0.09 | 0.02 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | -0.11 | 0.13 | -0.06 | -0.06 | 0.24 | -0.02 | 0.33 | 0.06 | -0.14 | -0.20 | 0.12 | -0.11 | 0.12 | 0.24 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.99 | 0.56% | 0.38% | 3.0% |
| 2 | 0.45 | 0.95 | 0.54% | 0.34% | 2.7% |
| 5 | 0.44 | 0.93 | 0.52% | 0.33% | 2.6% |
| 10 | 0.43 | 0.92 | 0.51% | 0.32% | 2.5% |
| 20 | 0.44 | 0.93 | 0.51% | 0.31% | 2.5% |
| 40 | 0.48 | 0.97 | 0.55% | 0.31% | 2.4% |
| 60 | 0.51 | 1.00 | 0.58% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.58 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 0.57 | 0.10 | 0.86 | 0.33 | 0.57 | 0.10 |
| 2013 | 0.65 | 1.76 | 1.08 | 1.34 | 0.61 | 1.76 | 1.08 |
| 2014 | 0.40 | 0.63 | 0.06 | 0.81 | 0.15 | 0.63 | 0.06 |
| 2015 | 1.00 | 1.93 | 1.35 | 2.37 | 1.76 | 1.93 | 1.35 |
| 2016 | 0.28 | -0.35 | -0.87 | -0.21 | -0.73 | -0.35 | -0.87 |
| 2017 | 1.09 | 1.92 | 1.37 | 2.20 | 1.59 | 1.92 | 1.37 |
| 2018 | 0.54 | 1.11 | 0.63 | 1.08 | 0.54 | 1.11 | 0.63 |
| 2019 | 0.48 | 1.10 | 0.61 | 0.57 | 0.02 | 1.10 | 0.61 |
| 2020 | 0.05 | 0.25 | -0.16 | -0.05 | -0.44 | 0.25 | -0.16 |
| 2021 | 0.92 | 1.89 | 1.49 | 2.07 | 1.63 | 1.89 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.00

- Top 1% of name-days: -15% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.20% against 1.14%).
- Against the market: long side 0.88% a year (Sharpe 0.57), short side 0.26% (Sharpe 0.19; positive = its names lagged the market); long share 77%. Raw: long 8.75%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.23% | 0.36 | 0.28 |
| mid | 52% | 0.60% | 0.86 | 0.31 |
| high | 27% | 0.31% | 0.41 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.051% | -4.5% | 2517 |
| MTD@2004-01-02 | MTD | 0.045% | 4.0% | 2373 |
| POOL@2004-01-02 | POOL | 0.045% | 3.9% | 2379 |
| DPZ@2004-07-13 | DPZ | 0.043% | 3.7% | 2185 |
| TMO@2004-01-02 | TMO | 0.040% | 3.5% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.036% | 3.2% | 2378 |
| UNH@2004-01-02 | UNH | 0.036% | 3.2% | 2517 |
| CRM@2004-06-23 | CRM | -0.036% | -3.2% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.035% | 3.1% | 2512 |
| AAPL@2004-01-02 | AAPL | 0.033% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00085 | 171.6% | -0.1458% | -1.3% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00442 | 22.1% | 0.0976% | 0.9% |  |
| 2012-01-10 | BWA@2004-01-02 | BWA | 0.00788 | 12.3% | 0.0965% | 0.9% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00161 | 58.5% | 0.0941% | 0.8% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00473 | 18.8% | -0.0889% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00068 | 130.0% | 0.0885% | 0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00087 | 101.1% | 0.0877% | 0.8% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | -0.00489 | -16.3% | 0.0796% | 0.7% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00402 | -19.7% | 0.0792% | 0.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.00204 | 38.3% | -0.0782% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.99

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.26% against 1.19%).
- Against the market: long side 0.90% a year (Sharpe 0.57), short side 0.29% (Sharpe 0.21; positive = its names lagged the market); long share 76%. Raw: long 8.77%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.27% | 0.43 | 0.28 |
| mid | 53% | 0.63% | 0.90 | 0.31 |
| high | 24% | 0.28% | 0.37 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.049% | -4.1% | 2517 |
| MTD@2004-01-02 | MTD | 0.043% | 3.7% | 2373 |
| POOL@2004-01-02 | POOL | 0.042% | 3.6% | 2379 |
| DPZ@2004-07-13 | DPZ | 0.041% | 3.5% | 2185 |
| TMO@2004-01-02 | TMO | 0.039% | 3.3% | 2517 |
| CRM@2004-06-23 | CRM | -0.036% | -3.0% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.033% | 2.8% | 2378 |
| UNH@2004-01-02 | UNH | 0.033% | 2.7% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.032% | 2.7% | 2512 |
| CMCSA@2004-01-02 | CMCSA | 0.032% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1347% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00085 | 130.0% | 0.1105% | 0.9% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00525 | 18.8% | -0.0985% | -0.8% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00424 | 22.1% | 0.0934% | 0.8% |  |
| 2012-01-10 | BWA@2004-01-02 | BWA | 0.00749 | 12.3% | 0.0918% | 0.8% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00444 | -19.7% | 0.0876% | 0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00085 | 101.1% | 0.0860% | 0.7% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | -0.00527 | -16.3% | 0.0857% | 0.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00145 | 58.5% | 0.0846% | 0.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.00204 | 38.3% | -0.0782% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.70 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **31,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
