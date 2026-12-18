# r2_ea71_runup_reversal_into_release__lb1_1530_plain_vs

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, no JR weight; ranked, inverse-volatility sized.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 27% / 19% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0123 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -3.22 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 23.9% |
| cost-model cost a year | 12.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.70% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.63 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.82 | 0.54 |
| residual Sharpe after momentum and reversal | 0.82 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.69 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 4.91 | 4.16 |
| P&L t-stat, gross, unsmoothed | 2.59 | 1.67 |
| Sharpe, gross, best-net half-life | 0.61 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.82** | -0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.82 | 0.82 | -0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.13 | 0.03 | -0.05 | 0.02 | 0.07 | -0.05 | -0.30 | 0.02 | -0.15 | 0.05 | 0.06 | -0.01 | 0.07 | 0.00 | 0.12 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.82 | -4.02% | 10.12% | 80.3% |
| 2 | -0.65 | 0.37 | -3.10% | 4.71% | 37.4% |
| 5 | -0.44 | 0.61 | -1.34% | 3.01% | 23.9% |
| 10 | -0.52 | 0.54 | -1.18% | 2.18% | 17.3% |
| 20 | -0.46 | 0.25 | -0.82% | 1.04% | 8.3% |
| 40 | -0.59 | 0.01 | -1.00% | 0.80% | 6.4% |
| 60 | -0.68 | -0.12 | -1.15% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.13 | -0.04 | 0.07 | -0.20 | -0.07 | -0.01 | -0.11 | -0.01 | 0.01 | 0.08 | -0.02 | 0.05 | 0.08 | 0.02 | -0.02 | 0.00 | -0.05 | 0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.45 | 1.65 | 0.28 | 1.65 | 0.28 | 1.28 | 0.26 |
| 2014 | 0.81 | 0.70 | -1.26 | 0.70 | -1.26 | 0.29 | -1.48 |
| 2015 | 0.54 | 1.22 | -0.39 | 1.22 | -0.39 | 0.67 | -0.57 |
| 2016 | 0.39 | 0.57 | -0.78 | 0.57 | -0.78 | 0.79 | -0.33 |
| 2017 | 0.39 | 0.75 | -0.71 | 0.75 | -0.71 | 0.85 | -0.99 |
| 2018 | 0.19 | 1.16 | -0.38 | 1.16 | -0.38 | -0.12 | -1.49 |
| 2019 | 0.07 | 0.34 | -0.75 | 0.34 | -0.75 | -0.17 | -1.19 |
| 2020 | 0.31 | 0.94 | -0.37 | 0.94 | -0.37 | 1.21 | 0.46 |
| 2021 | 0.38 | 0.77 | -0.73 | 0.77 | -0.73 | 0.75 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 58% of the gross P&L (27% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 6.57% against 6.23%).
- Against the market: long side 1.33% a year (Sharpe 0.22), short side 4.90% (Sharpe 0.84; positive = its names lagged the market); long share 21%. Raw: long 6.39%, short -0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 2.55% | 0.49 | 0.16 |
| mid | 20% | 1.26% | 0.29 | 0.16 |
| high | 39% | 2.42% | 0.59 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.739% | 11.9% | 64 |
| URBN@2004-01-02 | URBN | -0.516% | -8.3% | 118 |
| GLNG@2004-01-02 | GLNG | 0.488% | 7.8% | 77 |
| DKS@2004-01-02 | DKS | 0.481% | 7.7% | 95 |
| GCO@2004-01-02 | GCO | 0.449% | 7.2% | 79 |
| SFIX@2017-11-17 | SFIX | -0.445% | -7.1% | 14 |
| GIII@2004-01-02 | GIII | -0.443% | -7.1% | 41 |
| GWRE@2012-01-25 | GWRE | 0.429% | 6.9% | 96 |
| VEEV@2013-10-16 | VEEV | 0.402% | 6.5% | 90 |
| RAD@2004-01-02 | RAD | -0.394% | -6.3% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.08696 | 43.1% | 3.7448% | 6.0% |  |
| 2019-09-05 | VRNT@2004-01-02 | VRNT | -0.19726 | -13.7% | 2.7038% | 4.3% |  |
| 2019-11-26 | MTSC@2004-01-02 | MTSC | -0.11985 | -22.5% | 2.6994% | 4.3% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | -0.10126 | 26.6% | -2.6907% | -4.3% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.06305 | -36.5% | -2.3016% | -3.7% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.13149 | -17.3% | 2.2689% | 3.6% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.03933 | -54.4% | -2.1400% | -3.4% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.06516 | -32.3% | 2.1032% | 3.4% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.07080 | 29.3% | 2.0730% | 3.3% |  |
| 2019-11-21 | CUB@2004-01-02 | CUB | -0.09485 | -21.8% | 2.0667% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.37 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **70,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
