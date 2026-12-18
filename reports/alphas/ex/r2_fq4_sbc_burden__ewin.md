# r2_fq4_sbc_burden__ewin

The main score only 50-70 sessions after the last earnings release, the weeks around the next one, when GAAP EPS shows the stock pay (names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 227% / 32% / -27% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -2.10 |
| annual return, net of 5 bps | -3.71% |
| daily turnover | 23.5% |
| cost-model cost a year | 13.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.74% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.11 |
| residual Sharpe after momentum and reversal | 0.23 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.11 |
| rank IC x 100 | -0.06 | 0.02 |
| IC t-stat | -0.81 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.34 |
| Sharpe, gross, best-net half-life | -0.08 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.46 |
| best-net half-life | 2 | 60 |
| style R² | 0.15 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.23** | -0.34 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.12 | 0.23 | -0.34 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.19 | 0.02 | -0.04 | -0.04 | -0.19 | 0.08 | -0.20 | 0.04 | 0.22 | 0.23 | 0.24 | 0.22 | -0.20 | 0.15 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.12 | -4.76% | 5.54% | 44.0% |
| 2 | -0.57 | -0.08 | -3.71% | 2.95% | 23.5% |
| 5 | -0.94 | -0.51 | -4.07% | 1.63% | 12.9% |
| 10 | -1.00 | -0.66 | -3.54% | 0.96% | 7.6% |
| 20 | -0.89 | -0.64 | -3.00% | 0.60% | 4.8% |
| 40 | -0.79 | -0.59 | -2.62% | 0.43% | 3.4% |
| 60 | -0.75 | -0.56 | -2.46% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.01 | 0.02 | -0.02 | -0.04 | -0.03 | -0.05 | -0.03 | -0.04 | -0.07 | -0.12 | -0.10 | -0.10 | -0.13 | -0.12 | -0.09 | -0.13 | -0.13 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.86 | 0.04 | 0.86 | 0.04 | 0.28 | -0.25 |
| 2013 | 0.07 | -0.43 | -1.31 | -0.43 | -1.31 | -0.06 | -0.70 |
| 2014 | -0.09 | 0.39 | -0.44 | 0.39 | -0.44 | 0.73 | 0.16 |
| 2015 | -0.17 | -1.33 | -2.18 | -1.33 | -2.18 | -1.67 | -2.29 |
| 2016 | 0.14 | 0.55 | -0.18 | 0.55 | -0.18 | 0.91 | 0.41 |
| 2017 | -0.32 | -2.15 | -2.93 | -2.15 | -2.93 | -1.28 | -1.84 |
| 2018 | -0.26 | 0.44 | -0.26 | 0.44 | -0.26 | -0.52 | -1.05 |
| 2019 | -0.23 | -0.21 | -0.94 | -0.21 | -0.94 | -0.36 | -0.88 |
| 2020 | -0.17 | 0.74 | 0.27 | 0.74 | 0.27 | -0.03 | -0.35 |
| 2021 | 0.32 | 1.24 | 0.70 | 1.24 | 0.70 | 0.63 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 227% of the gross P&L (32% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.84% against 1.02%).
- Against the market: long side 0.31% a year (Sharpe 0.05), short side 0.71% (Sharpe 0.11; positive = its names lagged the market); long share 31%. Raw: long 8.00%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | -0.89% | -0.18 | 0.31 |
| mid | 307% | 3.15% | 0.62 | 0.32 |
| high | -120% | -1.23% | -0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.731% | -71.3% | 496 |
| CTAS@2004-01-02 | CTAS | 0.473% | 46.1% | 193 |
| RH@2012-11-02 | RH | -0.434% | -42.3% | 309 |
| WGO@2004-01-02 | WGO | 0.427% | 41.6% | 365 |
| ACN@2004-01-02 | ACN | -0.418% | -40.8% | 511 |
| RPM@2004-01-02 | RPM | 0.417% | 40.7% | 444 |
| SGH@2017-05-24 | SGH | -0.413% | -40.3% | 190 |
| JOYG@2004-01-02 | JOY | -0.411% | -40.1% | 217 |
| JBL@2004-01-02 | JBL | 0.409% | 39.9% | 504 |
| MW@2004-01-02 | TLRD | 0.406% | 39.6% | 343 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.08486 | 36.4% | -3.0922% | -30.2% |  |
| 2012-03-28 | SNX@2004-01-02 | SNX | 0.23419 | -12.5% | -2.9300% | -28.6% |  |
| 2019-09-06 | DOMO@2018-06-29 | DOMO | -0.07737 | -37.4% | 2.8971% | 28.3% |  |
| 2020-03-17 | PLCE@2004-01-02 | PLCE | -0.09352 | -29.1% | 2.7233% | 26.6% |  |
| 2021-03-08 | GME@2004-01-02 | GME | 0.06273 | 41.2% | 2.5848% | 25.3% |  |
| 2020-03-25 | WGO@2004-01-02 | WGO | 0.11985 | 21.1% | 2.5314% | 24.7% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.10567 | -23.4% | -2.4778% | -24.2% |  |
| 2020-03-19 | SGH@2017-05-24 | SGH | -0.09628 | 25.5% | -2.4527% | -24.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.02356 | 103.9% | 2.4482% | 23.9% |  |
| 2021-06-10 | GME@2004-01-02 | GME | 0.08786 | -27.2% | -2.3862% | -23.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.01 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **55,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
