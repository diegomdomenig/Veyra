# r2_sh26_svr_deretailed_proxy__1530_vol1_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol_noret, volume above its normal (1 times; threshold plateau).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.54** |
| Sharpe, gross, unsmoothed | 2.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.44 / 2.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.68 / 2.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 19% / -4% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.28 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | 0.0059 / 7.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.41 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 9.1% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.54 | 2.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.54 | 2.35 |
| residual Sharpe after momentum and reversal | 2.44 | 2.30 |
| Sharpe, gross, returns clipped at ±30% | 2.68 | 2.49 |
| rank IC x 100 | 0.31 | 0.31 |
| IC t-stat | 4.28 | 4.22 |
| P&L t-stat, gross, unsmoothed | 7.44 | 6.96 |
| Sharpe, gross, best-net half-life | 0.73 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.54 | **2.44** | 0.00 | 0.06 | 0.02 |
| unsmoothed (h0) | 2.54 | 2.44 | 0.00 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.10 | 0.02 | 0.05 | -0.09 | 0.05 | -0.28 | 0.05 | 0.08 | -0.09 | -0.02 | -0.02 | 0.01 | 0.05 | 0.15 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.41 | 2.54 | -13.22% | 16.95% | 134.5% |
| 2 | -3.42 | 1.64 | -4.61% | 6.57% | 52.1% |
| 5 | -1.91 | 1.18 | -2.45% | 3.72% | 29.5% |
| 10 | -1.17 | 0.98 | -1.47% | 2.47% | 19.6% |
| 20 | -0.73 | 0.80 | -0.95% | 1.73% | 13.8% |
| 40 | -0.40 | 0.72 | -0.56% | 1.31% | 10.4% |
| 60 | -0.21 | 0.73 | -0.31% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.13 | -0.02 | 0.13 | -0.02 | 0.07 | 0.05 | -0.05 | 0.02 | -0.09 | 0.09 | 0.01 | 0.10 | -0.02 | 0.09 | 0.09 | -0.03 | 0.02 | 0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 5.44 | -7.82 | 5.44 | -7.82 | 2.79 | 1.44 |
| 2013 | 0.68 | 3.05 | -10.45 | 3.05 | -10.45 | 0.59 | -0.66 |
| 2014 | 0.51 | 3.89 | -8.65 | 3.89 | -8.65 | 2.86 | 1.59 |
| 2015 | 0.49 | 3.69 | -7.56 | 3.69 | -7.56 | 1.10 | -0.09 |
| 2016 | 0.34 | 4.16 | -6.95 | 4.16 | -6.95 | 0.82 | -0.27 |
| 2017 | 0.43 | 3.83 | -8.11 | 3.83 | -8.11 | 1.31 | -0.16 |
| 2018 | 0.31 | 0.90 | -11.09 | 0.90 | -11.09 | 0.75 | -0.48 |
| 2019 | 0.06 | 1.55 | -9.23 | 1.55 | -9.23 | 0.94 | -0.03 |
| 2020 | 0.08 | 1.77 | -5.97 | 1.77 | -5.97 | -0.04 | -0.55 |
| 2021 | -0.24 | -1.07 | -10.73 | -1.07 | -10.73 | -0.94 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.54

- Top 1% of name-days: 44% of the gross P&L (19% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 2.68 (return a year 4.06% against 3.98%).
- Against the market: long side 3.15% a year (Sharpe 2.49), short side 0.83% (Sharpe 0.66; positive = its names lagged the market); long share 79%. Raw: long 11.03%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.78% | 0.72 | 0.33 |
| mid | 53% | 2.10% | 2.01 | 0.34 |
| high | 28% | 1.10% | 1.29 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | -0.054% | -1.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.051% | -1.3% | 1709 |
| OSTK@2004-01-02 | OSTK | -0.049% | -1.2% | 2110 |
| ISIS@2004-01-02 | IONS | 0.047% | 1.2% | 2515 |
| HP@2004-01-02 | HP | 0.047% | 1.2% | 2517 |
| GSM@2009-07-30 | GSM | 0.043% | 1.1% | 1742 |
| OAS@2010-06-17 | OAS | -0.042% | -1.1% | 1907 |
| INCY@2004-01-02 | INCY | -0.040% | -1.0% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.040% | -1.0% | 554 |
| FLGT@2016-09-29 | FLGT | -0.039% | -1.0% | 409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00312 | 151.2% | -0.4717% | -1.2% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.01391 | 18.9% | 0.2629% | 0.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00268 | 86.9% | 0.2325% | 0.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00240 | 92.4% | -0.2216% | -0.6% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.00796 | -27.8% | 0.2212% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00127 | 170.8% | -0.2171% | -0.5% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.01689 | 11.7% | -0.1971% | -0.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00233 | 83.4% | -0.1940% | -0.5% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | 0.00311 | -61.8% | -0.1921% | -0.5% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.01185 | -16.0% | 0.1901% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.52 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **65,949**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
