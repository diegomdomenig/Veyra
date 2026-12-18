# r2_sh26_svr_deretailed_proxy__1530_vol

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; 15:30: -Z_63(dsv) of d (both sides) where today's 09:30-15:30 volume is at least 1.5 times its normal, 0 elsewhere; z transform.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.21** |
| Sharpe, gross, unsmoothed | 2.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.22 / 2.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.43 / 2.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 28% / -1% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0106 / 7.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.31 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.21 | 2.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.21 | 2.15 |
| residual Sharpe after momentum and reversal | 2.22 | 2.17 |
| Sharpe, gross, returns clipped at ±30% | 2.43 | 2.36 |
| rank IC x 100 | 0.22 | 0.24 |
| IC t-stat | 2.00 | 2.44 |
| P&L t-stat, gross, unsmoothed | 6.56 | 6.45 |
| Sharpe, gross, best-net half-life | 0.45 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.21 | **2.22** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 2.21 | 2.22 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.15 | -0.11 | 0.02 | 0.04 | -0.11 | 0.01 | -0.15 | 0.02 | 0.11 | -0.08 | -0.01 | 0.01 | 0.02 | 0.02 | 0.09 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.31 | 2.21 | -13.22% | 18.47% | 146.6% |
| 2 | -2.60 | 1.46 | -4.69% | 7.07% | 56.1% |
| 5 | -1.58 | 1.01 | -2.50% | 3.84% | 30.5% |
| 10 | -1.10 | 0.73 | -1.62% | 2.45% | 19.4% |
| 20 | -0.79 | 0.53 | -1.13% | 1.63% | 13.0% |
| 40 | -0.53 | 0.43 | -0.79% | 1.18% | 9.3% |
| 60 | -0.37 | 0.45 | -0.57% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | -0.02 | 0.10 | 0.03 | -0.04 | 0.04 | -0.00 | -0.07 | -0.10 | 0.04 | -0.04 | -0.12 | 0.16 | -0.09 | 0.11 | -0.03 | -0.02 | -0.04 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 3.98 | -5.29 | 3.98 | -5.29 | 1.74 | 0.61 |
| 2013 | 0.37 | 2.62 | -6.67 | 2.62 | -6.67 | 0.53 | -0.49 |
| 2014 | 0.64 | 3.71 | -5.48 | 3.71 | -5.48 | 3.21 | 2.11 |
| 2015 | 0.63 | 3.57 | -4.24 | 3.57 | -4.24 | 0.84 | -0.15 |
| 2016 | 0.21 | 2.99 | -4.87 | 2.99 | -4.87 | 0.70 | -0.29 |
| 2017 | 0.45 | 3.18 | -4.48 | 3.18 | -4.48 | 1.43 | 0.28 |
| 2018 | 0.55 | 2.51 | -6.08 | 2.51 | -6.08 | 1.08 | 0.05 |
| 2019 | -0.32 | 1.77 | -5.55 | 1.77 | -5.55 | 0.14 | -0.61 |
| 2020 | 0.39 | 1.41 | -4.09 | 1.41 | -4.09 | -0.70 | -1.20 |
| 2021 | -0.87 | -1.37 | -7.43 | -1.37 | -7.43 | -1.31 | -1.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.21

- Top 1% of name-days: 60% of the gross P&L (28% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 2.43 (return a year 5.72% against 5.50%).
- Against the market: long side 4.08% a year (Sharpe 1.99), short side 1.42% (Sharpe 0.67; positive = its names lagged the market); long share 74%. Raw: long 11.97%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 1.58% | 0.97 | 0.36 |
| mid | 46% | 2.54% | 1.61 | 0.34 |
| high | 25% | 1.38% | 1.05 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.104% | -1.9% | 527 |
| OSTK@2004-01-02 | OSTK | -0.093% | -1.7% | 2109 |
| GSM@2009-07-30 | GSM | 0.079% | 1.4% | 1742 |
| MLNX@2007-02-08 |  | 0.078% | 1.4% | 2093 |
| MSTR@2004-01-02 | MSTR | 0.075% | 1.4% | 2478 |
| TGI@2004-01-02 | TGI | -0.074% | -1.3% | 2517 |
| CONN@2004-01-02 | CONN | 0.073% | 1.3% | 1937 |
| GCO@2004-01-02 | GCO | -0.070% | -1.3% | 2516 |
| TLRY@2018-07-19 | TLRY | -0.068% | -1.2% | 554 |
| GEB@2004-01-02 | INO | 0.068% | 1.2% | 1239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00700 | 151.2% | -1.0586% | -1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00309 | 170.8% | -0.5285% | -1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00567 | 92.4% | -0.5244% | -1.0% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.03237 | -16.0% | 0.5194% | 0.9% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04166 | 11.7% | -0.4859% | -0.9% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.02505 | 18.9% | 0.4734% | 0.9% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01660 | -27.8% | 0.4614% | 0.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00907 | -49.5% | 0.4489% | 0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00546 | 80.4% | -0.4387% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01657 | 26.4% | 0.4369% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.42 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **64,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
