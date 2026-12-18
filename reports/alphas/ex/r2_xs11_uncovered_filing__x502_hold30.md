# r2_xs11_uncovered_filing__x502_hold30

As __x502_hold21, held flat 30 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.26 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 11.6% |
| cost-model cost a year | 5.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 1.48% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.56 |
| residual Sharpe after momentum and reversal | 0.74 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.63 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.26 | 1.03 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.59 |
| Sharpe, gross, best-net half-life | 0.51 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.05 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.74** | 0.05 | -0.16 | 0.03 |
| unsmoothed (h0) | 0.62 | 0.74 | 0.05 | -0.16 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | -0.01 | 0.10 | -0.05 | -0.11 | 0.06 | 0.15 | -0.00 | 0.11 | -0.03 | -0.05 | -0.05 | -0.06 | 0.00 | 0.06 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.62 | -0.25% | 2.12% | 16.8% |
| 2 | -0.01 | 0.51 | -0.04% | 1.46% | 11.6% |
| 5 | -0.04 | 0.42 | -0.13% | 1.16% | 9.2% |
| 10 | -0.08 | 0.35 | -0.22% | 0.92% | 7.3% |
| 20 | -0.13 | 0.26 | -0.31% | 0.69% | 5.4% |
| 40 | -0.20 | 0.17 | -0.41% | 0.51% | 4.0% |
| 60 | -0.19 | 0.17 | -0.36% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.04 | 0.07 | 0.10 | 0.07 | 0.08 | 0.06 | 0.07 | 0.07 | 0.04 | 0.06 | 0.05 | 0.04 | 0.03 | -0.01 | -0.00 | 0.00 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.14 | 0.24 | 1.14 | 0.24 | 0.96 | 0.27 |
| 2013 | 0.12 | 1.52 | 0.51 | 1.52 | 0.51 | 1.93 | 1.20 |
| 2014 | -0.13 | 0.18 | -0.67 | 0.18 | -0.67 | 0.02 | -0.65 |
| 2015 | 0.19 | 1.74 | 1.01 | 1.74 | 1.01 | 1.53 | 0.96 |
| 2016 | 0.15 | 1.37 | 0.65 | 1.37 | 0.65 | 1.34 | 0.80 |
| 2017 | -0.08 | -0.51 | -1.19 | -0.51 | -1.19 | -0.41 | -1.00 |
| 2018 | 0.10 | 0.66 | -0.02 | 0.66 | -0.02 | 0.31 | -0.23 |
| 2019 | 0.04 | 1.47 | 0.72 | 1.47 | 0.72 | 1.35 | 0.77 |
| 2020 | 0.04 | 1.05 | 0.58 | 1.05 | 0.58 | 0.68 | 0.34 |
| 2021 | -0.02 | -1.77 | -2.40 | -1.77 | -2.40 | -1.69 | -2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 15% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.28% against 2.12%).
- Against the market: long side 0.20% a year (Sharpe 0.08), short side 1.86% (Sharpe 0.67; positive = its names lagged the market); long share 10%. Raw: long 8.02%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.58% | 0.23 | 0.32 |
| mid | 84% | 1.77% | 0.82 | 0.36 |
| high | -11% | -0.23% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.179% | 8.4% | 206 |
| CRC@2014-12-01 | CRC | -0.169% | -8.0% | 257 |
| ZGNX@2010-11-23 | ZGNX | -0.157% | -7.4% | 275 |
| NVAX@2004-01-02 | NVAX | 0.147% | 6.9% | 124 |
| AT@2010-07-23 | AT | 0.138% | 6.5% | 82 |
| CRZO@2004-01-02 | CRZO | 0.137% | 6.5% | 473 |
| ICPT@2012-10-11 | ICPT | 0.136% | 6.4% | 310 |
| MIDD@2004-01-02 | MIDD | 0.128% | 6.0% | 270 |
| BXC@2004-12-14 | BXC | 0.122% | 5.7% | 77 |
| TAL@2005-10-12 |  | -0.120% | -5.7% | 445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00950 | 172.2% | -1.6366% | -7.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01660 | 87.7% | -1.4566% | -6.9% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01281 | 84.4% | 1.0803% | 5.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.01800 | 55.7% | 1.0024% | 4.7% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.01724 | 57.2% | -0.9865% | -4.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.01312 | 75.0% | 0.9835% | 4.6% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.02415 | -37.1% | -0.8952% | -4.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00295 | 281.1% | 0.8293% | 3.9% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.01533 | -53.5% | -0.8208% | -3.9% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.01387 | 47.6% | -0.6602% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.19 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **18,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
