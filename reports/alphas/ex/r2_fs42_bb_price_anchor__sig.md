# r2_fs42_bb_price_anchor__sig

ln(anchor / close of t-1) / (63-session volatility of t-1 x sqrt(63)) x intensity: the gap in units of the stock's quarterly volatility.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 39% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 6.9% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / -0.54% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.40 | 0.39 |
| residual Sharpe after momentum and reversal | 0.33 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.39 |
| rank IC x 100 | -0.07 | -0.12 |
| IC t-stat | -1.24 | -1.74 |
| P&L t-stat, gross, unsmoothed | 1.18 | 1.22 |
| Sharpe, gross, best-net half-life | 0.32 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.33** | -0.36 | 0.37 | 0.38 |
| unsmoothed (h0) | 0.40 | 0.33 | -0.36 | 0.37 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.06 | -0.10 | 0.06 | 0.14 | -0.47 | -0.30 | -0.15 | -0.20 | 0.21 | 0.26 | 0.24 | 0.21 | -0.11 | 0.40 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.40 | -0.56% | 1.70% | 13.5% |
| 2 | -0.01 | 0.32 | -0.04% | 0.87% | 6.9% |
| 5 | -0.03 | 0.25 | -0.09% | 0.64% | 5.1% |
| 10 | -0.10 | 0.15 | -0.31% | 0.52% | 4.2% |
| 20 | -0.19 | 0.04 | -0.57% | 0.43% | 3.4% |
| 40 | -0.24 | -0.04 | -0.73% | 0.37% | 2.9% |
| 60 | -0.29 | -0.09 | -0.84% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | -0.07 | -0.10 | -0.11 | -0.12 | -0.14 | -0.15 | -0.15 | -0.13 | -0.10 | -0.13 | -0.13 | -0.11 | -0.10 | -0.11 | -0.12 | -0.09 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 2.03 | 1.23 | 2.03 | 1.23 | 2.16 | 1.71 |
| 2013 | -0.19 | -0.39 | -1.28 | -0.39 | -1.28 | -0.62 | -1.13 |
| 2014 | 0.03 | -0.17 | -1.01 | -0.17 | -1.01 | -0.40 | -0.89 |
| 2015 | -0.34 | -0.86 | -1.46 | -0.86 | -1.46 | -1.06 | -1.41 |
| 2016 | 0.00 | -0.01 | -0.77 | -0.01 | -0.77 | -0.16 | -0.60 |
| 2017 | -0.10 | 0.10 | -0.64 | 0.10 | -0.64 | 0.08 | -0.36 |
| 2018 | -0.34 | -1.17 | -1.74 | -1.17 | -1.74 | -1.18 | -1.51 |
| 2019 | 0.06 | 1.53 | 0.87 | 1.53 | 0.87 | 1.63 | 1.26 |
| 2020 | 0.06 | 1.38 | 1.07 | 1.38 | 1.07 | 1.32 | 1.12 |
| 2021 | -0.04 | 0.42 | -0.12 | 0.42 | -0.12 | 0.39 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.36% against 1.40%).
- Against the market: long side 1.82% a year (Sharpe 0.66), short side -0.44% (Sharpe -0.15; positive = its names lagged the market); long share 132%. Raw: long 9.71%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.34% | -0.25 | 0.21 |
| mid | 28% | 0.40% | 0.23 | 0.31 |
| high | 96% | 1.33% | 0.48 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.216% | 15.5% | 1940 |
| QCOM@2004-01-02 | QCOM | 0.136% | 9.8% | 1493 |
| VRTS@2009-01-02 | VRTS | -0.134% | -9.6% | 1526 |
| EBAY@2004-01-02 | EBAY | 0.132% | 9.4% | 1365 |
| GTLS@2006-07-26 | GTLS | -0.097% | -6.9% | 74 |
| HII@2011-03-31 | HII | 0.097% | 6.9% | 1691 |
| CFR@2004-01-02 | CFR | 0.096% | 6.9% | 1405 |
| CERN@2004-01-02 | CERN | 0.096% | 6.9% | 1120 |
| HTI@2004-11-01 | HALO | -0.095% | -6.8% | 401 |
| PLAY@2014-10-10 | PLAY | 0.094% | 6.8% | 728 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01329 | 51.9% | 0.6895% | 4.9% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02323 | -24.3% | -0.5654% | -4.1% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01061 | 46.9% | -0.4974% | -3.6% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01257 | 35.8% | 0.4501% | 3.2% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.01244 | 33.9% | 0.4221% | 3.0% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.01657 | 25.2% | 0.4179% | 3.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00737 | 55.7% | 0.4103% | 2.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00780 | -51.4% | -0.4010% | -2.9% |  |
| 2021-02-09 | SYMC@2004-01-02 | NLOK | -0.05513 | 7.2% | -0.3955% | -2.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00659 | 59.8% | 0.3943% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.08 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **20,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
