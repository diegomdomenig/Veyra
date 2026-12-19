# r2_ps33_clv_resid__top

Main within the more liquid half.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.21 / 1.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.29 / 1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 12% / 2% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.98 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 8.9% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 0.80 |
| residual Sharpe after momentum and reversal | 1.21 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 0.79 |
| rank IC x 100 | -0.05 | -0.13 |
| IC t-stat | -1.02 | -1.91 |
| P&L t-stat, gross, unsmoothed | 3.67 | 2.45 |
| Sharpe, gross, best-net half-life | -0.09 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.21** | -0.06 | 0.08 | 0.07 |
| unsmoothed (h0) | 1.26 | 1.21 | -0.06 | 0.08 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.07 | -0.06 | -0.10 | 0.05 | 0.12 | -0.60 | -0.04 | -0.41 | -0.14 | 0.31 | 0.27 | 0.19 | 0.22 | -0.25 | 0.48 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.98 | 1.26 | -8.81% | 10.42% | 82.7% |
| 2 | -2.45 | 1.25 | -3.89% | 5.62% | 44.6% |
| 5 | -1.40 | 0.93 | -2.42% | 3.78% | 30.0% |
| 10 | -0.99 | 0.55 | -1.90% | 2.71% | 21.5% |
| 20 | -0.82 | 0.18 | -1.77% | 1.91% | 15.2% |
| 40 | -0.66 | -0.01 | -1.61% | 1.35% | 10.7% |
| 60 | -0.60 | -0.09 | -1.59% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.02 | -0.06 | -0.07 | -0.10 | -0.05 | -0.07 | -0.11 | -0.11 | -0.13 | -0.15 | -0.19 | -0.13 | -0.05 | -0.05 | -0.09 | -0.10 | -0.14 | -0.16 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 2.34 | -4.94 | 2.34 | -4.94 | 0.21 | -0.38 |
| 2013 | 0.05 | 2.21 | -6.97 | 2.21 | -6.97 | 2.03 | 1.20 |
| 2014 | 0.06 | 1.67 | -7.54 | 1.67 | -7.54 | 0.35 | -0.42 |
| 2015 | -0.17 | -1.49 | -9.08 | -1.49 | -9.08 | -0.85 | -1.37 |
| 2016 | -0.36 | 0.06 | -7.55 | 0.06 | -7.55 | 0.74 | 0.05 |
| 2017 | -0.09 | 2.48 | -7.04 | 2.48 | -7.04 | -1.41 | -2.15 |
| 2018 | 0.02 | 1.07 | -7.55 | 1.07 | -7.55 | -1.39 | -1.97 |
| 2019 | 0.03 | 0.56 | -7.95 | 0.56 | -7.95 | -0.11 | -0.69 |
| 2020 | 0.16 | 1.84 | -3.08 | 1.84 | -3.08 | -1.02 | -1.38 |
| 2021 | -0.28 | 2.00 | -3.56 | 2.00 | -3.56 | 1.12 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 1.84% against 1.85%).
- Against the market: long side 0.63% a year (Sharpe 0.34), short side 1.22% (Sharpe 0.62; positive = its names lagged the market); long share 34%. Raw: long 8.51%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 25% | 0.46% | 0.52 | 0.34 |
| high | 75% | 1.40% | 1.17 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.093% | 5.0% | 2249 |
| AVII@2004-01-02 | SRPT | -0.080% | -4.3% | 2224 |
| ERI@2014-09-22 | CZR | 0.050% | 2.7% | 877 |
| SI@2019-11-07 | SI | 0.049% | 2.7% | 231 |
| NVAX@2004-01-02 | NVAX | 0.043% | 2.3% | 905 |
| CAVM@2007-05-02 |  | 0.041% | 2.2% | 1563 |
| CRUS@2004-01-02 | CRUS | -0.038% | -2.0% | 2214 |
| SRCL@2004-01-02 | SRCL | -0.038% | -2.0% | 2148 |
| MU@2004-01-02 | MU | -0.038% | -2.0% | 2517 |
| NBL@2004-01-02 |  | -0.038% | -2.0% | 2205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00244 | 199.7% | -0.4875% | -2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00303 | 92.7% | 0.2807% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00167 | 134.8% | 0.2250% | 1.2% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00271 | 77.5% | -0.2102% | -1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00218 | -92.8% | -0.2025% | -1.1% | yes |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00253 | 73.9% | 0.1869% | 1.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00265 | 61.9% | 0.1642% | 0.9% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00384 | -42.1% | 0.1616% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00157 | 99.8% | 0.1571% | 0.8% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00217 | 66.3% | -0.1436% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.06 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **80,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
