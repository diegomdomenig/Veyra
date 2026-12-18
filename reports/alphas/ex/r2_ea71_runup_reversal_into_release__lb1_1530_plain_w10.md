# r2_ea71_runup_reversal_into_release__lb1_1530_plain_w10

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(10), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.27 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 33% / 39% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.43 |
| IC t-stat (Newey-West, 10 lags) | 6.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0138 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.98 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 14.4% |
| cost-model cost a year | 5.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 0.69 |
| residual Sharpe after momentum and reversal | 1.10 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 1.27 | 0.77 |
| rank IC x 100 | 0.49 | 0.50 |
| IC t-stat | 6.36 | 5.65 |
| P&L t-stat, gross, unsmoothed | 3.88 | 2.35 |
| Sharpe, gross, best-net half-life | 0.42 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.32 |
| best-net half-life | 20 | 10 |
| style R² | 0.29 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.10** | -0.01 | 0.23 | 0.01 |
| unsmoothed (h0) | 1.18 | 1.10 | -0.01 | 0.23 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | 0.04 | -0.07 | 0.03 | 0.10 | -0.30 | -0.38 | -0.11 | -0.23 | 0.16 | 0.22 | 0.11 | 0.16 | -0.09 | 0.29 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 1.18 | -6.79% | 15.98% | 126.9% |
| 2 | -0.45 | 0.88 | -2.73% | 7.86% | 62.4% |
| 5 | -0.57 | 0.65 | -2.07% | 4.23% | 33.6% |
| 10 | -0.48 | 0.61 | -1.25% | 2.63% | 20.9% |
| 20 | -0.43 | 0.42 | -1.04% | 1.81% | 14.4% |
| 40 | -0.45 | 0.20 | -1.07% | 1.33% | 10.6% |
| 60 | -0.50 | 0.06 | -1.23% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.08 | 0.01 | 0.06 | -0.08 | -0.04 | -0.01 | -0.08 | -0.03 | -0.02 | -0.03 | -0.04 | 0.02 | 0.02 | -0.00 | -0.07 | 0.01 | -0.06 | -0.09 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.40 | -0.01 | 0.40 | -0.01 | 0.35 | 0.19 |
| 2013 | 0.60 | 0.66 | -1.65 | 0.66 | -1.65 | 2.81 | 1.26 |
| 2014 | 0.72 | 1.58 | -1.14 | 1.58 | -1.14 | 1.15 | 0.05 |
| 2015 | 0.76 | 2.29 | -0.52 | 2.29 | -0.52 | 0.72 | -0.24 |
| 2016 | 0.57 | 1.72 | -0.71 | 1.72 | -0.71 | 0.67 | -0.31 |
| 2017 | 0.65 | 1.71 | -0.71 | 1.71 | -0.71 | 0.22 | -0.91 |
| 2018 | 0.34 | 1.49 | -0.62 | 1.49 | -0.62 | -0.54 | -1.81 |
| 2019 | 0.36 | 0.62 | -1.07 | 0.62 | -1.07 | -0.70 | -1.68 |
| 2020 | 0.28 | 1.33 | -0.25 | 1.33 | -0.25 | 0.60 | 0.04 |
| 2021 | 0.13 | 0.36 | -1.70 | 0.36 | -1.70 | -0.56 | -1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 53% of the gross P&L (33% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 9.73% against 9.41%).
- Against the market: long side 3.15% a year (Sharpe 0.51), short side 6.26% (Sharpe 1.06; positive = its names lagged the market); long share 33%. Raw: long 8.98%, short 0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 6.00% | 1.19 | 0.28 |
| mid | 29% | 2.76% | 0.61 | 0.28 |
| high | 7% | 0.65% | 0.16 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.673% | 7.2% | 364 |
| GES@2004-01-02 | GES | 0.518% | 5.5% | 386 |
| CONN@2004-01-02 | CONN | 0.501% | 5.3% | 305 |
| GCO@2004-01-02 | GCO | 0.484% | 5.1% | 383 |
| GME@2004-01-02 | GME | 0.411% | 4.4% | 381 |
| RAD@2004-01-02 | RAD | -0.408% | -4.3% | 199 |
| CMTL@2004-01-02 | CMTL | 0.399% | 4.2% | 427 |
| VRNT@2004-01-02 | VRNT | 0.377% | 4.0% | 413 |
| RIMM@2004-01-02 | BB | 0.372% | 4.0% | 216 |
| DBRN@2004-01-02 | ASNA | 0.355% | 3.8% | 173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.02676 | 124.5% | 3.3309% | 3.5% |  |
| 2018-06-28 | GMS@2016-05-26 | GMS | -0.15064 | -16.2% | 2.4441% | 2.6% |  |
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.11026 | 22.1% | -2.4397% | -2.6% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | -0.05265 | -43.5% | 2.2891% | 2.4% |  |
| 2021-06-09 | CMTL@2004-01-02 | CMTL | -0.16381 | -13.8% | 2.2535% | 2.4% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.05087 | 43.1% | 2.1909% | 2.3% |  |
| 2019-03-29 | SGH@2017-05-24 | SGH | -0.10650 | -19.6% | 2.0836% | 2.2% |  |
| 2021-09-28 | UNFI@2004-01-02 | UNFI | -0.08701 | 23.7% | -2.0647% | -2.2% |  |
| 2017-09-07 | RH@2012-11-02 | RH | -0.04490 | 44.8% | -2.0096% | -2.1% |  |
| 2017-12-14 | NDSN@2004-01-02 | NDSN | -0.14537 | 13.4% | -1.9415% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.49 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **70,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
