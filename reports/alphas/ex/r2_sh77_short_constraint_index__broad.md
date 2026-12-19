# r2_sh77_short_constraint_index__broad

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the index with the broader flags: components 1, 2, 4, 6, the near-threshold flag (8) and the young flag under 504 sessions (7).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.10 |
| residual Sharpe after momentum and reversal | 0.50 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.23 |
| rank IC x 100 | 0.11 | 0.57 |
| IC t-stat | 1.00 | 3.10 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.27 |
| Sharpe, gross, best-net half-life | 0.35 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.50** | -0.11 | -0.03 | 0.06 |
| unsmoothed (h0) | 0.30 | 0.37 | -0.11 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.03 | -0.39 | -0.13 | 0.24 | -0.66 | -0.21 | -0.00 | -0.16 | 0.11 | 0.22 | 0.24 | 0.33 | 0.18 | -0.31 | 0.65 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.30 | -0.29% | 0.70% | 5.6% |
| 2 | -0.06 | 0.28 | -0.13% | 0.49% | 3.9% |
| 5 | -0.02 | 0.28 | -0.05% | 0.41% | 3.3% |
| 10 | 0.01 | 0.29 | 0.01% | 0.36% | 2.9% |
| 20 | 0.04 | 0.31 | 0.09% | 0.32% | 2.6% |
| 40 | 0.07 | 0.33 | 0.16% | 0.30% | 2.4% |
| 60 | 0.10 | 0.35 | 0.21% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.13 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.94 | 0.60 | 1.48 | 0.89 | 0.94 | 0.60 |
| 2013 | -0.16 | -1.01 | -1.38 | -0.97 | -1.69 | -1.01 | -1.38 |
| 2014 | -0.04 | 0.87 | 0.50 | 0.69 | 0.02 | 0.87 | 0.50 |
| 2015 | 0.13 | 1.53 | 1.21 | 0.95 | 0.39 | 1.53 | 1.21 |
| 2016 | 0.84 | 3.23 | 2.94 | 3.28 | 2.75 | 3.23 | 2.94 |
| 2017 | -0.03 | 0.15 | -0.18 | 0.31 | -0.26 | 0.15 | -0.18 |
| 2018 | -0.11 | -0.16 | -0.47 | 0.49 | -0.07 | -0.16 | -0.47 |
| 2019 | 0.22 | 0.97 | 0.63 | 1.25 | 0.68 | 0.97 | 0.63 |
| 2020 | -1.03 | -2.03 | -2.20 | -2.23 | -2.50 | -2.03 | -2.20 |
| 2021 | 0.83 | 1.56 | 1.36 | 1.04 | 0.71 | 1.56 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.72% against 0.75%).
- Against the market: long side 0.94% a year (Sharpe 0.71), short side -0.21% (Sharpe -0.20; positive = its names lagged the market); long share 128%. Raw: long 8.81%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 385% | 2.90% | 0.91 | 0.36 |
| mid | -162% | -1.22% | -0.67 | 0.32 |
| high | -123% | -0.93% | -0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.075% | -10.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.042% | 5.5% | 1911 |
| GME@2004-01-02 | GME | 0.038% | 5.1% | 2285 |
| CD@2004-01-02 | CAR | -0.037% | -4.8% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.036% | 4.8% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.034% | 4.5% | 2517 |
| SQ@2015-11-19 | SQ | -0.033% | -4.4% | 1279 |
| TWP@2004-01-02 | TREX | -0.032% | -4.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.031% | -4.1% | 1532 |
| SEDG@2015-03-26 | SEDG | -0.030% | -4.0% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1706% | -2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00168 | 83.0% | 0.1391% | 1.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00159 | 84.2% | 0.1337% | 1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00085 | 140.1% | 0.1187% | 1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00176 | 62.9% | 0.1107% | 1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1098% | -1.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00192 | 55.7% | 0.1066% | 1.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00153 | 69.6% | 0.1065% | 1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 130.4% | 0.0996% | 1.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00133 | 74.6% | 0.0990% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 34% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.68% against 0.66%).
- Against the market: long side 0.89% a year (Sharpe 0.66), short side -0.28% (Sharpe -0.27; positive = its names lagged the market); long share 145%. Raw: long 8.77%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 420% | 2.76% | 0.87 | 0.35 |
| mid | -173% | -1.14% | -0.70 | 0.32 |
| high | -147% | -0.96% | -0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.072% | -11.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.035% | 5.4% | 1911 |
| CD@2004-01-02 | CAR | -0.032% | -4.9% | 2517 |
| TTEC@2004-01-02 | TTEC | 0.032% | 4.8% | 2517 |
| SQ@2015-11-19 | SQ | -0.032% | -4.8% | 1279 |
| CTRN@2005-05-18 | CTRN | 0.030% | 4.6% | 2517 |
| DAR@2004-01-02 | DAR | 0.029% | 4.5% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.029% | -4.4% | 1449 |
| IPAR@2004-01-02 | IPAR | 0.027% | 4.1% | 2517 |
| AMD@2004-01-02 | AMD | -0.027% | -4.1% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1485% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1401% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1200% | 1.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00127 | 84.2% | 0.1069% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00129 | 83.0% | 0.1069% | 1.6% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00169 | 62.9% | 0.1065% | 1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1010% | 1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00089 | 110.5% | -0.0986% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00050 | 193.5% | -0.0974% | -1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00035 | 281.1% | -0.0971% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.14 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **77,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
