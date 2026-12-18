# r2_sh26_svr_deretailed_proxy__1530_vola_ctrl

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; Control: -a of d (SH9's abnormal ratio, both sides) where today's 09:30-15:30 volume is at least 1.5 times its normal, 0 elsewhere; z transform (the SH9-equivalent of __1530_vol).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.76** |
| Sharpe, gross, unsmoothed | 2.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.70 / 2.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.94 / 2.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 28% / 1% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0116 / 8.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 8.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.00 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.76 | 2.77 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.76 | 2.77 |
| residual Sharpe after momentum and reversal | 2.70 | 2.72 |
| Sharpe, gross, returns clipped at ±30% | 2.94 | 2.92 |
| rank IC x 100 | 0.36 | 0.49 |
| IC t-stat | 3.19 | 4.89 |
| P&L t-stat, gross, unsmoothed | 8.11 | 8.28 |
| Sharpe, gross, best-net half-life | 0.76 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.76 | **2.70** | -0.01 | 0.07 | 0.01 |
| unsmoothed (h0) | 2.76 | 2.70 | -0.01 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.17 | -0.20 | 0.02 | 0.04 | -0.11 | -0.12 | -0.24 | -0.00 | 0.17 | -0.01 | 0.06 | 0.09 | 0.10 | -0.03 | 0.19 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.00 | 2.76 | -11.84% | 18.14% | 144.0% |
| 2 | -2.14 | 1.93 | -3.78% | 6.95% | 55.2% |
| 5 | -1.20 | 1.36 | -1.90% | 3.79% | 30.1% |
| 10 | -0.77 | 1.03 | -1.14% | 2.41% | 19.2% |
| 20 | -0.49 | 0.81 | -0.70% | 1.61% | 12.7% |
| 40 | -0.22 | 0.75 | -0.32% | 1.14% | 9.0% |
| 60 | -0.07 | 0.76 | -0.11% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.06 | 0.12 | 0.10 | 0.03 | 0.07 | 0.09 | 0.12 | -0.07 | -0.05 | 0.06 | -0.19 | 0.27 | 0.08 | 0.07 | 0.08 | 0.07 | 0.05 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 5.14 | -4.39 | 5.14 | -4.39 | 2.88 | 1.84 |
| 2013 | 0.49 | 3.75 | -6.21 | 3.75 | -6.21 | 0.75 | -0.36 |
| 2014 | 0.59 | 3.67 | -5.25 | 3.67 | -5.25 | 3.40 | 2.26 |
| 2015 | 0.92 | 4.64 | -3.32 | 4.64 | -3.32 | 0.85 | -0.10 |
| 2016 | 0.16 | 4.06 | -3.91 | 4.06 | -3.91 | 1.78 | 0.83 |
| 2017 | 0.19 | 2.88 | -5.13 | 2.88 | -5.13 | 0.93 | -0.18 |
| 2018 | 0.73 | 2.12 | -7.16 | 2.12 | -7.16 | 0.87 | -0.16 |
| 2019 | 0.08 | 2.88 | -5.04 | 2.88 | -5.04 | 0.58 | -0.20 |
| 2020 | 0.68 | 1.83 | -3.64 | 1.83 | -3.64 | -0.79 | -1.30 |
| 2021 | -0.47 | -1.00 | -7.39 | -1.00 | -7.39 | -0.65 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.76

- Top 1% of name-days: 68% of the gross P&L (28% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 2.94 (return a year 6.66% against 6.55%).
- Against the market: long side 4.60% a year (Sharpe 2.27), short side 1.95% (Sharpe 1.02; positive = its names lagged the market); long share 70%. Raw: long 12.48%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.85% | 1.20 | 0.36 |
| mid | 48% | 3.11% | 2.09 | 0.34 |
| high | 24% | 1.59% | 1.26 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.097% | -1.5% | 560 |
| OSTK@2004-01-02 | OSTK | -0.093% | -1.4% | 2176 |
| MLNX@2007-02-08 |  | 0.077% | 1.2% | 2093 |
| TGI@2004-01-02 | TGI | -0.071% | -1.1% | 2517 |
| GSM@2009-07-30 | GSM | 0.069% | 1.1% | 1742 |
| NCLH@2013-01-18 | NCLH | 0.067% | 1.0% | 2014 |
| MSTR@2004-01-02 | MSTR | 0.064% | 1.0% | 2478 |
| CONN@2004-01-02 | CONN | 0.060% | 0.9% | 1970 |
| TCK@2006-06-29 | TECK | 0.059% | 0.9% | 2434 |
| FLXN@2014-02-12 |  | -0.058% | -0.9% | 1231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00643 | 151.2% | -0.9725% | -1.5% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01702 | -27.8% | 0.4729% | 0.7% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.02863 | -16.0% | 0.4594% | 0.7% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01686 | 26.4% | 0.4444% | 0.7% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00886 | -49.5% | 0.4380% | 0.7% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.02600 | -16.1% | -0.4186% | -0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00492 | 80.4% | -0.3952% | -0.6% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.03362 | 11.7% | -0.3921% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00382 | 99.8% | 0.3815% | 0.6% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00593 | -62.3% | 0.3694% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.50 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **64,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
