# r2_ea71_runup_reversal_into_release__lb1

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 1, W(2), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.03 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -227% / 27% / 79% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.76 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.89% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.33 |
| residual Sharpe after momentum and reversal | -0.03 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.39 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 0.82 | 1.10 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.98 |
| Sharpe, gross, best-net half-life | -0.19 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.54 |
| best-net half-life | 20 | 20 |
| style R² | 0.21 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **-0.03** | 0.01 | 0.16 | 0.01 |
| unsmoothed (h0) | 0.03 | -0.03 | 0.01 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.23 | 0.02 | -0.04 | 0.02 | 0.07 | -0.31 | -0.21 | -0.10 | -0.23 | 0.15 | 0.17 | 0.08 | 0.13 | -0.14 | 0.21 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.03 | -7.46% | 7.64% | 60.6% |
| 2 | -0.84 | -0.05 | -3.91% | 3.54% | 28.1% |
| 5 | -0.90 | -0.01 | -2.57% | 2.39% | 19.0% |
| 10 | -0.83 | 0.02 | -2.00% | 1.88% | 14.9% |
| 20 | -0.73 | -0.19 | -1.38% | 0.83% | 6.6% |
| 40 | -0.86 | -0.41 | -1.55% | 0.61% | 4.9% |
| 60 | -0.93 | -0.51 | -1.66% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.03 | 0.04 | -0.04 | 0.08 | 0.17 | -0.03 | 0.00 | -0.08 | 0.09 | -0.03 | 0.06 | 0.16 | -0.12 | 0.04 | -0.02 | -0.09 | -0.07 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.12 | -0.27 | -1.35 | -0.27 | -1.35 | -1.14 | -1.93 |
| 2015 | 0.68 | 0.33 | -0.80 | 0.33 | -0.80 | -1.32 | -2.02 |
| 2016 | 0.13 | -1.06 | -2.15 | -1.06 | -2.15 | 0.34 | -0.45 |
| 2017 | 0.12 | 1.23 | 0.17 | 1.23 | 0.17 | -0.75 | -1.40 |
| 2018 | 0.37 | 2.07 | 0.80 | 2.07 | 0.80 | -0.36 | -1.11 |
| 2019 | -0.20 | -0.53 | -1.35 | -0.53 | -1.35 | -0.15 | -0.79 |
| 2020 | 0.04 | -0.41 | -1.60 | -0.41 | -1.60 | 0.80 | 0.40 |
| 2021 | -0.50 | -1.17 | -2.67 | -1.17 | -2.67 | -0.21 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -227% of the gross P&L (27% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.77% against 0.27%).
- Against the market: long side 0.22% a year (Sharpe 0.04), short side 0.07% (Sharpe 0.01; positive = its names lagged the market); long share 77%. Raw: long 3.97%, short -3.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 538% | 1.44% | 0.24 | 0.13 |
| mid | -92% | -0.25% | -0.06 | 0.12 |
| high | -346% | -0.93% | -0.23 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZAGG@2009-11-10 | ZAGG | 0.526% | 196.3% | 36 |
| AEG@2004-01-02 | AEG | -0.404% | -151.0% | 48 |
| DOMO@2018-06-29 | DOMO | 0.404% | 150.9% | 11 |
| KLIC@2004-01-02 | KLIC | 0.383% | 142.9% | 65 |
| COUP@2016-10-06 | COUP | -0.337% | -125.8% | 19 |
| AAVL@2014-07-31 | ADVM | -0.335% | -125.1% | 27 |
| YEXT@2017-04-13 | YEXT | -0.334% | -124.9% | 24 |
| NVEE@2013-09-30 | NVEE | 0.323% | 120.8% | 21 |
| GWRE@2012-01-25 | GWRE | -0.320% | -119.6% | 58 |
| IMMU@2004-01-02 | IMMU | 0.306% | 114.5% | 32 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.11723 | -32.3% | 3.7839% | 141.5% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.06805 | -54.4% | 3.7026% | 138.5% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | -0.10839 | -30.2% | 3.2720% | 122.4% |  |
| 2017-11-10 | IMMU@2004-01-02 | IMMU | 0.17391 | 18.8% | 3.2651% | 122.1% |  |
| 2017-11-14 | KLIC@2004-01-02 | KLIC | 0.15738 | 20.4% | 3.2088% | 120.0% |  |
| 2016-12-08 | CIEN@2004-01-02 | CIEN | 0.20814 | 15.1% | 3.1509% | 117.8% |  |
| 2020-09-03 | DOMO@2018-06-29 | DOMO | -0.18839 | -16.3% | 3.0672% | 114.7% |  |
| 2021-09-01 | AMBA@2012-10-10 | AMBA | -0.11015 | 27.4% | -3.0193% | -112.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.04843 | -54.0% | -2.6154% | -97.8% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | -0.08665 | 29.8% | -2.5860% | -96.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | -0.05 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **68,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
