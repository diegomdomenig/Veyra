# r2_sh77_short_constraint_index__small

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the catalogue's index, the less liquid half only (63-session dollar volume through t-1; gated; catalogue: stronger in half S).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.72 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.41 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.59 | 0.36 |
| residual Sharpe after momentum and reversal | 0.72 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.49 |
| rank IC x 100 | 0.15 | 0.35 |
| IC t-stat | 1.71 | 3.13 |
| P&L t-stat, gross, unsmoothed | 1.73 | 1.04 |
| Sharpe, gross, best-net half-life | 0.60 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 40 | 60 |
| style R² | 0.52 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.72** | -0.10 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.59 | 0.65 | -0.10 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.01 | -0.40 | -0.06 | 0.13 | -0.58 | -0.16 | -0.01 | -0.11 | 0.11 | 0.20 | 0.24 | 0.32 | 0.18 | -0.29 | 0.52 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.59 | 0.40% | 0.78% | 6.2% |
| 2 | 0.22 | 0.55 | 0.54% | 0.55% | 4.4% |
| 5 | 0.27 | 0.57 | 0.66% | 0.46% | 3.6% |
| 10 | 0.32 | 0.59 | 0.77% | 0.40% | 3.2% |
| 20 | 0.35 | 0.60 | 0.84% | 0.36% | 2.8% |
| 40 | 0.36 | 0.60 | 0.87% | 0.33% | 2.6% |
| 60 | 0.36 | 0.60 | 0.85% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.13 | 0.14 | 0.13 | 0.14 | 0.12 | 0.13 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.16 | 0.17 | 0.17 | 0.18 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.44 | 2.11 | 2.57 | 1.98 | 2.44 | 2.11 |
| 2013 | 0.23 | 0.58 | 0.25 | 0.23 | -0.43 | 0.58 | 0.25 |
| 2014 | 0.04 | 0.94 | 0.61 | 1.24 | 0.64 | 0.94 | 0.61 |
| 2015 | 0.17 | 1.19 | 0.90 | 0.32 | -0.17 | 1.19 | 0.90 |
| 2016 | 0.73 | 3.26 | 2.99 | 3.65 | 3.17 | 3.26 | 2.99 |
| 2017 | 0.04 | 0.44 | 0.14 | 0.49 | -0.01 | 0.44 | 0.14 |
| 2018 | -0.12 | -0.27 | -0.56 | 0.07 | -0.42 | -0.27 | -0.56 |
| 2019 | 0.12 | 1.56 | 1.24 | 1.90 | 1.36 | 1.56 | 1.24 |
| 2020 | -0.73 | -2.00 | -2.17 | -2.18 | -2.45 | -2.00 | -2.17 |
| 2021 | 0.47 | 1.16 | 0.99 | 1.10 | 0.78 | 1.16 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.45% against 1.45%).
- Against the market: long side 1.24% a year (Sharpe 0.51), short side 0.19% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 9.11%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 227% | 3.29% | 0.98 | 0.65 |
| mid | -129% | -1.86% | -0.70 | 0.34 |
| high | 2% | 0.02% | 0.15 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.085% | 5.8% | 1910 |
| TTEC@2004-01-02 | TTEC | 0.064% | 4.4% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.064% | 4.4% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.056% | -3.9% | 945 |
| CTRN@2005-05-18 | CTRN | 0.055% | 3.8% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.051% | 3.6% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.051% | 3.5% | 1909 |
| ATKR@2016-06-10 | ATKR | 0.051% | 3.5% | 1154 |
| GHQ@2008-03-20 | IRDM | -0.050% | -3.5% | 2517 |
| WD@2010-12-15 | WD | 0.050% | 3.5% | 1615 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00171 | 171.6% | -0.2936% | -2.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00302 | 84.2% | 0.2542% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00274 | 83.0% | 0.2272% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00181 | 112.4% | -0.2037% | -1.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00154 | 130.4% | 0.2008% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1965% | 1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00063 | 281.1% | 0.1771% | 1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00318 | 55.7% | 0.1770% | 1.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00250 | 69.6% | 0.1740% | 1.2% |  |
| 2017-04-11 | SALE@2013-07-19 | SALE | 0.00357 | 48.4% | 0.1728% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.47% against 1.43%).
- Against the market: long side 1.26% a year (Sharpe 0.49), short side 0.16% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 9.13%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 237% | 3.40% | 0.97 | 0.66 |
| mid | -137% | -1.97% | -0.71 | 0.34 |
| high | 0% | 0.00% | 0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.069% | 4.8% | 1907 |
| GHQ@2008-03-20 | IRDM | -0.062% | -4.3% | 2458 |
| CTRN@2005-05-18 | CTRN | 0.058% | 4.1% | 2517 |
| ROG@2004-01-02 | ROG | 0.058% | 4.0% | 2428 |
| TTEC@2004-01-02 | TTEC | 0.056% | 3.9% | 2517 |
| IPAR@2004-01-02 | IPAR | 0.055% | 3.8% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.051% | -3.6% | 485 |
| RUN@2015-08-05 | RUN | -0.050% | -3.5% | 795 |
| DAR@2004-01-02 | DAR | 0.050% | 3.5% | 1918 |
| TRUP@2014-07-18 | TRUP | -0.049% | -3.4% | 805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00177 | 171.6% | -0.3029% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 230.9% | 0.2917% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2194% | -1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00260 | 84.2% | 0.2188% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2100% | 1.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 130.4% | 0.2090% | 1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00250 | 83.0% | 0.2076% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00168 | 119.6% | 0.2010% | 1.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00287 | 62.9% | 0.1805% | 1.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00156 | 110.5% | -0.1721% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.13 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **76,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
