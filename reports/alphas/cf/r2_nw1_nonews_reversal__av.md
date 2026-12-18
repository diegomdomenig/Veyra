# r2_nw1_nonews_reversal__av

Main, only where dollar volume of t-1 is at least 1.5x its 63-session mean (volume without news).

Family NW, catalogue idea NW1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.89 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.82 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 19% / -24% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 17.4% |
| cost-model cost a year | 8.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.90% / 0.54% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.83 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.40 |
| residual Sharpe after momentum and reversal | 0.89 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.71 |
| rank IC x 100 | 0.20 | 0.24 |
| IC t-stat | 1.60 | 1.76 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.63 |
| Sharpe, gross, best-net half-life | 0.85 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.35 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.85 | **0.89** | 0.07 | 0.42 | 0.36 |
| unsmoothed (h0) | 0.61 | 0.57 | 0.11 | 0.51 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.20 | -0.02 | 0.05 | -0.12 | 0.07 | 0.07 | -0.55 | 0.10 | -0.04 | -0.05 | 0.13 | 0.06 | 0.18 | 0.14 | 0.35 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 0.61 | -17.94% | 23.13% | 183.6% |
| 2 | -0.91 | 0.71 | -4.16% | 7.12% | 56.5% |
| 5 | -0.29 | 0.80 | -1.03% | 3.58% | 28.4% |
| 10 | 0.00 | 0.85 | 0.01% | 2.19% | 17.4% |
| 20 | -0.02 | 0.67 | -0.05% | 1.46% | 11.6% |
| 40 | -0.19 | 0.39 | -0.45% | 1.11% | 8.8% |
| 60 | -0.22 | 0.31 | -0.52% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | -0.03 | -0.08 | -0.12 | -0.02 | 0.17 | 0.12 | 0.01 | -0.11 | 0.08 | 0.19 | -0.05 | 0.11 | 0.10 | 0.16 | -0.02 | 0.04 | 0.01 | -0.23 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.05 | 0.70 | -0.08 | -0.22 | -2.84 | 0.70 | -0.08 |
| 2023 | 0.34 | 1.03 | 0.10 | 1.46 | -1.19 | 1.03 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.85

- Top 1% of name-days: 42% of the gross P&L (19% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.16% against 2.44%).
- Against the market: long side 1.90% a year (Sharpe 0.89), short side 0.54% (Sharpe 0.22; positive = its names lagged the market); long share 78%. Raw: long 2.84%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.16% | 0.11 | 0.39 |
| mid | 61% | 1.48% | 0.82 | 0.37 |
| high | 33% | 0.81% | 0.88 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.440% | 18.0% | 501 |
| RETA@2016-05-26 |  | -0.327% | -13.4% | 439 |
| MRTX@2013-07-15 | MRTX | -0.198% | -8.1% | 501 |
| DMYI@2021-01-04 | IONQ | -0.195% | -8.0% | 345 |
| PRTA@2012-12-21 | PRTA | -0.191% | -7.8% | 501 |
| ZNTL@2020-04-03 | ZNTL | 0.164% | 6.7% | 454 |
| INTA@2021-06-30 | INTA | -0.161% | -6.6% | 168 |
| AKRO@2019-06-20 | AKRO | 0.155% | 6.3% | 258 |
| PTGX@2016-08-11 | PTGX | -0.144% | -5.9% | 470 |
| AI@2020-12-09 | AI | -0.137% | -5.6% | 380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00347 | 268.1% | 0.9290% | 19.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00389 | 198.9% | -0.7733% | -15.9% |  |
| 2023-05-02 | INTA@2021-06-30 | INTA | 0.06480 | -6.7% | -0.4369% | -9.0% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00383 | 87.5% | -0.3348% | -6.9% |  |
| 2023-10-03 | GRPN@2011-11-04 | GRPN | -0.03222 | -9.9% | 0.3192% | 6.6% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00421 | -62.6% | 0.2634% | 5.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00089 | 259.7% | -0.2310% | -4.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00130 | 165.7% | 0.2152% | 4.4% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00573 | -35.0% | 0.2006% | 4.1% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.00940 | -21.2% | 0.1988% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 58% of the gross P&L (18% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 3.77% against 5.44%).
- Against the market: long side 3.95% a year (Sharpe 0.56), short side 1.50% (Sharpe 0.23; positive = its names lagged the market); long share 73%. Raw: long 4.61%, short 0.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 4.14% | 0.67 | 0.43 |
| mid | 24% | 1.29% | 0.22 | 0.37 |
| high | 0% | 0.01% | 0.00 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKRO@2019-06-20 | AKRO | 1.630% | 30.0% | 23 |
| HUGO@2004-01-02 |  | 1.541% | 28.3% | 15 |
| QSII@2004-01-02 |  | -0.939% | -17.3% | 34 |
| FRHC@2019-10-15 | FRHC | 0.930% | 17.1% | 61 |
| NVCR@2015-10-02 | NVCR | 0.904% | 16.6% | 29 |
| CLNE@2007-05-25 | CLNE | 0.879% | 16.2% | 14 |
| AXNX@2018-10-31 | AXNX | 0.760% | 14.0% | 39 |
| CYBR@2014-09-24 | CYBR | 0.685% | 12.6% | 26 |
| AI@2020-12-09 | AI | -0.624% | -11.5% | 12 |
| SWTX@2019-09-13 | SWTX | -0.581% | -10.7% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-24 | HUGO@2004-01-02 | TRQ | 0.12391 | 23.8% | 2.9437% | 27.2% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.04260 | -62.6% | 2.6674% | 24.7% |  |
| 2023-08-18 | FRHC@2019-10-15 | FRHC | 0.08035 | 25.2% | 2.0280% | 18.8% |  |
| 2023-09-06 | QSII@2004-01-02 | NXGN | -0.12536 | 14.6% | -1.8362% | -17.0% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.02123 | 82.5% | 1.7526% | 16.2% |  |
| 2023-01-04 | CHRS@2014-11-06 | CHRS | -0.10603 | 16.0% | -1.6944% | -15.7% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | 0.04179 | -40.4% | -1.6903% | -15.6% |  |
| 2022-06-13 | CLNE@2007-05-25 | CLNE | -0.10318 | -14.7% | 1.5157% | 14.0% |  |
| 2022-05-02 | AXNX@2018-10-31 | AXNX | 0.11732 | 11.3% | 1.3267% | 12.3% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.01836 | 68.5% | 1.2570% | 11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | -0.15 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **1,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
