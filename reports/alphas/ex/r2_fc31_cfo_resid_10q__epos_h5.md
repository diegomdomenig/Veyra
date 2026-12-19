# r2_fc31_cfo_resid_10q__epos_h5

__h5 where the release's EPS surprise was >= 0.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.23** |
| Sharpe, gross, unsmoothed | 1.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.24 / 1.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 24% / 13% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 2.85 |
| IC t-stat (Newey-West, 10 lags) | 6.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0166 / 4.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -3.46 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 21.7% |
| cost-model cost a year | 15.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 0.87% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.43.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.23 | 1.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.23 | 1.20 |
| residual Sharpe after momentum and reversal | 1.24 | 1.26 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.27 |
| rank IC x 100 | 0.38 | 0.40 |
| IC t-stat | 6.20 | 5.91 |
| P&L t-stat, gross, unsmoothed | 4.13 | 3.35 |
| Sharpe, gross, best-net half-life | 1.16 | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.25 |
| best-net half-life | 2 | 0 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.23 | **1.24** | 0.02 | -0.03 | 0.00 |
| unsmoothed (h0) | 1.23 | 1.24 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.03 | -0.01 | -0.01 | 0.01 | 0.05 | -0.08 | 0.01 | 0.03 | -0.06 | -0.02 | -0.05 | -0.05 | 0.07 | 0.02 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 1.23 | -0.18% | 4.63% | 36.8% |
| 2 | 0.18 | 1.16 | 0.51% | 2.73% | 21.7% |
| 5 | -0.11 | 0.93 | -0.21% | 1.78% | 14.2% |
| 10 | -0.54 | 0.43 | -0.90% | 1.40% | 11.1% |
| 20 | -0.02 | 0.59 | -0.03% | 0.62% | 4.9% |
| 40 | 0.07 | 0.55 | 0.10% | 0.44% | 3.5% |
| 60 | 0.09 | 0.54 | 0.14% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.23 | 0.23 | 0.15 | 0.15 | 0.02 | 0.13 | 0.05 | 0.16 | 0.16 | 0.11 | -0.01 | 0.07 | -0.03 | -0.01 | 0.01 | -0.02 | 0.01 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.05 | -1.80 | 0.05 | -1.80 | 0.39 | -0.74 |
| 2013 | 0.01 | 0.14 | -1.68 | 0.14 | -1.68 | 0.14 | -1.21 |
| 2014 | 0.28 | 0.53 | -1.38 | 0.53 | -1.38 | 0.68 | -0.77 |
| 2015 | 0.23 | 1.89 | 0.10 | 1.89 | 0.10 | 0.45 | -0.64 |
| 2016 | 0.71 | 3.76 | 2.16 | 3.76 | 2.16 | 2.91 | 1.71 |
| 2017 | 0.95 | 2.54 | 0.86 | 2.54 | 0.86 | 2.28 | 0.98 |
| 2018 | 0.63 | 2.42 | 0.69 | 2.42 | 0.69 | 1.42 | 0.31 |
| 2019 | 0.32 | 0.94 | -0.72 | 0.94 | -0.72 | 1.68 | 0.58 |
| 2020 | 0.25 | 0.85 | 0.32 | 0.85 | 0.32 | 1.70 | 1.17 |
| 2021 | 0.04 | 0.47 | -1.05 | 0.47 | -1.05 | -0.04 | -1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.23

- Top 1% of name-days: 27% of the gross P&L (24% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 4.71% against 4.56%).
- Against the market: long side 3.10% a year (Sharpe 1.06), short side 1.46% (Sharpe 0.47; positive = its names lagged the market); long share 68%. Raw: long 4.21%, short 0.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 2.42% | 0.96 | 0.12 |
| mid | 28% | 1.28% | 0.55 | 0.13 |
| high | 19% | 0.87% | 0.47 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LORL@2005-12-08 | LORL | 0.380% | 8.3% | 84 |
| FLXN@2014-02-12 | FLXN | 0.261% | 5.7% | 56 |
| ITEK@2015-02-18 | RCKT | -0.217% | -4.7% | 5 |
| DOMO@2018-06-29 | DOMO | 0.208% | 4.5% | 9 |
| TGT@2004-01-02 | TGT | -0.185% | -4.1% | 62 |
| AKBA@2014-03-20 | AKBA | -0.181% | -4.0% | 9 |
| CYTK@2004-04-29 | CYTK | -0.178% | -3.9% | 35 |
| SWKS@2004-01-02 | SWKS | 0.177% | 3.9% | 114 |
| BNFT@2013-09-18 | BNFT | 0.175% | 3.8% | 79 |
| SCMP@2007-08-02 | SCMP | 0.162% | 3.6% | 30 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.09210 | -32.2% | 2.9690% | 6.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.05679 | 46.8% | -2.6595% | -5.8% |  |
| 2020-03-18 | LORL@2005-12-08 | LORL | -0.09925 | -26.2% | 2.6003% | 5.7% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.08803 | -26.6% | 2.3412% | 5.1% |  |
| 2020-03-18 | STML@2013-01-29 | STML | 0.09931 | -19.6% | -1.9441% | -4.3% |  |
| 2020-12-14 | DOMO@2018-06-29 | DOMO | 0.09275 | 20.8% | 1.9324% | 4.2% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.08393 | -21.8% | 1.8302% | 4.0% |  |
| 2020-03-19 | STML@2013-01-29 | STML | 0.07788 | 22.9% | 1.7814% | 3.9% |  |
| 2020-03-16 | LORL@2005-12-08 | LORL | -0.11057 | -15.5% | 1.7149% | 3.8% |  |
| 2020-03-17 | PLAB@2004-01-02 | PLAB | 0.13336 | 12.3% | 1.6466% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.29 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **74,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
