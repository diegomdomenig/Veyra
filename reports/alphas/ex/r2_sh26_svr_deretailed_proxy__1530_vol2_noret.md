# r2_sh26_svr_deretailed_proxy__1530_vol2_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol_noret, volume at least 2 times normal (threshold plateau).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.77** |
| Sharpe, gross, unsmoothed | 1.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.71 / 1.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.94 / 1.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 38% / -1% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0138 / 6.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.52 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 7.3% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.77 | 1.73 |
| residual Sharpe after momentum and reversal | 1.71 | 1.69 |
| Sharpe, gross, returns clipped at ±30% | 1.94 | 1.89 |
| rank IC x 100 | 0.02 | 0.12 |
| IC t-stat | 0.13 | 0.91 |
| P&L t-stat, gross, unsmoothed | 5.26 | 5.16 |
| Sharpe, gross, best-net half-life | 0.32 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.77 | **1.71** | 0.02 | 0.08 | 0.01 |
| unsmoothed (h0) | 1.77 | 1.71 | 0.02 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.12 | 0.02 | 0.06 | -0.10 | 0.01 | -0.18 | 0.02 | 0.09 | -0.07 | 0.03 | 0.03 | 0.05 | 0.05 | 0.10 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 1.77 | -12.85% | 19.07% | 151.3% |
| 2 | -1.94 | 1.15 | -4.72% | 7.27% | 57.7% |
| 5 | -1.31 | 0.73 | -2.64% | 3.86% | 30.6% |
| 10 | -0.95 | 0.52 | -1.70% | 2.38% | 18.9% |
| 20 | -0.70 | 0.37 | -1.17% | 1.54% | 12.2% |
| 40 | -0.50 | 0.30 | -0.83% | 1.08% | 8.6% |
| 60 | -0.36 | 0.32 | -0.62% | 0.92% | 7.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | -0.01 | 0.14 | 0.18 | -0.20 | -0.04 | 0.03 | -0.30 | -0.09 | -0.03 | 0.20 | 0.09 | -0.02 | 0.03 | 0.00 | -0.02 | -0.02 | 0.06 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 3.44 | -3.12 | 3.44 | -3.12 | 1.85 | 0.90 |
| 2013 | 0.21 | 2.00 | -4.30 | 2.00 | -4.30 | 0.09 | -0.74 |
| 2014 | 0.15 | 1.40 | -5.42 | 1.40 | -5.42 | 2.60 | 1.62 |
| 2015 | 0.22 | 3.16 | -2.64 | 3.16 | -2.64 | 0.09 | -0.70 |
| 2016 | -0.24 | 1.84 | -4.21 | 1.84 | -4.21 | 0.89 | 0.01 |
| 2017 | 0.11 | 3.02 | -2.10 | 3.02 | -2.10 | 1.26 | 0.32 |
| 2018 | 0.27 | 1.98 | -4.26 | 1.98 | -4.26 | 0.65 | -0.30 |
| 2019 | 0.37 | 2.07 | -2.87 | 2.07 | -2.87 | 0.12 | -0.52 |
| 2020 | -0.15 | 1.10 | -2.50 | 1.10 | -2.50 | -0.50 | -0.93 |
| 2021 | -0.95 | -0.82 | -5.27 | -0.82 | -5.27 | -1.02 | -1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.77

- Top 1% of name-days: 85% of the gross P&L (38% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.94 (return a year 6.69% against 6.47%).
- Against the market: long side 4.63% a year (Sharpe 1.59), short side 1.83% (Sharpe 0.60; positive = its names lagged the market); long share 72%. Raw: long 12.52%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 2.01% | 0.85 | 0.37 |
| mid | 41% | 2.64% | 1.15 | 0.34 |
| high | 28% | 1.81% | 0.98 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.201% | -3.1% | 527 |
| MRNA@2018-12-07 | MRNA | 0.137% | 2.1% | 492 |
| OSTK@2004-01-02 | OSTK | -0.136% | -2.1% | 2110 |
| GCO@2004-01-02 | GCO | -0.130% | -2.0% | 2516 |
| GEB@2004-01-02 | INO | 0.121% | 1.9% | 1239 |
| RAD@2004-01-02 | RAD | 0.116% | 1.8% | 1421 |
| MSTR@2004-01-02 | MSTR | 0.106% | 1.6% | 2478 |
| UNFI@2004-01-02 | UNFI | 0.105% | 1.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.103% | -1.6% | 2294 |
| VNDA@2006-04-12 | VNDA | -0.097% | -1.5% | 2064 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01329 | 151.2% | -2.0089% | -3.1% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.01951 | -49.5% | 0.9652% | 1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00993 | 95.9% | -0.9530% | -1.5% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01661 | 57.0% | -0.9465% | -1.5% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.03323 | -27.8% | 0.9233% | 1.4% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.04727 | 18.9% | 0.8932% | 1.4% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.07580 | 11.7% | -0.8842% | -1.4% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.03330 | 26.4% | 0.8780% | 1.4% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.05152 | -16.0% | 0.8268% | 1.3% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.01167 | -62.3% | 0.7265% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.07 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **65,851**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
