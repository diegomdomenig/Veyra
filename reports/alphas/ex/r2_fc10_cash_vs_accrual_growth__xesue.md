# r2_fc10_cash_vs_accrual_growth__xesue

The rank of the main score minus its cross-sectional fit on the rank of the EPS SUE (held 60 sessions from the release).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 6.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.75 |
| residual Sharpe after momentum and reversal | 0.75 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.87 |
| rank IC x 100 | 0.44 | 0.44 |
| IC t-stat | 6.87 | 6.69 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.41 |
| Sharpe, gross, best-net half-life | 0.55 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.14 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.75** | 0.07 | 0.01 | 0.08 |
| unsmoothed (h0) | 0.84 | 0.75 | 0.07 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.01 | -0.01 | 0.00 | -0.13 | 0.30 | -0.03 | 0.05 | 0.07 | -0.06 | -0.08 | -0.02 | -0.06 | 0.15 | 0.14 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.84 | -0.28% | 1.06% | 8.4% |
| 2 | -0.31 | 0.55 | -0.36% | 0.77% | 6.1% |
| 5 | -0.23 | 0.51 | -0.28% | 0.64% | 5.1% |
| 10 | -0.20 | 0.41 | -0.24% | 0.48% | 3.8% |
| 20 | -0.05 | 0.50 | -0.06% | 0.43% | 3.4% |
| 40 | 0.05 | 0.55 | 0.06% | 0.39% | 3.1% |
| 60 | 0.03 | 0.50 | 0.04% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.33 | 0.28 | 0.27 | 0.27 | 0.27 | 0.25 | 0.26 | 0.27 | 0.27 | 0.27 | 0.24 | 0.26 | 0.26 | 0.25 | 0.27 | 0.26 | 0.25 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.59 | 0.66 | 1.59 | 0.66 | 2.59 | 2.06 |
| 2013 | 0.26 | 0.29 | -1.16 | 0.29 | -1.16 | 0.62 | -0.05 |
| 2014 | 0.44 | 1.29 | 0.02 | 1.29 | 0.02 | 0.15 | -0.48 |
| 2015 | 0.53 | 1.69 | 0.35 | 1.69 | 0.35 | 0.80 | 0.18 |
| 2016 | 0.69 | 2.00 | 0.81 | 2.00 | 0.81 | 0.74 | 0.15 |
| 2017 | 0.55 | 1.16 | -0.08 | 1.16 | -0.08 | 1.07 | 0.59 |
| 2018 | 0.66 | 2.50 | 1.24 | 2.50 | 1.24 | 1.88 | 1.33 |
| 2019 | 0.05 | -0.12 | -1.47 | -0.12 | -1.47 | -0.53 | -1.08 |
| 2020 | -0.13 | -1.96 | -2.67 | -1.96 | -2.67 | -2.58 | -2.95 |
| 2021 | 0.68 | 2.12 | 1.11 | 2.12 | 1.11 | 2.59 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -30% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.13% against 1.02%).
- Against the market: long side 0.73% a year (Sharpe 0.72), short side 0.28% (Sharpe 0.29; positive = its names lagged the market); long share 72%. Raw: long 8.60%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.40% | 0.60 | 0.30 |
| mid | 18% | 0.19% | 0.26 | 0.32 |
| high | 42% | 0.43% | 0.55 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -5.9% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.051% | 5.0% | 878 |
| EBAY@2004-01-02 | EBAY | -0.036% | -3.5% | 2344 |
| FLGT@2016-09-29 | FLGT | -0.036% | -3.5% | 403 |
| CD@2004-01-02 | CAR | -0.035% | -3.4% | 2172 |
| TSRO@2012-06-28 |  | -0.035% | -3.4% | 1026 |
| ANR@2005-02-15 | ANR | 0.032% | 3.1% | 503 |
| CONN@2004-01-02 | CONN | 0.031% | 3.1% | 1466 |
| PRTA@2012-12-21 | PRTA | -0.030% | -2.9% | 1519 |
| CLF@2004-01-02 | CLF | -0.029% | -2.8% | 1978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | 0.01457 | 18.5% | 0.2701% | 2.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00254 | 103.9% | -0.2636% | -2.6% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00363 | -49.1% | -0.1784% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1608% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1555% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1476% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00085 | 168.1% | 0.1423% | 1.4% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01496 | 9.3% | 0.1387% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00089 | 151.2% | 0.1340% | 1.3% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00296 | -42.8% | 0.1267% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.43 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **48,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
