# r2_sh3_svr_band_decomposition__fast_own

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band divided by the stock's own 126-session sd of daily q* (a surprise in the stock's own units, not dominated by noisy ratios).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.19 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -2.04 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.12 | 1.02 |
| residual Sharpe after momentum and reversal | 1.03 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 1.15 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.56 | 0.80 |
| P&L t-stat, gross, unsmoothed | 3.24 | 3.04 |
| Sharpe, gross, best-net half-life | 0.48 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **1.03** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.12 | 1.03 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | -0.07 | 0.03 | 0.00 | 0.00 | 0.01 | -0.16 | -0.04 | 0.17 | -0.03 | -0.03 | 0.00 | 0.01 | 0.04 | 0.10 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.19 | 1.12 | -5.47% | 6.39% | 50.7% |
| 2 | -2.88 | 0.46 | -3.14% | 3.40% | 27.0% |
| 5 | -2.15 | 0.32 | -2.40% | 2.51% | 19.9% |
| 10 | -1.61 | 0.36 | -1.88% | 2.05% | 16.2% |
| 20 | -1.15 | 0.41 | -1.46% | 1.72% | 13.7% |
| 40 | -0.75 | 0.46 | -1.09% | 1.51% | 12.0% |
| 60 | -0.53 | 0.48 | -0.87% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.03 | -0.12 | -0.14 | -0.11 | -0.07 | -0.08 | -0.11 | -0.07 | -0.04 | -0.01 | -0.03 | -0.01 | -0.01 | -0.01 | -0.04 | -0.05 | -0.06 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.80 | -5.75 | 1.80 | -5.75 | 1.19 | 0.11 |
| 2013 | 0.12 | 1.53 | -6.78 | 1.53 | -6.78 | 1.10 | -0.33 |
| 2014 | 0.35 | 2.48 | -4.16 | 2.48 | -4.16 | 0.94 | 0.05 |
| 2015 | 0.46 | 2.38 | -4.70 | 2.38 | -4.70 | -0.30 | -1.59 |
| 2016 | -0.02 | 2.02 | -4.46 | 2.02 | -4.46 | 0.03 | -1.31 |
| 2017 | 0.32 | 2.62 | -5.41 | 2.62 | -5.41 | 0.17 | -1.13 |
| 2018 | -0.32 | -0.18 | -6.72 | -0.18 | -6.72 | 0.20 | -0.96 |
| 2019 | -0.22 | -0.52 | -6.97 | -0.52 | -6.97 | 0.10 | -0.92 |
| 2020 | -0.13 | 0.33 | -3.85 | 0.33 | -3.85 | 0.19 | -0.53 |
| 2021 | -0.26 | 0.04 | -5.29 | 0.04 | -5.29 | 0.99 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 1.27% against 1.18%).
- Against the market: long side 0.88% a year (Sharpe 1.47), short side 0.28% (Sharpe 0.47; positive = its names lagged the market); long share 76%. Raw: long 8.76%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.03% | 0.05 | 0.33 |
| mid | 44% | 0.51% | 0.74 | 0.34 |
| high | 53% | 0.63% | 1.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.039% | -3.3% | 1742 |
| HP@2004-01-02 | HP | 0.034% | 2.9% | 2517 |
| TCK@2006-06-29 | TECK | 0.032% | 2.7% | 2434 |
| SNTA@2007-02-06 | MDGL | -0.032% | -2.7% | 1319 |
| KPTI@2013-11-06 | KPTI | -0.031% | -2.7% | 1699 |
| LXU@2004-01-02 | LXU | -0.031% | -2.6% | 1592 |
| TLRY@2018-07-19 | TLRY | -0.029% | -2.4% | 588 |
| GME@2004-01-02 | GME | 0.028% | 2.4% | 2285 |
| YELL@2004-01-02 | YRCW | -0.027% | -2.3% | 1386 |
| STRP@2013-08-01 |  | -0.026% | -2.2% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2162% | -1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1788% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00115 | 151.2% | -0.1742% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00106 | 145.0% | -0.1531% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00109 | 140.1% | 0.1528% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1281% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1269% | -1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00038 | 295.4% | 0.1121% | 1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00100 | 106.0% | -0.1063% | -0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00104 | 101.1% | 0.1050% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.13 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **24,516**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
