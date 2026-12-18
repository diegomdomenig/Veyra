# r2_sh26_svr_deretailed_proxy__1530_vol_noretx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol_noret, names whose latest file falls in the five sessions from a release blanked.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.27** |
| Sharpe, gross, unsmoothed | 2.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.20 / 2.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.48 / 2.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 29% / 2% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0116 / 8.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.74 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 8.0% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.27 | 2.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.27 | 2.24 |
| residual Sharpe after momentum and reversal | 2.20 | 2.19 |
| Sharpe, gross, returns clipped at ±30% | 2.48 | 2.44 |
| rank IC x 100 | 0.13 | 0.22 |
| IC t-stat | 1.11 | 2.06 |
| P&L t-stat, gross, unsmoothed | 6.57 | 6.56 |
| Sharpe, gross, best-net half-life | 0.81 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.27 | **2.20** | -0.01 | 0.08 | 0.01 |
| unsmoothed (h0) | 2.27 | 2.20 | -0.01 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | -0.12 | 0.03 | 0.04 | -0.09 | -0.04 | -0.20 | 0.03 | 0.07 | -0.05 | 0.03 | 0.04 | 0.05 | 0.03 | 0.09 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.74 | 2.27 | -12.93% | 18.88% | 149.8% |
| 2 | -2.41 | 1.64 | -4.42% | 7.17% | 56.9% |
| 5 | -1.04 | 1.28 | -1.67% | 3.49% | 27.7% |
| 10 | -0.57 | 1.07 | -0.88% | 2.28% | 18.1% |
| 20 | -0.28 | 0.92 | -0.42% | 1.56% | 12.4% |
| 40 | -0.07 | 0.83 | -0.11% | 1.15% | 9.1% |
| 60 | 0.05 | 0.81 | 0.08% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.06 | 0.13 | 0.02 | 0.05 | 0.06 | 0.10 | -0.02 | -0.07 | 0.02 | -0.00 | -0.07 | 0.13 | -0.14 | 0.05 | -0.07 | -0.11 | -0.10 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 5.06 | -3.47 | 5.06 | -3.47 | 2.34 | 1.31 |
| 2013 | 0.45 | 3.01 | -5.98 | 3.01 | -5.98 | 0.67 | -0.30 |
| 2014 | 0.47 | 2.98 | -5.61 | 2.98 | -5.61 | 2.77 | 1.78 |
| 2015 | 0.59 | 4.12 | -3.45 | 4.12 | -3.45 | 1.43 | 0.57 |
| 2016 | 0.00 | 2.81 | -4.16 | 2.81 | -4.16 | 1.06 | 0.09 |
| 2017 | 0.40 | 2.69 | -4.67 | 2.69 | -4.67 | 1.57 | 0.47 |
| 2018 | 0.26 | 2.16 | -5.20 | 2.16 | -5.20 | 1.85 | 0.84 |
| 2019 | -0.37 | 1.64 | -5.01 | 1.64 | -5.01 | 0.11 | -0.64 |
| 2020 | 0.42 | 1.93 | -3.27 | 1.93 | -3.27 | 0.03 | -0.44 |
| 2021 | -1.06 | -1.57 | -7.43 | -1.57 | -7.43 | -0.76 | -1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.27

- Top 1% of name-days: 63% of the gross P&L (29% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.48 (return a year 6.41% against 6.19%).
- Against the market: long side 4.05% a year (Sharpe 1.85), short side 2.14% (Sharpe 0.94; positive = its names lagged the market); long share 65%. Raw: long 11.94%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 1.58% | 0.89 | 0.35 |
| mid | 47% | 2.89% | 1.67 | 0.34 |
| high | 28% | 1.72% | 1.21 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.111% | -1.8% | 482 |
| GSM@2009-07-30 | GSM | 0.088% | 1.4% | 1672 |
| OSTK@2004-01-02 | OSTK | -0.088% | -1.4% | 1947 |
| MLNX@2007-02-08 |  | 0.080% | 1.3% | 1938 |
| TLRY@2018-07-19 | TLRY | -0.078% | -1.3% | 549 |
| NCLH@2013-01-18 | NCLH | 0.069% | 1.1% | 1826 |
| YELP@2012-03-02 | YELP | 0.069% | 1.1% | 2018 |
| WTW@2004-01-02 | WW | -0.069% | -1.1% | 2188 |
| PBI@2004-01-02 | PBI | 0.068% | 1.1% | 1715 |
| CONN@2004-01-02 | CONN | 0.067% | 1.1% | 1787 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00712 | 151.2% | -1.0761% | -1.7% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.03965 | -16.0% | 0.6363% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00328 | 170.8% | -0.5609% | -0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00585 | 92.4% | -0.5407% | -0.9% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04583 | 11.7% | -0.5346% | -0.9% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01909 | -27.8% | 0.5306% | 0.9% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | -0.01016 | -49.5% | 0.5026% | 0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01891 | 26.4% | 0.4986% | 0.8% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.03013 | -16.1% | -0.4852% | -0.8% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00573 | 80.4% | -0.4609% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.30 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **65,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
