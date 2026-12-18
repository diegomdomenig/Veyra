# r2_pr20_semibeta_spread__mc_corr

Semicorrelations (ρN − ρM⁻) ⟂ ρ, exact centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.45 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.37 | 0.43 |
| residual Sharpe after momentum and reversal | -0.03 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.44 |
| rank IC x 100 | 0.28 | 0.39 |
| IC t-stat | 2.54 | 3.02 |
| P&L t-stat, gross, unsmoothed | 1.14 | 1.38 |
| Sharpe, gross, best-net half-life | 0.35 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.20 |
| best-net half-life | 20 | 5 |
| style R² | 0.36 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **-0.03** | 0.22 | 0.18 | 0.27 |
| unsmoothed (h0) | 0.37 | -0.03 | 0.22 | 0.18 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | 0.18 | 0.13 | -0.12 | 0.18 | 0.40 | -0.18 | 0.43 | -0.02 | -0.25 | -0.21 | -0.20 | -0.16 | 0.35 | 0.36 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.37 | 0.11% | 0.47% | 3.7% |
| 2 | 0.05 | 0.35 | 0.10% | 0.41% | 3.3% |
| 5 | 0.06 | 0.35 | 0.13% | 0.38% | 3.0% |
| 10 | 0.07 | 0.36 | 0.15% | 0.34% | 2.7% |
| 20 | 0.07 | 0.35 | 0.15% | 0.31% | 2.5% |
| 40 | 0.07 | 0.34 | 0.14% | 0.29% | 2.3% |
| 60 | 0.05 | 0.32 | 0.09% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.26 | 0.25 | 0.24 | 0.25 | 0.23 | 0.24 | 0.24 | 0.23 | 0.23 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.21 | 0.21 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.62 | 0.14 | 0.62 | 0.14 | 0.41 | 0.04 |
| 2013 | 0.48 | 1.05 | 0.48 | 1.05 | 0.48 | 0.96 | 0.53 |
| 2014 | -0.12 | 0.17 | -0.29 | 0.17 | -0.29 | 0.20 | -0.18 |
| 2015 | 0.02 | 0.34 | -0.04 | 0.34 | -0.04 | 0.27 | -0.06 |
| 2016 | 0.01 | -0.93 | -1.19 | -0.93 | -1.19 | -1.24 | -1.45 |
| 2017 | 0.97 | 1.53 | 1.10 | 1.53 | 1.10 | 1.82 | 1.50 |
| 2018 | -0.42 | -1.57 | -2.10 | -1.57 | -2.10 | -1.35 | -1.78 |
| 2019 | 0.10 | 0.46 | 0.01 | 0.46 | 0.01 | 0.44 | 0.07 |
| 2020 | 0.78 | 1.45 | 1.24 | 1.45 | 1.24 | 1.74 | 1.49 |
| 2021 | 0.75 | 0.26 | 0.03 | 0.26 | 0.03 | 0.32 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -13% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.75% against 0.83%).
- Against the market: long side 0.38% a year (Sharpe 0.30), short side 0.45% (Sharpe 0.39; positive = its names lagged the market); long share 46%. Raw: long 8.24%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.32% | -0.31 | 0.34 |
| mid | 68% | 0.56% | 0.51 | 0.33 |
| high | 71% | 0.59% | 0.55 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | -0.036% | -4.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.033% | 4.0% | 2331 |
| SIG@2004-11-16 | SIG | 0.032% | 3.9% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.031% | -3.8% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.031% | 3.7% | 1407 |
| TDSC@2004-01-02 | DDD | -0.031% | -3.7% | 2434 |
| NFLX@2004-01-02 | NFLX | 0.030% | 3.6% | 2517 |
| RRGB@2004-01-02 | RRGB | 0.030% | 3.6% | 2517 |
| STM@2004-01-02 | STM | 0.029% | 3.5% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.028% | -3.4% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00064 | 295.4% | 0.1884% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1444% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1426% | 1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00101 | 109.7% | -0.1113% | -1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00109 | 101.1% | 0.1105% | 1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00090 | 110.5% | 0.0999% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00067 | 145.0% | 0.0976% | 1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00089 | 108.0% | 0.0966% | 1.2% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00133 | 70.5% | 0.0939% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00054 | 168.1% | -0.0914% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.31 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **10,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
