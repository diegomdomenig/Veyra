# r2_sh77_short_constraint_index

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the catalogue's index (all six components where available), rank.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.10 |
| residual Sharpe after momentum and reversal | 0.51 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.24 |
| rank IC x 100 | 0.13 | 0.59 |
| IC t-stat | 1.25 | 3.24 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.28 |
| Sharpe, gross, best-net half-life | 0.38 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.51** | -0.10 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.36 | -0.10 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | -0.02 | -0.38 | -0.13 | 0.24 | -0.67 | -0.19 | -0.02 | -0.13 | 0.10 | 0.21 | 0.23 | 0.32 | 0.17 | -0.30 | 0.64 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.31 | -0.29% | 0.70% | 5.6% |
| 2 | -0.06 | 0.30 | -0.12% | 0.50% | 3.9% |
| 5 | -0.02 | 0.29 | -0.04% | 0.41% | 3.3% |
| 10 | 0.01 | 0.30 | 0.03% | 0.36% | 2.9% |
| 20 | 0.05 | 0.33 | 0.12% | 0.32% | 2.6% |
| 40 | 0.10 | 0.36 | 0.21% | 0.30% | 2.4% |
| 60 | 0.12 | 0.38 | 0.26% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.14 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 0.97 | 0.63 | 1.46 | 0.87 | 0.97 | 0.63 |
| 2013 | -0.08 | -0.54 | -0.91 | -0.74 | -1.46 | -0.54 | -0.91 |
| 2014 | 0.00 | 1.42 | 1.04 | 1.03 | 0.33 | 1.42 | 1.04 |
| 2015 | 0.17 | 1.56 | 1.21 | 0.94 | 0.33 | 1.56 | 1.21 |
| 2016 | 0.86 | 3.16 | 2.86 | 3.30 | 2.76 | 3.16 | 2.86 |
| 2017 | 0.03 | 0.41 | 0.07 | 0.45 | -0.12 | 0.41 | 0.07 |
| 2018 | -0.17 | -0.47 | -0.77 | 0.17 | -0.38 | -0.47 | -0.77 |
| 2019 | 0.22 | 1.01 | 0.68 | 1.23 | 0.66 | 1.01 | 0.68 |
| 2020 | -1.03 | -2.11 | -2.28 | -2.28 | -2.55 | -2.11 | -2.28 |
| 2021 | 0.86 | 1.53 | 1.33 | 1.02 | 0.68 | 1.53 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.75% against 0.81%).
- Against the market: long side 0.91% a year (Sharpe 0.69), short side -0.13% (Sharpe -0.13; positive = its names lagged the market); long share 116%. Raw: long 8.79%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 362% | 2.92% | 0.89 | 0.36 |
| mid | -142% | -1.15% | -0.64 | 0.32 |
| high | -119% | -0.96% | -0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | -9.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.043% | 5.4% | 1911 |
| GME@2004-01-02 | GME | 0.038% | 4.7% | 2285 |
| CD@2004-01-02 | CAR | -0.037% | -4.6% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.036% | 4.4% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.034% | 4.2% | 2517 |
| ATKR@2016-06-10 | ATKR | 0.033% | 4.1% | 1155 |
| TWP@2004-01-02 | TREX | -0.033% | -4.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -4.0% | 1532 |
| SEDG@2015-03-26 | SEDG | -0.031% | -3.9% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1791% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1712% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00166 | 83.0% | 0.1380% | 1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00161 | 84.2% | 0.1352% | 1.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00189 | 68.7% | 0.1296% | 1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00177 | 62.9% | 0.1114% | 1.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00152 | 69.6% | 0.1057% | 1.3% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00184 | 55.7% | 0.1023% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00072 | 140.1% | 0.1011% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 130.4% | 0.0967% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.66% against 0.66%).
- Against the market: long side 0.89% a year (Sharpe 0.66), short side -0.28% (Sharpe -0.28; positive = its names lagged the market); long share 145%. Raw: long 8.77%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 424% | 2.80% | 0.87 | 0.35 |
| mid | -175% | -1.15% | -0.71 | 0.32 |
| high | -149% | -0.98% | -0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -11.2% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.034% | 5.2% | 1911 |
| CD@2004-01-02 | CAR | -0.033% | -4.9% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.031% | 4.8% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.031% | -4.6% | 1449 |
| CTRN@2005-05-18 | CTRN | 0.031% | 4.6% | 2517 |
| DAR@2004-01-02 | DAR | 0.030% | 4.5% | 2517 |
| SQ@2015-11-19 | SQ | -0.029% | -4.4% | 1279 |
| AMD@2004-01-02 | AMD | -0.028% | -4.3% | 1532 |
| TWP@2004-01-02 | TREX | -0.028% | -4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1470% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00060 | 230.9% | 0.1382% | 2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00078 | 146.0% | 0.1138% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00040 | 281.1% | 0.1118% | 1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00130 | 84.2% | 0.1094% | 1.7% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00170 | 62.9% | 0.1070% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00128 | 83.0% | 0.1059% | 1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00151 | 68.7% | 0.1038% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00053 | 193.5% | -0.1034% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00083 | 119.6% | 0.0990% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.14 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **75,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
