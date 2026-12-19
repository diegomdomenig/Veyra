# r2_fc31_cfo_resid_10q__eneg_h5

__h5 where the release's EPS surprise was < 0.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.77** |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.80 / 1.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.79 / 1.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 23% / 10% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 3.18 |
| IC t-stat (Newey-West, 10 lags) | 5.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0271 / 6.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.47 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -3.63 |
| annual return, net of 5 bps | 2.29% |
| daily turnover | 21.2% |
| cost-model cost a year | 20.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.11% / 3.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.77 | 1.65 |
| residual Sharpe after momentum and reversal | 1.80 | 1.71 |
| Sharpe, gross, returns clipped at ±30% | 1.79 | 1.66 |
| rank IC x 100 | 0.42 | 0.46 |
| IC t-stat | 5.89 | 6.29 |
| P&L t-stat, gross, unsmoothed | 5.47 | 5.11 |
| Sharpe, gross, best-net half-life | 1.45 | 1.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.65 |
| best-net half-life | 2 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.77 | **1.80** | 0.02 | -0.04 | 0.00 |
| unsmoothed (h0) | 1.77 | 1.80 | 0.02 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.02 | -0.01 | -0.01 | -0.07 | 0.02 | -0.01 | -0.00 | 0.05 | -0.02 | -0.02 | 0.01 | -0.02 | -0.00 | 0.01 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.61 | 1.77 | 2.29% | 4.29% | 34.1% |
| 2 | 0.65 | 1.45 | 2.29% | 2.67% | 21.2% |
| 5 | 0.04 | 0.81 | 0.10% | 1.77% | 14.0% |
| 10 | -0.13 | 0.58 | -0.31% | 1.42% | 11.3% |
| 20 | -0.04 | 0.48 | -0.07% | 0.63% | 5.0% |
| 40 | 0.03 | 0.47 | 0.06% | 0.45% | 3.6% |
| 60 | 0.05 | 0.47 | 0.09% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.27 | 0.22 | 0.11 | 0.13 | 0.15 | 0.09 | 0.08 | -0.03 | -0.01 | 0.03 | -0.05 | 0.00 | 0.10 | -0.06 | -0.01 | 0.12 | 0.11 | 0.04 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.31 | 0.08 | 1.31 | 0.08 | 1.43 | 0.60 |
| 2013 | 0.83 | 4.25 | 2.53 | 4.25 | 2.53 | 2.34 | 1.11 |
| 2014 | 0.40 | 1.32 | 0.12 | 1.32 | 0.12 | 1.46 | 0.62 |
| 2015 | 0.55 | 3.08 | 1.70 | 3.08 | 1.70 | 3.14 | 2.29 |
| 2016 | 0.52 | 3.62 | 2.14 | 3.62 | 2.14 | 4.25 | 3.28 |
| 2017 | 0.60 | 1.93 | 0.58 | 1.93 | 0.58 | 0.24 | -0.66 |
| 2018 | 0.48 | 1.28 | 0.15 | 1.28 | 0.15 | 0.84 | 0.19 |
| 2019 | -0.02 | 0.06 | -1.11 | 0.06 | -1.11 | -0.86 | -1.82 |
| 2020 | 0.00 | 1.99 | 1.12 | 1.99 | 1.12 | 1.31 | 0.69 |
| 2021 | 0.35 | 0.79 | -0.09 | 0.79 | -0.09 | 1.15 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.77

- Top 1% of name-days: 54% of the gross P&L (23% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.79 (return a year 6.72% against 6.68%).
- Against the market: long side 3.63% a year (Sharpe 1.15), short side 3.06% (Sharpe 0.91; positive = its names lagged the market); long share 54%. Raw: long 4.50%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 4.13% | 1.56 | 0.12 |
| mid | 9% | 0.59% | 0.23 | 0.12 |
| high | 29% | 1.97% | 0.82 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZIXI@2004-01-02 | ZIXI | 0.497% | 7.4% | 10 |
| JWN@2004-01-02 | JWN | 0.261% | 3.9% | 57 |
| CAP@2007-05-16 | CAI | -0.245% | -3.7% | 30 |
| WGOV@2004-01-02 | WWD | -0.241% | -3.6% | 53 |
| REVG@2017-01-27 | REVG | -0.215% | -3.2% | 15 |
| DDS@2004-01-02 | DDS | 0.212% | 3.2% | 44 |
| KRO@2004-01-02 | KRO | 0.200% | 3.0% | 69 |
| KRYS@2017-09-20 | KRYS | -0.192% | -2.9% | 35 |
| HQY@2014-07-31 | HQY | 0.189% | 2.8% | 22 |
| OKTA@2017-04-07 | OKTA | 0.186% | 2.8% | 32 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | AXSM@2015-11-19 | AXSM | 0.07847 | -29.9% | -2.3450% | -3.5% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.09846 | 21.4% | -2.1073% | -3.2% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.06903 | 28.7% | 1.9800% | 3.0% |  |
| 2020-03-12 | ZIXI@2004-01-02 | ZIXI | -0.10399 | -18.5% | 1.9269% | 2.9% |  |
| 2020-03-11 | ZIXI@2004-01-02 | ZIXI | -0.13776 | -13.3% | 1.8341% | 2.7% |  |
| 2020-03-19 | AAVL@2014-07-31 | ADVM | -0.13726 | 13.3% | -1.8279% | -2.7% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.08615 | -20.7% | 1.7824% | 2.7% |  |
| 2020-03-17 | KRO@2004-01-02 | KRO | 0.10238 | 17.1% | 1.7492% | 2.6% |  |
| 2020-03-12 | KRYS@2017-09-20 | KRYS | 0.07348 | -22.9% | -1.6811% | -2.5% |  |
| 2020-03-12 | CAP@2007-05-16 | CAI | 0.09176 | -17.1% | -1.5676% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.37 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **75,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
