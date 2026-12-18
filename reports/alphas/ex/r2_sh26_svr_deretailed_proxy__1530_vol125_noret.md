# r2_sh26_svr_deretailed_proxy__1530_vol125_noret

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol_noret, volume at least 1.25 times normal (threshold plateau).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.56** |
| Sharpe, gross, unsmoothed | 2.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.48 / 2.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.75 / 2.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 23% / -3% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0089 / 8.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.54 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.56 | 2.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.56 | 2.46 |
| residual Sharpe after momentum and reversal | 2.48 | 2.42 |
| Sharpe, gross, returns clipped at ±30% | 2.75 | 2.65 |
| rank IC x 100 | 0.26 | 0.30 |
| IC t-stat | 2.89 | 3.53 |
| P&L t-stat, gross, unsmoothed | 7.43 | 7.20 |
| Sharpe, gross, best-net half-life | 0.70 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.56 | **2.48** | 0.00 | 0.07 | 0.02 |
| unsmoothed (h0) | 2.56 | 2.48 | 0.00 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.13 | -0.11 | 0.02 | 0.04 | -0.09 | 0.01 | -0.26 | 0.04 | 0.08 | -0.08 | 0.01 | 0.01 | 0.03 | 0.04 | 0.14 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.54 | 2.56 | -12.99% | 17.81% | 141.4% |
| 2 | -2.86 | 1.68 | -4.47% | 6.84% | 54.3% |
| 5 | -1.63 | 1.19 | -2.33% | 3.79% | 30.1% |
| 10 | -1.00 | 0.97 | -1.38% | 2.46% | 19.5% |
| 20 | -0.63 | 0.78 | -0.86% | 1.68% | 13.3% |
| 40 | -0.33 | 0.69 | -0.48% | 1.23% | 9.8% |
| 60 | -0.16 | 0.70 | -0.25% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.06 | 0.01 | 0.10 | -0.00 | 0.02 | 0.04 | 0.03 | -0.07 | -0.06 | 0.03 | -0.05 | 0.06 | -0.12 | 0.03 | 0.05 | -0.10 | -0.06 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 5.76 | -5.34 | 5.76 | -5.34 | 2.70 | 1.50 |
| 2013 | 0.56 | 2.96 | -8.20 | 2.96 | -8.20 | 0.70 | -0.44 |
| 2014 | 0.69 | 4.10 | -6.78 | 4.10 | -6.78 | 3.45 | 2.21 |
| 2015 | 0.38 | 3.97 | -5.16 | 3.97 | -5.16 | 1.40 | 0.30 |
| 2016 | -0.01 | 3.78 | -5.75 | 3.78 | -5.75 | 0.84 | -0.18 |
| 2017 | 0.53 | 3.34 | -6.11 | 3.34 | -6.11 | 1.60 | 0.27 |
| 2018 | 0.02 | 1.15 | -9.60 | 1.15 | -9.60 | 0.92 | -0.18 |
| 2019 | 0.12 | 1.89 | -6.81 | 1.89 | -6.81 | 0.56 | -0.30 |
| 2020 | 0.50 | 1.88 | -4.62 | 1.88 | -4.62 | -0.47 | -0.96 |
| 2021 | -0.51 | -1.25 | -9.12 | -1.25 | -9.12 | -0.97 | -1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.56

- Top 1% of name-days: 45% of the gross P&L (23% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 2.75 (return a year 5.20% against 5.08%).
- Against the market: long side 3.74% a year (Sharpe 2.32), short side 1.34% (Sharpe 0.81; positive = its names lagged the market); long share 74%. Raw: long 11.62%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 1.22% | 0.92 | 0.34 |
| mid | 53% | 2.66% | 2.09 | 0.34 |
| high | 24% | 1.19% | 1.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.076% | -1.5% | 2110 |
| TGI@2004-01-02 | TGI | -0.072% | -1.4% | 2517 |
| GSM@2009-07-30 | GSM | 0.067% | 1.3% | 1742 |
| ISIS@2004-01-02 | IONS | 0.067% | 1.3% | 2515 |
| MGNX@2013-10-10 | MGNX | -0.064% | -1.3% | 1709 |
| INCY@2004-01-02 | INCY | -0.061% | -1.2% | 2517 |
| FLXN@2014-02-12 |  | -0.059% | -1.2% | 1198 |
| STRP@2013-08-01 |  | -0.057% | -1.1% | 527 |
| MLNX@2007-02-08 |  | 0.052% | 1.0% | 2093 |
| OLG@2004-01-02 | BRS | 0.049% | 1.0% | 1739 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00465 | 151.2% | -0.7034% | -1.4% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.00663 | -57.4% | 0.3804% | 0.8% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01290 | -27.8% | 0.3583% | 0.7% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.01858 | 18.9% | 0.3512% | 0.7% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.02124 | -16.0% | 0.3409% | 0.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00366 | 92.4% | -0.3386% | -0.7% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01249 | 26.4% | 0.3293% | 0.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00378 | 86.9% | 0.3285% | 0.6% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.02810 | 11.7% | -0.3278% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00185 | 170.8% | -0.3162% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.54 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **65,809**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
