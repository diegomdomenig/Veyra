# r2_fq49_owner_earnings_yield__nosbc_xtech

The yield without the stock-pay charge (__nosbc) outside technology and drugs (names inside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 13% / -42% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 1.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.60 |
| residual Sharpe after momentum and reversal | 0.69 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.63 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 2.59 | 2.62 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.85 |
| Sharpe, gross, best-net half-life | 0.53 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.69** | -0.23 | 0.04 | 0.15 |
| unsmoothed (h0) | 0.53 | 0.69 | -0.23 | 0.04 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | -0.36 | -0.05 | 0.07 | -0.09 | -0.40 | -0.06 | -0.41 | 0.11 | 0.32 | 0.31 | 0.57 | 0.33 | -0.24 | 0.51 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.53 | 0.67% | 0.51% | 4.0% |
| 2 | 0.17 | 0.40 | 0.44% | 0.36% | 2.9% |
| 5 | 0.09 | 0.30 | 0.23% | 0.32% | 2.6% |
| 10 | 0.03 | 0.24 | 0.08% | 0.30% | 2.4% |
| 20 | -0.01 | 0.19 | -0.03% | 0.29% | 2.3% |
| 40 | -0.04 | 0.16 | -0.09% | 0.28% | 2.2% |
| 60 | -0.05 | 0.15 | -0.13% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.20 | 0.17 | 0.15 | 0.13 | 0.13 | 0.12 | 0.11 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.11 | 0.09 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 1.94 | 1.46 | 1.94 | 1.46 | 1.94 | 1.46 |
| 2013 | 0.57 | 1.14 | 0.68 | 1.14 | 0.68 | 1.14 | 0.68 |
| 2014 | 0.62 | 0.78 | 0.39 | 0.78 | 0.39 | 0.78 | 0.39 |
| 2015 | 0.22 | 0.86 | 0.51 | 0.86 | 0.51 | 0.86 | 0.51 |
| 2016 | 0.77 | 3.20 | 2.81 | 3.20 | 2.81 | 3.20 | 2.81 |
| 2017 | 0.18 | -0.72 | -1.08 | -0.72 | -1.08 | -0.72 | -1.08 |
| 2018 | -0.09 | -0.01 | -0.32 | -0.01 | -0.32 | -0.01 | -0.32 |
| 2019 | -0.54 | -1.24 | -1.54 | -1.24 | -1.54 | -1.24 | -1.54 |
| 2020 | -0.71 | -1.54 | -1.76 | -1.54 | -1.76 | -1.54 | -1.76 |
| 2021 | 1.02 | 2.60 | 2.42 | 2.60 | 2.42 | 2.60 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -35% of the gross P&L (13% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.47% against 1.43%).
- Against the market: long side -0.16% a year (Sharpe -0.05), short side 1.59% (Sharpe 0.79; positive = its names lagged the market); long share -11%. Raw: long 7.72%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.71% | 0.57 | 0.33 |
| mid | 38% | 0.54% | 0.38 | 0.33 |
| high | 13% | 0.18% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.118% | 8.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.094% | -6.6% | 2478 |
| STRP@2013-08-01 |  | -0.086% | -6.0% | 565 |
| W@2014-10-02 | W | -0.086% | -6.0% | 1574 |
| CVNA@2017-04-28 | CVNA | -0.081% | -5.7% | 903 |
| BOOT@2014-10-30 | BOOT | -0.077% | -5.4% | 1471 |
| EXAS@2004-01-02 | EXAS | -0.076% | -5.4% | 2468 |
| RUN@2015-08-05 | RUN | -0.073% | -5.1% | 1300 |
| AMRC@2010-07-22 | AMRC | -0.070% | -4.9% | 442 |
| X@2004-01-02 | X | -0.069% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00217 | 151.2% | -0.3279% | -2.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00474 | 60.2% | -0.2853% | -2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00244 | 112.4% | -0.2742% | -1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00309 | 86.9% | -0.2682% | -1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00208 | 124.5% | -0.2591% | -1.8% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.00472 | -51.0% | 0.2407% | 1.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00210 | 108.3% | 0.2274% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00156 | 134.8% | -0.2107% | -1.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00272 | 76.2% | 0.2073% | 1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00252 | 81.1% | -0.2042% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **58,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
