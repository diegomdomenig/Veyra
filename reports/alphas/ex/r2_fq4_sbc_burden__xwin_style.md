# r2_fq4_sbc_burden__xwin_style

__style outside the earnings window of __ewin_style (under 50 or over 70 sessions after the last release; names inside at 0): does the burden's reverse premium accrue between releases?.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.38 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.57 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 13% / -18% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -1.52% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / -0.72% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.38 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.59 | -0.55 |
| residual Sharpe after momentum and reversal | -0.38 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | -0.57 | -0.35 |
| rank IC x 100 | -0.10 | 0.04 |
| IC t-stat | -1.31 | 0.36 |
| P&L t-stat, gross, unsmoothed | -1.82 | -1.70 |
| Sharpe, gross, best-net half-life | -0.59 | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.93 | -0.62 |
| best-net half-life | 20 | 20 |
| style R² | 0.26 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.51 | **-0.38** | -0.10 | -0.02 | 0.08 |
| unsmoothed (h0) | -0.59 | -0.43 | -0.10 | -0.04 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.01 | -0.24 | -0.03 | -0.03 | -0.18 | -0.22 | 0.04 | -0.18 | 0.06 | 0.30 | 0.25 | 0.28 | 0.37 | -0.15 | 0.26 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.59 | -2.74% | 1.46% | 11.6% |
| 2 | -1.20 | -0.51 | -2.01% | 0.91% | 7.2% |
| 5 | -1.04 | -0.51 | -1.69% | 0.61% | 4.8% |
| 10 | -0.95 | -0.54 | -1.55% | 0.42% | 3.3% |
| 20 | -0.93 | -0.59 | -1.52% | 0.31% | 2.5% |
| 40 | -0.96 | -0.64 | -1.56% | 0.27% | 2.2% |
| 60 | -0.99 | -0.67 | -1.61% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.10 | -0.08 | -0.08 | -0.06 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.18 | -0.47 | 0.56 | -0.67 | 0.00 | -0.43 |
| 2013 | -0.05 | -0.25 | -0.97 | -0.46 | -1.79 | -0.43 | -0.88 |
| 2014 | -0.37 | -2.28 | -2.99 | -2.62 | -3.96 | -2.26 | -2.70 |
| 2015 | -0.17 | -1.47 | -1.99 | -1.76 | -2.70 | -1.70 | -2.03 |
| 2016 | -0.10 | 1.08 | 0.56 | 0.83 | -0.15 | 0.96 | 0.62 |
| 2017 | -0.12 | -0.22 | -0.81 | -0.04 | -1.13 | -0.43 | -0.81 |
| 2018 | -0.05 | -0.56 | -1.13 | -1.32 | -2.38 | -0.41 | -0.77 |
| 2019 | -0.13 | -1.23 | -1.79 | -0.98 | -2.08 | -1.24 | -1.60 |
| 2020 | -0.27 | -1.14 | -1.50 | -1.12 | -1.78 | -1.17 | -1.43 |
| 2021 | 0.21 | 0.64 | 0.14 | 0.51 | -0.32 | 0.70 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.51

- Top 1% of name-days: -43% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -0.90% against -0.83%).
- Against the market: long side -0.23% a year (Sharpe -0.18), short side -0.60% (Sharpe -0.53; positive = its names lagged the market); long share 28%. Raw: long 7.65%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | 0.26% | 0.26 | 0.34 |
| mid | 21% | -0.17% | -0.20 | 0.33 |
| high | 111% | -0.92% | -1.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.081% | 9.8% | 2478 |
| STRP@2013-08-01 |  | 0.080% | -9.7% | 565 |
| UBNT@2011-10-14 | UI | 0.074% | -8.9% | 2301 |
| BE@2018-07-25 | BE | 0.071% | -8.5% | 533 |
| MSTR@2004-01-02 | MSTR | 0.062% | -7.5% | 2483 |
| W@2014-10-02 | W | -0.060% | 7.3% | 1574 |
| COST@2004-01-02 | COST | -0.059% | 7.1% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.059% | -7.1% | 2468 |
| RCII@2004-01-02 | RCII | 0.056% | -6.8% | 2517 |
| KMX@2004-01-02 | KMX | -0.054% | 6.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00241 | 134.8% | 0.3244% | -3.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00206 | 151.2% | 0.3118% | -3.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00233 | 114.4% | 0.2663% | -3.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00228 | 92.7% | 0.2112% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00137 | 146.0% | 0.1997% | -2.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00267 | 67.9% | 0.1815% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00161 | 112.4% | 0.1808% | -2.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00294 | -60.0% | -0.1761% | 2.1% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00293 | 58.3% | 0.1707% | -2.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00185 | 84.2% | 0.1562% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: -38% of the gross P&L (13% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.11% against -1.02%).
- Against the market: long side -0.28% a year (Sharpe -0.19), short side -0.75% (Sharpe -0.60; positive = its names lagged the market); long share 27%. Raw: long 7.60%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.04% | 0.04 | 0.33 |
| mid | 20% | -0.21% | -0.22 | 0.33 |
| high | 83% | -0.86% | -0.90 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.091% | 8.9% | 2354 |
| RCII@2004-01-02 | RCII | 0.088% | -8.6% | 2052 |
| BE@2018-07-25 | BE | 0.084% | -8.2% | 442 |
| STRP@2013-08-01 |  | 0.080% | -7.9% | 476 |
| MSTR@2004-01-02 | MSTR | 0.077% | -7.5% | 2112 |
| W@2014-10-02 | W | -0.069% | 6.7% | 1285 |
| KMX@2004-01-02 | KMX | -0.067% | 6.5% | 2009 |
| UBNT@2011-10-14 | UI | 0.064% | -6.3% | 1881 |
| GME@2004-01-02 | GME | 0.064% | -6.2% | 1853 |
| STX@2004-01-02 | STX | -0.062% | 6.0% | 2114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00407 | 134.8% | 0.5482% | -5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00384 | 92.7% | 0.3558% | -3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00224 | 151.2% | 0.3385% | -3.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00407 | 67.9% | 0.2760% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00168 | 146.0% | 0.2455% | -2.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.00402 | -60.0% | -0.2413% | 2.4% |  |
| 2021-01-28 | GME@2004-01-02 | GME | 0.00431 | -44.3% | -0.1910% | 1.9% |  |
| 2021-01-26 | BLNK@2018-02-14 | BLNK | 0.00586 | 32.5% | 0.1901% | -1.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00366 | 51.1% | 0.1870% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00155 | 114.4% | 0.1769% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.02 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **56,016**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
