# r2_sh26_svr_deretailed_proxy__1530_vol_nooffx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; as __1530_vol, dsv from the regression on every regressor but the off-exchange share.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.26** |
| Sharpe, gross, unsmoothed | 2.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.27 / 2.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.48 / 2.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 28% / -3% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0106 / 7.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.28 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 8.0% |
| cost-model cost a year | 2.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.26 | 2.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.26 | 2.18 |
| residual Sharpe after momentum and reversal | 2.27 | 2.21 |
| Sharpe, gross, returns clipped at ±30% | 2.48 | 2.40 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 1.94 | 2.26 |
| P&L t-stat, gross, unsmoothed | 6.60 | 6.49 |
| Sharpe, gross, best-net half-life | 0.53 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.26 | **2.27** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 2.26 | 2.27 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.14 | 0.01 | 0.05 | -0.15 | -0.01 | -0.14 | 0.00 | 0.12 | -0.06 | 0.01 | 0.03 | 0.04 | -0.01 | 0.10 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.28 | 2.26 | -13.12% | 18.47% | 146.6% |
| 2 | -2.51 | 1.55 | -4.53% | 7.08% | 56.2% |
| 5 | -1.47 | 1.12 | -2.33% | 3.85% | 30.6% |
| 10 | -0.99 | 0.84 | -1.46% | 2.45% | 19.5% |
| 20 | -0.70 | 0.62 | -1.00% | 1.64% | 13.0% |
| 40 | -0.45 | 0.52 | -0.66% | 1.18% | 9.4% |
| 60 | -0.29 | 0.53 | -0.44% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.03 | 0.11 | 0.08 | -0.08 | 0.08 | -0.00 | -0.04 | -0.12 | 0.01 | -0.02 | -0.11 | 0.16 | -0.10 | 0.09 | -0.01 | -0.01 | -0.02 | -0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 3.67 | -5.38 | 3.67 | -5.38 | 2.08 | 0.96 |
| 2013 | 0.37 | 2.68 | -6.40 | 2.68 | -6.40 | 0.73 | -0.27 |
| 2014 | 0.68 | 3.92 | -5.39 | 3.92 | -5.39 | 3.35 | 2.26 |
| 2015 | 0.66 | 3.61 | -4.24 | 3.61 | -4.24 | 1.01 | 0.03 |
| 2016 | 0.21 | 3.53 | -4.46 | 3.53 | -4.46 | 0.89 | -0.13 |
| 2017 | 0.40 | 3.11 | -4.56 | 3.11 | -4.56 | 1.39 | 0.24 |
| 2018 | 0.52 | 2.56 | -6.13 | 2.56 | -6.13 | 1.07 | 0.03 |
| 2019 | -0.30 | 1.79 | -5.70 | 1.79 | -5.70 | 0.12 | -0.64 |
| 2020 | 0.38 | 1.46 | -3.99 | 1.46 | -3.99 | -0.90 | -1.42 |
| 2021 | -1.02 | -1.49 | -7.59 | -1.49 | -7.59 | -1.05 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.26

- Top 1% of name-days: 61% of the gross P&L (28% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 2.48 (return a year 5.83% against 5.61%).
- Against the market: long side 4.23% a year (Sharpe 2.05), short side 1.37% (Sharpe 0.66; positive = its names lagged the market); long share 75%. Raw: long 12.11%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 1.49% | 0.92 | 0.36 |
| mid | 48% | 2.69% | 1.72 | 0.34 |
| high | 25% | 1.42% | 1.08 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.104% | -1.9% | 527 |
| OSTK@2004-01-02 | OSTK | -0.093% | -1.7% | 2109 |
| MLNX@2007-02-08 |  | 0.087% | 1.6% | 2093 |
| GSM@2009-07-30 | GSM | 0.081% | 1.4% | 1742 |
| TGI@2004-01-02 | TGI | -0.081% | -1.4% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.079% | 1.4% | 2478 |
| CONN@2004-01-02 | CONN | 0.070% | 1.2% | 1937 |
| GCO@2004-01-02 | GCO | -0.070% | -1.2% | 2516 |
| CTMX@2015-10-08 | CTMX | -0.063% | -1.1% | 913 |
| WTW@2004-01-02 | WW | -0.063% | -1.1% | 2378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00694 | 151.2% | -1.0494% | -1.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00569 | 92.4% | -0.5259% | -0.9% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | -0.03094 | -16.0% | 0.4965% | 0.9% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | -0.04137 | 11.7% | -0.4825% | -0.9% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.02501 | 18.9% | 0.4727% | 0.8% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | -0.01644 | -27.8% | 0.4568% | 0.8% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00625 | 70.5% | -0.4404% | -0.8% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.01627 | 26.4% | 0.4290% | 0.8% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.02642 | -16.1% | -0.4254% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00247 | 170.8% | -0.4213% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.39 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **65,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
