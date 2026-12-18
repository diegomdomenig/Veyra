# r2_sh26_svr_deretailed_proxy__1530_vol_xeaq

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol, names whose latest file falls in the five sessions from a release blanked (SH13: release windows hide short-flow signals).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.08** |
| Sharpe, gross, unsmoothed | 2.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.08 / 2.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.29 / 2.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 29% / 2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0108 / 7.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.88 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.08 | 2.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.08 | 2.07 |
| residual Sharpe after momentum and reversal | 2.08 | 2.08 |
| Sharpe, gross, returns clipped at ±30% | 2.29 | 2.28 |
| rank IC x 100 | 0.14 | 0.21 |
| IC t-stat | 1.23 | 1.98 |
| P&L t-stat, gross, unsmoothed | 6.09 | 6.16 |
| Sharpe, gross, best-net half-life | 0.72 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.08 | **2.08** | -0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 2.08 | 2.08 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.11 | -0.10 | 0.02 | 0.04 | -0.10 | -0.03 | -0.13 | 0.01 | 0.09 | -0.06 | 0.00 | 0.02 | 0.03 | 0.02 | 0.07 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.88 | 2.08 | -13.47% | 18.95% | 150.4% |
| 2 | -2.60 | 1.53 | -4.69% | 7.20% | 57.2% |
| 5 | -1.19 | 1.18 | -1.89% | 3.51% | 27.8% |
| 10 | -0.72 | 0.96 | -1.08% | 2.29% | 18.2% |
| 20 | -0.42 | 0.82 | -0.61% | 1.57% | 12.4% |
| 40 | -0.18 | 0.74 | -0.28% | 1.16% | 9.2% |
| 60 | -0.06 | 0.72 | -0.09% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.05 | 0.11 | 0.06 | 0.01 | 0.06 | 0.03 | -0.06 | -0.06 | -0.02 | -0.04 | -0.10 | 0.15 | -0.15 | 0.08 | -0.09 | -0.07 | -0.09 | -0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 4.39 | -4.21 | 4.39 | -4.21 | 2.03 | 0.94 |
| 2013 | 0.32 | 2.69 | -6.15 | 2.69 | -6.15 | 0.80 | -0.19 |
| 2014 | 0.65 | 3.54 | -5.30 | 3.54 | -5.30 | 3.21 | 2.21 |
| 2015 | 0.55 | 3.50 | -4.11 | 3.50 | -4.11 | 1.36 | 0.50 |
| 2016 | 0.18 | 2.65 | -4.44 | 2.65 | -4.44 | 0.76 | -0.23 |
| 2017 | 0.36 | 2.66 | -4.73 | 2.66 | -4.73 | 1.65 | 0.53 |
| 2018 | 0.40 | 2.22 | -5.14 | 2.22 | -5.14 | 1.75 | 0.75 |
| 2019 | -0.31 | 1.47 | -5.14 | 1.47 | -5.14 | 0.06 | -0.71 |
| 2020 | 0.44 | 1.73 | -3.39 | 1.73 | -3.39 | -0.19 | -0.69 |
| 2021 | -1.15 | -1.62 | -7.14 | -1.62 | -7.14 | -1.05 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.08

- Top 1% of name-days: 65% of the gross P&L (29% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.29 (return a year 5.98% against 5.73%).
- Against the market: long side 3.81% a year (Sharpe 1.71), short side 1.92% (Sharpe 0.84; positive = its names lagged the market); long share 67%. Raw: long 11.70%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.50% | 0.83 | 0.36 |
| mid | 47% | 2.70% | 1.54 | 0.34 |
| high | 27% | 1.53% | 1.07 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.113% | -2.0% | 482 |
| TLRY@2018-07-19 | TLRY | -0.090% | -1.6% | 549 |
| GSM@2009-07-30 | GSM | 0.089% | 1.5% | 1672 |
| MLNX@2007-02-08 |  | 0.086% | 1.5% | 1938 |
| OSTK@2004-01-02 | OSTK | -0.083% | -1.4% | 1946 |
| WTW@2004-01-02 | WW | -0.080% | -1.4% | 2188 |
| MSTR@2004-01-02 | MSTR | 0.075% | 1.3% | 2284 |
| CONN@2004-01-02 | CONN | 0.074% | 1.3% | 1787 |
| BLNK@2018-02-14 | BLNK | 0.072% | 1.2% | 278 |
| GME@2004-01-02 | GME | 0.070% | 1.2% | 2054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00711 | 151.2% | -1.0746% | -1.9% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.04178 | -16.0% | 0.6704% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00369 | 170.8% | -0.6299% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00591 | 92.4% | -0.5464% | -1.0% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04507 | 11.7% | -0.5257% | -0.9% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01837 | -27.8% | 0.5105% | 0.9% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01830 | 26.4% | 0.4825% | 0.8% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.02966 | -16.1% | -0.4775% | -0.8% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.00959 | -49.5% | 0.4743% | 0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00555 | 80.4% | -0.4458% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.32 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **65,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
