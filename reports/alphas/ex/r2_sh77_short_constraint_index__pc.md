# r2_sh77_short_constraint_index__pc

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; weights from the first principal component of the components over the trailing 504 sessions (refitted every 21), in place of the equal mean.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.11 |
| residual Sharpe after momentum and reversal | 0.53 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.25 |
| rank IC x 100 | 0.14 | 0.61 |
| IC t-stat | 1.31 | 3.33 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.33 |
| Sharpe, gross, best-net half-life | 0.40 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.53** | -0.10 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.32 | 0.38 | -0.10 | 0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.02 | -0.38 | -0.13 | 0.24 | -0.67 | -0.19 | -0.02 | -0.13 | 0.11 | 0.21 | 0.23 | 0.33 | 0.17 | -0.30 | 0.64 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.32 | -0.24% | 0.68% | 5.4% |
| 2 | -0.04 | 0.31 | -0.08% | 0.48% | 3.8% |
| 5 | -0.00 | 0.31 | -0.00% | 0.41% | 3.2% |
| 10 | 0.03 | 0.31 | 0.06% | 0.36% | 2.8% |
| 20 | 0.07 | 0.34 | 0.15% | 0.32% | 2.5% |
| 40 | 0.11 | 0.37 | 0.24% | 0.30% | 2.4% |
| 60 | 0.14 | 0.40 | 0.29% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.15 | 0.16 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.94 | 0.61 | 1.43 | 0.85 | 0.94 | 0.61 |
| 2013 | -0.08 | -0.54 | -0.91 | -0.71 | -1.41 | -0.54 | -0.91 |
| 2014 | 0.00 | 1.43 | 1.05 | 1.06 | 0.38 | 1.43 | 1.05 |
| 2015 | 0.17 | 1.54 | 1.20 | 0.96 | 0.37 | 1.54 | 1.20 |
| 2016 | 0.86 | 3.16 | 2.86 | 3.29 | 2.77 | 3.16 | 2.86 |
| 2017 | 0.03 | 0.40 | 0.07 | 0.47 | -0.08 | 0.40 | 0.07 |
| 2018 | -0.09 | -0.32 | -0.63 | 0.23 | -0.32 | -0.32 | -0.63 |
| 2019 | 0.21 | 0.98 | 0.66 | 1.20 | 0.65 | 0.98 | 0.66 |
| 2020 | -1.03 | -2.09 | -2.26 | -2.26 | -2.53 | -2.09 | -2.26 |
| 2021 | 0.85 | 1.53 | 1.33 | 1.02 | 0.69 | 1.53 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.79% against 0.84%).
- Against the market: long side 0.92% a year (Sharpe 0.70), short side -0.10% (Sharpe -0.10; positive = its names lagged the market); long share 113%. Raw: long 8.79%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 348% | 2.92% | 0.90 | 0.36 |
| mid | -136% | -1.14% | -0.65 | 0.32 |
| high | -112% | -0.94% | -0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | -9.5% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.044% | 5.2% | 1911 |
| GME@2004-01-02 | GME | 0.039% | 4.6% | 2285 |
| CD@2004-01-02 | CAR | -0.038% | -4.5% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.036% | 4.2% | 2517 |
| ATKR@2016-06-10 | ATKR | 0.033% | 3.9% | 1155 |
| IPAR@2004-01-02 | IPAR | 0.033% | 3.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -3.8% | 1532 |
| TWP@2004-01-02 | TREX | -0.032% | -3.8% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.032% | -3.8% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1815% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1721% | 2.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00167 | 83.0% | 0.1381% | 1.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00160 | 84.2% | 0.1349% | 1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00184 | 68.7% | 0.1267% | 1.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00176 | 62.9% | 0.1105% | 1.3% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00148 | 69.6% | 0.1033% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 130.4% | 0.1029% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.1007% | 1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00181 | 55.7% | 0.1006% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.69% against 0.68%).
- Against the market: long side 0.89% a year (Sharpe 0.66), short side -0.25% (Sharpe -0.25; positive = its names lagged the market); long share 139%. Raw: long 8.76%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 405% | 2.77% | 0.87 | 0.35 |
| mid | -164% | -1.12% | -0.71 | 0.32 |
| high | -141% | -0.96% | -0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -10.8% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.035% | 5.0% | 1911 |
| TTEC@2004-01-02 | TTEC | 0.033% | 4.8% | 2517 |
| CD@2004-01-02 | CAR | -0.033% | -4.8% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.031% | -4.5% | 1449 |
| CTRN@2005-05-18 | CTRN | 0.031% | 4.5% | 2517 |
| DAR@2004-01-02 | DAR | 0.029% | 4.3% | 2517 |
| SQ@2015-11-19 | SQ | -0.028% | -4.1% | 1279 |
| AMD@2004-01-02 | AMD | -0.028% | -4.1% | 1532 |
| ATKR@2016-06-10 | ATKR | 0.028% | 4.0% | 1155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1529% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1479% | 2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00081 | 146.0% | 0.1184% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00040 | 281.1% | 0.1128% | 1.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00130 | 84.2% | 0.1092% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00056 | 193.5% | -0.1087% | -1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00169 | 62.9% | 0.1066% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00128 | 83.0% | 0.1065% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 130.4% | 0.1001% | 1.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00083 | 119.6% | 0.0993% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.14 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **76,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
