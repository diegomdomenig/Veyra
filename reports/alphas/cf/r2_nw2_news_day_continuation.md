# r2_nw2_news_day_continuation

z[k] (industry-adjusted move over sigma63) of a session k with a focused hard corporate article (HARDF: one-ticker non-LIST CORP article in its close-to-close window), no NARROW earnings article on k or k-1, |z| >= 0.5; decayed linearly over rows k+1 .. k+5 (catalogue variant a).

Family NW, catalogue idea NW2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.29** |
| Sharpe, gross, unsmoothed | -1.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.37 / -1.07 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.96 / -0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 23% / 54% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 1.07 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 2.39% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 3.42% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 0.84 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -1.10 | -1.15 |
| residual Sharpe after momentum and reversal | 1.37 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.57 |
| rank IC x 100 | 0.06 | -0.10 |
| IC t-stat | 0.48 | -0.90 |
| P&L t-stat, gross, unsmoothed | -1.75 | -1.79 |
| Sharpe, gross, best-net half-life | 1.29 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.56 |
| best-net half-life | 40 | 40 |
| style R² | 0.24 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.29 | **1.37** | 0.19 | -0.12 | 0.19 |
| unsmoothed (h0) | -1.10 | -1.07 | -0.10 | -0.45 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.34 | -0.33 | -0.07 | 0.00 | -0.04 | -0.22 | 0.37 | 0.18 | 0.03 | 0.24 | -0.01 | -0.01 | 0.20 | -0.00 | -0.01 | 0.24 | 1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | -1.10 | -22.67% | 10.38% | 82.4% |
| 2 | -1.98 | -1.10 | -11.50% | 4.82% | 38.3% |
| 5 | -1.21 | -0.48 | -5.04% | 2.77% | 22.0% |
| 10 | -0.25 | 0.35 | -0.81% | 1.71% | 13.6% |
| 20 | 0.48 | 0.95 | 1.39% | 1.08% | 8.6% |
| 40 | 0.90 | 1.29 | 2.39% | 0.77% | 6.1% |
| 60 | 0.83 | 1.17 | 2.22% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.02 | -0.00 | -0.01 | 0.05 | -0.04 | -0.03 | -0.02 | -0.12 | 0.04 | -0.03 | -0.02 | 0.00 | 0.18 | 0.15 | 0.11 | 0.05 | -0.05 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 1.66 | 1.29 | -1.19 | -2.46 | 1.66 | 1.29 |
| 2023 | -0.00 | 0.87 | 0.47 | -1.08 | -1.89 | 0.87 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.29

- Top 1% of name-days: 81% of the gross P&L (23% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.37% against 3.41%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 3.42% (Sharpe 1.39; positive = its names lagged the market); long share 0%. Raw: long 0.87%, short 2.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.35% | 0.90 | 0.28 |
| mid | 77% | 2.63% | 1.39 | 0.34 |
| high | -17% | -0.57% | -0.42 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.552% | 16.2% | 20 |
| TGTX@2013-05-30 | TGTX | 0.446% | 13.1% | 355 |
| APRN@2017-06-29 | APRN | 0.397% | 11.6% | 20 |
| VTYX@2021-10-21 | VTYX | 0.372% | 10.9% | 213 |
| TPTX@2019-04-17 |  | 0.330% | 9.7% | 168 |
| SI@2019-11-07 | SI | 0.280% | 8.2% | 314 |
| PTIE@2004-01-02 | SAVA | -0.274% | -8.0% | 501 |
| WAL@2005-06-30 | WAL | -0.266% | -7.8% | 501 |
| DWAC@2021-09-30 | DWAC | 0.260% | 7.6% | 312 |
| HAQ.U@2005-07-29 | ALT | -0.260% | -7.6% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.01493 | 66.5% | 0.9923% | 14.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00505 | 118.4% | 0.5975% | 8.8% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00563 | -80.6% | 0.4541% | 6.7% | yes |
| 2022-07-05 | GPOR@2021-05-18 | GPOR | -0.05508 | -8.1% | 0.4440% | 6.5% |  |
| 2023-09-05 | PSAC@2020-09-02 | FFIE | -0.02914 | -13.8% | 0.4031% | 5.9% |  |
| 2022-07-05 | PVAC@2016-12-28 | ROCC | 0.03497 | -10.4% | -0.3627% | -5.3% |  |
| 2022-10-13 | DWAC@2021-09-30 | DWAC | 0.02276 | 14.7% | 0.3337% | 4.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00124 | 268.1% | 0.3330% | 4.9% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00504 | 65.7% | 0.3310% | 4.9% |  |
| 2022-10-10 | APRN@2017-06-29 | APRN | -0.04311 | -7.5% | 0.3212% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.10

- Top 1% of name-days: 76% of the gross P&L (16% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe -0.90 (return a year -6.72% against -12.04%).
- Against the market: long side -7.00% a year (Sharpe -1.20), short side -5.19% (Sharpe -0.51; positive = its names lagged the market); long share 57%. Raw: long -6.51%, short -5.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -3.29% | -0.67 | 0.27 |
| mid | 70% | -8.48% | -0.91 | 0.31 |
| high | 2% | -0.27% | -0.06 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -5.560% | 46.2% | 25 |
| CHRS@2014-11-06 | CHRS | -2.124% | 17.6% | 49 |
| SWTX@2019-09-13 | SWTX | 1.306% | -10.9% | 44 |
| AMC@2013-12-18 | AMC | -1.148% | 9.5% | 18 |
| SBNY@2004-03-23 |  | 1.088% | -9.0% | 26 |
| DWAC@2021-09-30 | DWAC | -1.065% | 8.8% | 90 |
| AXSM@2015-11-19 | AXSM | -1.044% | 8.7% | 20 |
| PTIE@2004-01-02 | SAVA | -0.973% | 8.1% | 39 |
| CVNA@2017-04-28 | CVNA | 0.958% | -8.0% | 19 |
| MRNA@2018-12-07 | MRNA | 0.931% | -7.7% | 138 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.05545 | 198.9% | -11.0302% | 46.1% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.06553 | -33.3% | -2.1831% | 9.1% |  |
| 2022-04-25 | AXSM@2015-11-19 | AXSM | 0.08810 | -22.0% | -1.9377% | 8.1% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.04412 | -42.0% | -1.8509% | 7.7% |  |
| 2023-11-30 | CABA@2019-10-25 | CABA | -0.10257 | 15.6% | -1.6036% | 6.7% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.02793 | -55.0% | 1.5361% | -6.4% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.04966 | -29.7% | 1.4759% | -6.2% |  |
| 2022-07-01 | TWOU@2014-03-28 | TWOU | 0.08566 | 17.0% | 1.4563% | -6.1% |  |
| 2022-12-29 | CHRS@2014-11-06 | CHRS | -0.08245 | 17.0% | -1.4051% | 5.9% |  |
| 2022-12-30 | TGTX@2013-05-30 | TGTX | 0.09659 | 13.8% | 1.3281% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **1,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
