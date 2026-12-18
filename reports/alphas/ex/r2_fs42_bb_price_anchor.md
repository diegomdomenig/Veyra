# r2_fs42_bb_price_anchor

ln(anchor / close of t-1) x min(1, (buyback_ttm / mcap) / 2%); anchor = dollar-weighted mean repurchase price (buyback_q / buyback_shares_q, split-adjusted, valid within [0.8 x low, 1.2 x high] of the quarter's closes) over the last 2 quarters, the newest ended within 130 days; names without a valid anchor at 0.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 13% / 31% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / -0.57% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.35 |
| residual Sharpe after momentum and reversal | 0.31 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.35 |
| rank IC x 100 | -0.05 | -0.08 |
| IC t-stat | -0.81 | -1.23 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.16 |
| Sharpe, gross, best-net half-life | 0.28 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.08 |
| best-net half-life | 2 | 2 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.36 | **0.31** | -0.39 | 0.37 | 0.38 |
| unsmoothed (h0) | 0.36 | 0.31 | -0.39 | 0.37 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.06 | -0.11 | 0.07 | 0.13 | -0.49 | -0.28 | -0.16 | -0.20 | 0.22 | 0.27 | 0.24 | 0.23 | -0.12 | 0.41 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.36 | -0.63% | 1.69% | 13.4% |
| 2 | -0.04 | 0.28 | -0.13% | 0.87% | 6.9% |
| 5 | -0.07 | 0.20 | -0.22% | 0.65% | 5.2% |
| 10 | -0.15 | 0.09 | -0.48% | 0.53% | 4.2% |
| 20 | -0.23 | -0.02 | -0.74% | 0.44% | 3.5% |
| 40 | -0.27 | -0.08 | -0.86% | 0.37% | 3.0% |
| 60 | -0.31 | -0.12 | -0.96% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.07 | -0.08 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.11 | -0.11 | -0.11 | -0.11 | -0.09 | -0.11 | -0.09 | -0.09 | -0.08 | -0.10 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 1.67 | 0.92 | 1.67 | 0.92 | 1.89 | 1.46 |
| 2013 | -0.14 | -0.30 | -1.13 | -0.30 | -1.13 | -0.58 | -1.07 |
| 2014 | 0.11 | -0.39 | -1.18 | -0.39 | -1.18 | -0.59 | -1.06 |
| 2015 | -0.35 | -0.86 | -1.41 | -0.86 | -1.41 | -1.10 | -1.42 |
| 2016 | -0.05 | -0.16 | -0.88 | -0.16 | -0.88 | -0.29 | -0.70 |
| 2017 | -0.04 | -0.03 | -0.72 | -0.03 | -0.72 | 0.02 | -0.39 |
| 2018 | -0.30 | -1.07 | -1.61 | -1.07 | -1.61 | -1.14 | -1.45 |
| 2019 | 0.15 | 1.52 | 0.89 | 1.52 | 0.89 | 1.62 | 1.26 |
| 2020 | 0.12 | 1.39 | 1.09 | 1.39 | 1.09 | 1.32 | 1.13 |
| 2021 | -0.03 | 0.56 | 0.03 | 0.56 | 0.03 | 0.52 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.36

- Top 1% of name-days: 78% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.31% against 1.32%).
- Against the market: long side 1.76% a year (Sharpe 0.63), short side -0.46% (Sharpe -0.16; positive = its names lagged the market); long share 136%. Raw: long 9.65%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.45% | -0.31 | 0.21 |
| mid | 30% | 0.40% | 0.22 | 0.31 |
| high | 103% | 1.36% | 0.49 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.239% | 18.2% | 1940 |
| QDEL@2004-01-02 | QDEL | 0.151% | 11.5% | 670 |
| VRTS@2009-01-02 | VRTS | -0.141% | -10.7% | 1526 |
| QCOM@2004-01-02 | QCOM | 0.138% | 10.5% | 1493 |
| EBAY@2004-01-02 | EBAY | 0.131% | 10.0% | 1365 |
| VSI@2009-10-28 | VSI | -0.120% | -9.2% | 400 |
| KMRT@2004-01-02 | SHLD | 0.115% | 8.8% | 104 |
| GTLS@2006-07-26 | GTLS | -0.112% | -8.5% | 74 |
| CFR@2004-01-02 | CFR | 0.105% | 8.0% | 1405 |
| HTI@2004-11-01 | HALO | -0.100% | -7.6% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01333 | 51.9% | 0.6914% | 5.3% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02555 | -24.3% | -0.6218% | -4.7% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01263 | 46.9% | -0.5921% | -4.5% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01533 | -35.2% | -0.5391% | -4.1% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01465 | 35.8% | 0.5244% | 4.0% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.01776 | 27.0% | 0.4798% | 3.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00848 | 55.7% | 0.4719% | 3.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00748 | 59.8% | 0.4472% | 3.4% |  |
| 2017-11-21 | SIG@2004-11-16 | SIG | -0.01389 | -30.4% | 0.4222% | 3.2% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | 0.01791 | 23.2% | 0.4163% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.07 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **56,044**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
