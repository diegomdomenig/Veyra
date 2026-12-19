# r2_fl91_declaration_delay__vs_ontime_h21

FL91 late against on-time (gated, post hoc): among regular payers in the 21 sessions from E + 7 days (E as in the main), -1 while no new dividend record is known, 0 for those whose record came; names outside the window neutral; members only.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 36% / 14% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.01% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / 0.58% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.44 |
| residual Sharpe after momentum and reversal | 0.62 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.45 |
| rank IC x 100 | 0.10 | -0.01 |
| IC t-stat | 1.09 | -0.09 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.41 |
| Sharpe, gross, best-net half-life | 0.39 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.13 |
| best-net half-life | 10 | 5 |
| style R² | 0.08 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.62** | -0.00 | -0.09 | 0.00 |
| unsmoothed (h0) | 0.57 | 0.62 | -0.00 | -0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.07 | -0.06 | 0.09 | -0.04 | -0.16 | 0.06 | 0.06 | 0.06 | -0.00 | -0.00 | -0.01 | -0.05 | 0.03 | -0.01 | 0.08 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.57 | -1.57% | 4.42% | 35.1% |
| 2 | -0.13 | 0.45 | -0.54% | 2.31% | 18.3% |
| 5 | -0.02 | 0.44 | -0.05% | 1.45% | 11.5% |
| 10 | -0.00 | 0.39 | -0.01% | 0.95% | 7.6% |
| 20 | -0.03 | 0.31 | -0.07% | 0.63% | 5.0% |
| 40 | -0.06 | 0.24 | -0.13% | 0.44% | 3.5% |
| 60 | -0.04 | 0.26 | -0.07% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.02 | 0.04 | 0.06 | 0.04 | 0.00 | 0.06 | 0.05 | 0.13 | 0.04 | 0.15 | 0.11 | 0.14 | 0.15 | 0.18 | 0.11 | 0.16 | 0.15 | 0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.10 | 0.71 | -0.33 | 0.71 | -0.33 | 1.37 | 0.87 |
| 2015 | 0.05 | 0.29 | -1.13 | 0.29 | -1.13 | 0.68 | 0.12 |
| 2016 | 0.10 | 1.48 | 0.22 | 1.48 | 0.22 | 2.33 | 1.79 |
| 2017 | 0.06 | -1.06 | -2.36 | -1.06 | -2.36 | -0.48 | -0.98 |
| 2018 | 0.07 | 1.01 | 0.25 | 1.01 | 0.25 | -0.98 | -1.45 |
| 2019 | 0.00 | 0.13 | -0.78 | 0.13 | -0.78 | -0.36 | -0.79 |
| 2020 | -0.03 | 0.84 | 0.08 | 0.84 | 0.08 | 1.04 | 0.74 |
| 2021 | 0.47 | 1.71 | 0.51 | 1.71 | 0.51 | 0.58 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 22% of the gross P&L (36% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 3.08% against 3.02%).
- Against the market: long side -0.09% a year (Sharpe -0.03), short side 2.68% (Sharpe 0.47; positive = its names lagged the market); long share -3%. Raw: long 5.30%, short -2.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.28% | 0.37 | 0.19 |
| mid | 15% | 0.44% | 0.14 | 0.21 |
| high | 43% | 1.29% | 0.36 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.713% | 23.6% | 18 |
| GPRE@2006-03-15 | GPRE | -0.385% | -12.8% | 326 |
| PRGS@2004-01-02 | PRGS | 0.297% | 9.8% | 109 |
| WGO@2004-01-02 | WGO | 0.270% | 8.9% | 300 |
| RTN@2004-01-02 |  | 0.251% | 8.3% | 463 |
| CSFL@2004-01-02 | CSFL | -0.248% | -8.2% | 75 |
| MOV@2004-01-02 | MOV | -0.242% | -8.0% | 360 |
| MXIM@2004-01-02 | MXIM | -0.240% | -7.9% | 525 |
| EQT@2004-01-02 | EQT | 0.232% | 7.7% | 307 |
| PRSP@2004-01-02 | PB | -0.232% | -7.7% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-06 | PLCE@2004-01-02 | PLCE | -0.41016 | -13.4% | 5.4888% | 18.2% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.07085 | 43.0% | -3.0454% | -10.1% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.07710 | 35.3% | -2.7203% | -9.0% |  |
| 2021-01-15 | PRGS@2004-01-02 | PRGS | -0.28261 | -9.6% | 2.7039% | 9.0% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06315 | -38.2% | 2.4114% | 8.0% |  |
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.27361 | -8.4% | 2.3093% | 7.7% |  |
| 2019-06-21 | KFY@2004-01-02 | KFY | -0.12829 | -17.5% | 2.2395% | 7.4% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05903 | -36.5% | 2.1560% | 7.1% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.06734 | -29.7% | 2.0030% | 6.6% |  |
| 2020-01-29 | EQT@2004-01-02 | EQT | -0.22081 | -8.8% | 1.9502% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **76,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
