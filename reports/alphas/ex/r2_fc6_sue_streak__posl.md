# r2_fc6_sue_streak__posl

Diagnostic: the main score among positive surprises only (names outside at 0): do longer positive runs beat shorter ones?.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -191% / 11% / -39% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 5.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 6.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.19 |
| residual Sharpe after momentum and reversal | 0.19 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.25 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 5.89 | 5.81 |
| P&L t-stat, gross, unsmoothed | 1.20 | 0.59 |
| Sharpe, gross, best-net half-life | 0.23 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.41 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.19** | 0.17 | 0.00 | 0.26 |
| unsmoothed (h0) | 0.36 | 0.19 | 0.17 | 0.00 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.02 | 0.05 | -0.05 | -0.03 | 0.44 | -0.00 | 0.24 | 0.15 | -0.20 | -0.20 | -0.00 | -0.13 | 0.23 | 0.27 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.36 | -0.66% | 0.96% | 7.7% |
| 2 | -0.38 | 0.23 | -0.58% | 0.67% | 5.3% |
| 5 | -0.41 | 0.12 | -0.61% | 0.54% | 4.3% |
| 10 | -0.44 | 0.03 | -0.66% | 0.46% | 3.6% |
| 20 | -0.46 | -0.03 | -0.68% | 0.39% | 3.1% |
| 40 | -0.44 | -0.04 | -0.64% | 0.33% | 2.6% |
| 60 | -0.41 | -0.03 | -0.60% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.30 | 0.29 | 0.26 | 0.26 | 0.28 | 0.27 | 0.27 | 0.24 | 0.23 | 0.23 | 0.24 | 0.22 | 0.22 | 0.22 | 0.20 | 0.21 | 0.22 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.57 | -1.52 | -0.57 | -1.52 | -0.67 | -1.36 |
| 2013 | -0.06 | -2.59 | -3.71 | -2.59 | -3.71 | -3.05 | -3.98 |
| 2014 | 0.23 | 0.67 | -0.38 | 0.67 | -0.38 | 0.76 | -0.07 |
| 2015 | 0.53 | 1.81 | 0.86 | 1.81 | 0.86 | 1.86 | 1.13 |
| 2016 | 0.24 | 0.38 | -0.56 | 0.38 | -0.56 | 0.18 | -0.56 |
| 2017 | 0.58 | 2.02 | 1.06 | 2.02 | 1.06 | 1.77 | 1.05 |
| 2018 | 0.47 | 1.31 | 0.40 | 1.31 | 0.40 | 0.90 | 0.21 |
| 2019 | 0.11 | -0.58 | -1.43 | -0.58 | -1.43 | -0.79 | -1.45 |
| 2020 | 0.07 | -0.83 | -1.31 | -0.83 | -1.31 | -0.88 | -1.26 |
| 2021 | 0.86 | 2.27 | 1.62 | 2.27 | 1.62 | 2.12 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: -191% of the gross P&L (11% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.67% against 0.56%).
- Against the market: long side 1.28% a year (Sharpe 0.70), short side -0.72% (Sharpe -0.55; positive = its names lagged the market); long share 230%. Raw: long 9.15%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.41% | 0.45 | 0.29 |
| mid | 32% | 0.18% | 0.19 | 0.34 |
| high | -5% | -0.03% | -0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.085% | -15.3% | 890 |
| MGNX@2013-10-10 | MGNX | -0.056% | -10.0% | 577 |
| PAYC@2014-04-15 | PAYC | 0.054% | 9.7% | 1408 |
| CODX@2017-07-12 | CODX | -0.051% | -9.1% | 305 |
| DOCU@2018-04-27 | DOCU | -0.048% | -8.6% | 437 |
| MKTX@2004-11-05 | MKTX | 0.044% | 7.9% | 1968 |
| IDXX@2004-01-02 | IDXX | 0.044% | 7.8% | 2024 |
| SPWRA@2008-09-30 | SPWR | -0.042% | -7.6% | 971 |
| ITMN@2004-01-02 |  | -0.042% | -7.5% | 327 |
| EEFT@2004-01-02 | EEFT | -0.038% | -6.9% | 1261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00210 | 230.9% | -0.4860% | -8.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00196 | 170.8% | -0.3349% | -6.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00159 | 134.8% | -0.2143% | -3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00146 | 145.0% | -0.2121% | -3.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00218 | 92.5% | 0.2019% | 3.6% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00248 | 69.2% | 0.1715% | 3.1% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00257 | 65.2% | -0.1673% | -3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 130.4% | -0.1546% | -2.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00160 | 92.7% | -0.1479% | -2.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00179 | 81.4% | -0.1458% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.22 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **47,952**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
