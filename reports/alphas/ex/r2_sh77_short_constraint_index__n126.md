# r2_sh77_short_constraint_index__n126

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; components 1 and 4 on fd_126 (the day count over 126 dates, SH60's best window) in place of fd_42.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.11 |
| residual Sharpe after momentum and reversal | 0.48 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.24 |
| rank IC x 100 | 0.15 | 0.59 |
| IC t-stat | 1.46 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.31 |
| Sharpe, gross, best-net half-life | 0.34 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.48** | -0.10 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.32 | 0.39 | -0.10 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.02 | -0.39 | -0.13 | 0.24 | -0.67 | -0.19 | -0.01 | -0.13 | 0.11 | 0.21 | 0.23 | 0.33 | 0.17 | -0.30 | 0.65 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.32 | -0.38% | 0.80% | 6.4% |
| 2 | -0.07 | 0.30 | -0.15% | 0.54% | 4.3% |
| 5 | -0.05 | 0.28 | -0.10% | 0.44% | 3.5% |
| 10 | -0.03 | 0.27 | -0.06% | 0.38% | 3.0% |
| 20 | 0.00 | 0.28 | 0.01% | 0.33% | 2.6% |
| 40 | 0.05 | 0.32 | 0.11% | 0.31% | 2.4% |
| 60 | 0.08 | 0.34 | 0.17% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 | 0.13 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.90 | 0.52 | 1.09 | 0.39 | 0.90 | 0.52 |
| 2013 | -0.11 | -0.61 | -0.99 | -0.73 | -1.62 | -0.61 | -0.99 |
| 2014 | -0.09 | 1.30 | 0.91 | 0.59 | -0.20 | 1.30 | 0.91 |
| 2015 | 0.15 | 1.66 | 1.31 | 0.86 | 0.18 | 1.66 | 1.31 |
| 2016 | 0.92 | 3.00 | 2.70 | 3.53 | 2.90 | 3.00 | 2.70 |
| 2017 | 0.09 | 0.30 | -0.04 | 0.49 | -0.15 | 0.30 | -0.04 |
| 2018 | -0.08 | -0.47 | -0.78 | 0.18 | -0.41 | -0.47 | -0.78 |
| 2019 | 0.22 | 0.78 | 0.46 | 1.29 | 0.67 | 0.78 | 0.46 |
| 2020 | -0.96 | -2.02 | -2.19 | -2.13 | -2.43 | -2.02 | -2.19 |
| 2021 | 0.91 | 1.51 | 1.31 | 1.11 | 0.74 | 1.51 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.68% against 0.72%).
- Against the market: long side 0.84% a year (Sharpe 0.64), short side -0.14% (Sharpe -0.14; positive = its names lagged the market); long share 120%. Raw: long 8.71%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 393% | 2.83% | 0.88 | 0.36 |
| mid | -154% | -1.11% | -0.64 | 0.32 |
| high | -139% | -1.00% | -0.71 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.081% | -11.2% | 2501 |
| PRTA@2012-12-21 | PRTA | 0.046% | 6.4% | 1911 |
| CD@2004-01-02 | CAR | -0.036% | -5.0% | 2517 |
| GME@2004-01-02 | GME | 0.034% | 4.8% | 2285 |
| TTEC@2004-01-02 | TTEC | 0.034% | 4.8% | 2517 |
| TWP@2004-01-02 | TREX | -0.033% | -4.6% | 2512 |
| ATKR@2016-06-10 | ATKR | 0.033% | 4.6% | 1155 |
| IPAR@2004-01-02 | IPAR | 0.032% | 4.4% | 2490 |
| AMD@2004-01-02 | AMD | -0.032% | -4.4% | 1532 |
| SEDG@2015-03-26 | SEDG | -0.031% | -4.3% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00070 | 281.1% | 0.1981% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1824% | -2.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00156 | 84.2% | 0.1317% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00158 | 83.0% | 0.1309% | 1.8% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00190 | 68.7% | 0.1306% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1231% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00174 | 62.9% | 0.1095% | 1.5% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00151 | 69.6% | 0.1052% | 1.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00185 | 55.7% | 0.1029% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 130.4% | 0.1015% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.65% against 0.67%).
- Against the market: long side 0.86% a year (Sharpe 0.65), short side -0.22% (Sharpe -0.22; positive = its names lagged the market); long share 135%. Raw: long 8.74%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 408% | 2.75% | 0.89 | 0.35 |
| mid | -157% | -1.06% | -0.69 | 0.32 |
| high | -151% | -1.02% | -0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.072% | -10.6% | 2501 |
| PRTA@2012-12-21 | PRTA | 0.038% | 5.6% | 1911 |
| CTRN@2005-05-18 | CTRN | 0.031% | 4.7% | 2490 |
| TTEC@2004-01-02 | TTEC | 0.031% | 4.6% | 2517 |
| CD@2004-01-02 | CAR | -0.030% | -4.5% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.030% | -4.4% | 1449 |
| SQ@2015-11-19 | SQ | -0.029% | -4.3% | 1279 |
| MGNX@2013-10-10 | MGNX | 0.028% | 4.2% | 1742 |
| AMD@2004-01-02 | AMD | -0.028% | -4.1% | 1532 |
| ROG@2004-01-02 | ROG | 0.028% | 4.1% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1620% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1563% | 2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1246% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1244% | 1.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00127 | 84.2% | 0.1069% | 1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00167 | 62.9% | 0.1054% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 130.4% | 0.1051% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00126 | 83.0% | 0.1042% | 1.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00151 | 68.7% | 0.1037% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00083 | 119.6% | 0.0996% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.17 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **76,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
