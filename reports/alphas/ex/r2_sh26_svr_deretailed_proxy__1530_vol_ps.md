# r2_sh26_svr_deretailed_proxy__1530_vol_ps

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol on the per-stock residual (__ps's split).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.24** |
| Sharpe, gross, unsmoothed | 2.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.19 / 2.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.36 / 2.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 28% / -6% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0087 / 6.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.64 |
| Sharpe, net, traded one session later | -1.03 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.24 | 2.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.24 | 2.26 |
| residual Sharpe after momentum and reversal | 2.19 | 2.20 |
| Sharpe, gross, returns clipped at ±30% | 2.36 | 2.36 |
| rank IC x 100 | 0.24 | 0.35 |
| IC t-stat | 2.24 | 3.59 |
| P&L t-stat, gross, unsmoothed | 6.71 | 6.83 |
| Sharpe, gross, best-net half-life | 0.47 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.24 | **2.19** | -0.02 | 0.07 | 0.01 |
| unsmoothed (h0) | 2.24 | 2.19 | -0.02 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.10 | 0.05 | -0.03 | 0.05 | -0.18 | -0.16 | -0.01 | -0.02 | 0.04 | 0.06 | 0.10 | 0.08 | -0.05 | 0.08 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.64 | 2.24 | -13.34% | 18.40% | 146.0% |
| 2 | -2.68 | 1.69 | -4.53% | 7.13% | 56.6% |
| 5 | -1.60 | 1.26 | -2.33% | 3.92% | 31.1% |
| 10 | -1.10 | 1.00 | -1.45% | 2.51% | 20.0% |
| 20 | -0.85 | 0.74 | -1.04% | 1.70% | 13.5% |
| 40 | -0.69 | 0.55 | -0.83% | 1.24% | 9.9% |
| 60 | -0.61 | 0.47 | -0.74% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | -0.02 | 0.15 | -0.04 | 0.04 | 0.06 | 0.06 | 0.00 | -0.12 | -0.05 | -0.02 | -0.17 | 0.20 | 0.08 | 0.06 | 0.18 | -0.04 | 0.06 | 0.09 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 4.19 | -5.04 | 4.19 | -5.04 | 0.98 | -0.32 |
| 2013 | 0.40 | 2.65 | -7.79 | 2.65 | -7.79 | 1.55 | 0.14 |
| 2014 | 0.41 | 2.73 | -6.67 | 2.73 | -6.67 | 1.82 | 0.57 |
| 2015 | 0.68 | 3.65 | -3.99 | 3.65 | -3.99 | 1.32 | 0.08 |
| 2016 | 0.20 | 3.29 | -4.64 | 3.29 | -4.64 | 0.69 | -0.54 |
| 2017 | 0.16 | 2.17 | -5.41 | 2.17 | -5.41 | 0.12 | -1.23 |
| 2018 | 0.64 | 1.64 | -7.53 | 1.64 | -7.53 | 0.69 | -0.47 |
| 2019 | -0.18 | 2.70 | -5.13 | 2.70 | -5.13 | 0.14 | -0.89 |
| 2020 | 0.55 | 1.65 | -4.02 | 1.65 | -4.02 | -0.23 | -0.91 |
| 2021 | -0.45 | -1.08 | -8.30 | -1.08 | -8.30 | -1.05 | -1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.24

- Top 1% of name-days: 67% of the gross P&L (28% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 2.36 (return a year 5.34% against 5.31%).
- Against the market: long side 3.86% a year (Sharpe 1.93), short side 1.44% (Sharpe 0.73; positive = its names lagged the market); long share 73%. Raw: long 11.75%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.22% | 0.78 | 0.35 |
| mid | 49% | 2.60% | 1.73 | 0.35 |
| high | 28% | 1.48% | 1.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.096% | -1.8% | 560 |
| OSTK@2004-01-02 | OSTK | -0.083% | -1.6% | 2176 |
| NCLH@2013-01-18 | NCLH | 0.075% | 1.4% | 2014 |
| FLXN@2014-02-12 |  | -0.069% | -1.3% | 1231 |
| AIR@2004-01-02 | AIR | -0.063% | -1.2% | 2513 |
| IMGN@2004-01-02 | IMGN | 0.063% | 1.2% | 1508 |
| FLGT@2016-09-29 | FLGT | -0.062% | -1.2% | 442 |
| MGNX@2013-10-10 | MGNX | -0.062% | -1.2% | 1742 |
| CVM@2004-01-02 | CVM | -0.061% | -1.1% | 588 |
| MLNX@2007-02-08 |  | 0.059% | 1.1% | 2093 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00590 | 151.2% | -0.8920% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00311 | 170.8% | -0.5307% | -1.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00912 | 57.0% | -0.5199% | -1.0% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | 0.03084 | -16.0% | -0.4949% | -0.9% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.03972 | 11.7% | -0.4634% | -0.9% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.02652 | -16.1% | -0.4271% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01606 | 26.4% | 0.4235% | 0.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00501 | 83.4% | -0.4176% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00512 | 80.4% | -0.4119% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00301 | 134.8% | -0.4061% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.42 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **65,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
