# r2_fc6_sue_streak__frac12_vs

__frac12 sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.03** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 2.56 |
| IC t-stat (Newey-West, 10 lags) | 7.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0070 / 7.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.23% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.55 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 1.03 | 0.51 |
| residual Sharpe after momentum and reversal | 0.91 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.64 |
| rank IC x 100 | 0.64 | 0.83 |
| IC t-stat | 7.53 | 7.14 |
| P&L t-stat, gross, unsmoothed | 3.28 | 1.60 |
| Sharpe, gross, best-net half-life | 0.97 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.03 | **0.91** | 0.09 | 0.02 | 0.13 |
| unsmoothed (h0) | 1.03 | 0.91 | 0.09 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | -0.11 | 0.12 | -0.06 | -0.06 | 0.24 | -0.02 | 0.33 | 0.06 | -0.14 | -0.20 | 0.13 | -0.11 | 0.13 | 0.24 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.03 | 0.08% | 0.91% | 7.2% |
| 2 | 0.10 | 0.76 | 0.12% | 0.54% | 4.3% |
| 5 | 0.23 | 0.78 | 0.27% | 0.41% | 3.3% |
| 10 | 0.37 | 0.87 | 0.44% | 0.33% | 2.7% |
| 20 | 0.41 | 0.90 | 0.48% | 0.32% | 2.5% |
| 40 | 0.45 | 0.93 | 0.51% | 0.31% | 2.5% |
| 60 | 0.48 | 0.97 | 0.55% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.62 | 0.60 | 0.57 | 0.56 | 0.55 | 0.56 | 0.55 | 0.55 | 0.54 | 0.54 | 0.55 | 0.55 | 0.54 | 0.54 | 0.52 | 0.52 | 0.51 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 1.31 | 0.31 | 1.31 | 0.31 | 0.52 | 0.05 |
| 2013 | 0.55 | 0.63 | -0.75 | 0.63 | -0.75 | 1.76 | 1.08 |
| 2014 | 0.29 | -0.25 | -1.57 | -0.25 | -1.57 | 0.49 | -0.07 |
| 2015 | 0.96 | 2.57 | 1.40 | 2.57 | 1.40 | 1.89 | 1.31 |
| 2016 | 0.32 | 0.24 | -0.76 | 0.24 | -0.76 | -0.36 | -0.89 |
| 2017 | 1.15 | 2.64 | 1.43 | 2.64 | 1.43 | 2.12 | 1.58 |
| 2018 | 0.55 | 1.19 | 0.14 | 1.19 | 0.14 | 1.04 | 0.57 |
| 2019 | 0.54 | 1.15 | 0.10 | 1.15 | 0.10 | 0.96 | 0.48 |
| 2020 | 0.04 | -0.38 | -1.04 | -0.38 | -1.04 | 0.16 | -0.25 |
| 2021 | 1.01 | 2.28 | 1.49 | 2.28 | 1.49 | 1.88 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.03

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.32% against 1.24%).
- Against the market: long side 0.94% a year (Sharpe 0.58), short side 0.29% (Sharpe 0.20; positive = its names lagged the market); long share 77%. Raw: long 8.81%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.30% | 0.48 | 0.27 |
| mid | 43% | 0.53% | 0.77 | 0.31 |
| high | 33% | 0.40% | 0.53 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.050% | -4.1% | 2378 |
| MTD@2004-01-02 | MTD | 0.038% | 3.1% | 2232 |
| TMO@2004-01-02 | TMO | 0.037% | 3.0% | 2381 |
| POOL@2004-01-02 | POOL | 0.037% | 3.0% | 2134 |
| NOC@2004-01-02 | NOC | 0.036% | 3.0% | 2388 |
| GME@2004-01-02 | GME | -0.036% | -2.9% | 1858 |
| BIIB@2004-01-02 | BIIB | 0.036% | 2.9% | 2390 |
| PAYX@2004-01-02 | PAYX | 0.034% | 2.7% | 2354 |
| IEX@2004-01-02 | IEX | 0.034% | 2.7% | 2236 |
| DPZ@2004-07-13 | DPZ | 0.033% | 2.7% | 1934 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00741 | 18.8% | -0.1393% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1391% | -1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1301% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00085 | 120.1% | -0.1020% | -0.8% |  |
| 2012-02-28 | APOL@2004-01-02 | APOL | -0.00565 | -16.3% | 0.0920% | 0.7% |  |
| 2012-01-10 | BWA@2004-01-02 | BWA | 0.00748 | 12.3% | 0.0917% | 0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00089 | 101.1% | 0.0902% | 0.7% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.00456 | -19.7% | 0.0900% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00066 | 134.8% | -0.0886% | -0.7% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00150 | 58.5% | 0.0879% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.70 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **47,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
