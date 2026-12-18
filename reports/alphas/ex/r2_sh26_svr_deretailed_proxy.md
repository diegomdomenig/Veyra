# r2_sh26_svr_deretailed_proxy

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10 (the catalogue's expected best), rank transform.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.56 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 14% / -22% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.29 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.20 |
| residual Sharpe after momentum and reversal | 0.29 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.43 |
| rank IC x 100 | -0.04 | -0.05 |
| IC t-stat | -0.79 | -0.84 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.63 |
| Sharpe, gross, best-net half-life | 0.37 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.38 | **0.29** | 0.04 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.27 | 0.26 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.19 | 0.01 | 0.03 | -0.01 | 0.02 | 0.12 | -0.12 | 0.04 | 0.06 | -0.10 | -0.10 | -0.10 | -0.04 | 0.08 | 0.09 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 0.27 | -2.99% | 3.01% | 23.9% |
| 2 | -1.84 | 0.21 | -1.89% | 1.86% | 14.8% |
| 5 | -1.29 | 0.29 | -1.38% | 1.44% | 11.4% |
| 10 | -0.94 | 0.34 | -1.05% | 1.17% | 9.3% |
| 20 | -0.70 | 0.34 | -0.83% | 0.98% | 7.8% |
| 40 | -0.47 | 0.38 | -0.61% | 0.86% | 6.8% |
| 60 | -0.37 | 0.37 | -0.53% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.06 | -0.05 | -0.02 | -0.00 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.06 | 0.06 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.07 | -1.16 | -0.12 | -4.07 | -0.35 | -1.35 |
| 2013 | 0.26 | 1.02 | -0.08 | 1.36 | -3.33 | 0.71 | -0.22 |
| 2014 | 0.53 | 2.43 | 1.45 | 2.93 | -0.83 | 2.29 | 1.44 |
| 2015 | 0.24 | 0.21 | -0.81 | 1.00 | -2.37 | 0.31 | -0.61 |
| 2016 | -0.17 | -0.59 | -1.48 | 0.14 | -3.15 | -0.57 | -1.37 |
| 2017 | 0.12 | 0.04 | -1.02 | 1.07 | -2.67 | 0.15 | -0.80 |
| 2018 | -0.44 | 0.53 | -0.44 | -0.45 | -3.66 | 0.60 | -0.26 |
| 2019 | -0.27 | 0.03 | -0.84 | -2.02 | -5.07 | 0.27 | -0.50 |
| 2020 | 0.02 | 0.94 | 0.42 | 0.93 | -1.25 | 0.93 | 0.46 |
| 2021 | -0.33 | -0.72 | -1.44 | -1.54 | -4.33 | -0.68 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.38

- Top 1% of name-days: -27% of the gross P&L (14% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 0.70% against 0.49%).
- Against the market: long side 0.68% a year (Sharpe 0.84), short side -0.18% (Sharpe -0.22; positive = its names lagged the market); long share 137%. Raw: long 8.54%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.21% | -0.26 | 0.33 |
| mid | 88% | 0.43% | 0.53 | 0.33 |
| high | 55% | 0.27% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.053% | -10.8% | 1535 |
| MRTX@2013-07-15 | MRTX | -0.045% | -9.1% | 1034 |
| CLR@2007-05-15 | CLR | -0.043% | -8.8% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.037% | 7.5% | 868 |
| ACAD@2004-05-27 | ACAD | -0.036% | -7.3% | 2206 |
| NBR@2004-01-02 | NBR | 0.036% | 7.2% | 2039 |
| IRBT@2005-11-09 | IRBT | -0.032% | -6.6% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.031% | -6.3% | 1912 |
| HEES@2006-01-31 | HEES | 0.031% | 6.3% | 2373 |
| X@2004-01-02 | X | 0.031% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00102 | 295.4% | -0.3009% | -6.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00417 | 64.4% | -0.2683% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00123 | 193.5% | -0.2382% | -4.9% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00377 | 50.7% | -0.1913% | -3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1861% | -3.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00194 | 92.4% | -0.1792% | -3.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00181 | 95.9% | -0.1736% | -3.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00145 | 114.4% | 0.1654% | 3.4% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.00333 | 47.1% | -0.1572% | -3.2% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00169 | 86.9% | -0.1466% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.46% against 0.27%).
- Against the market: long side 0.52% a year (Sharpe 0.80), short side -0.26% (Sharpe -0.40; positive = its names lagged the market); long share 201%. Raw: long 8.40%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.04% | -0.05 | 0.33 |
| mid | 59% | 0.16% | 0.24 | 0.33 |
| high | 55% | 0.15% | 0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.045% | -16.6% | 1535 |
| YELL@2004-01-02 | YRCW | -0.037% | -13.9% | 1347 |
| HP@2004-01-02 | HP | 0.035% | 12.9% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.030% | -11.0% | 1703 |
| HEES@2006-01-31 | HEES | 0.029% | 10.7% | 2373 |
| ICPT@2012-10-11 | ICPT | 0.029% | 10.6% | 1975 |
| CTMX@2015-10-08 | CTMX | -0.026% | -9.7% | 907 |
| MNTA@2004-06-22 |  | -0.026% | -9.7% | 2206 |
| IIVI@2004-01-02 | IIVI | 0.026% | 9.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.025% | 9.4% | 861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2612% | -9.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.2001% | -7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00100 | 146.0% | -0.1458% | -5.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1275% | -4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1243% | -4.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1160% | -4.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1150% | 4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 130.4% | -0.1060% | -3.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00098 | 101.1% | 0.0994% | 3.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00106 | 92.4% | -0.0976% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.03 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **63,653**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
