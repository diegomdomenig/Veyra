# r2_sh77_short_constraint_index__fails_n126

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), fd_126 in component 1, rank.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.16 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.15 |
| residual Sharpe after momentum and reversal | 0.52 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.25 |
| rank IC x 100 | 0.17 | 0.57 |
| IC t-stat | 1.65 | 3.33 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.43 |
| Sharpe, gross, best-net half-life | 0.42 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.52** | -0.09 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.44 | 0.52 | -0.09 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.05 | -0.40 | -0.11 | 0.23 | -0.69 | -0.20 | 0.01 | -0.11 | 0.12 | 0.20 | 0.22 | 0.33 | 0.17 | -0.29 | 0.66 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.44 | 0.11% | 0.53% | 4.2% |
| 2 | 0.10 | 0.43 | 0.21% | 0.41% | 3.2% |
| 5 | 0.12 | 0.43 | 0.24% | 0.36% | 2.9% |
| 10 | 0.12 | 0.41 | 0.25% | 0.33% | 2.6% |
| 20 | 0.13 | 0.41 | 0.26% | 0.31% | 2.5% |
| 40 | 0.14 | 0.42 | 0.29% | 0.30% | 2.4% |
| 60 | 0.15 | 0.42 | 0.31% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.48 | 0.99 | 1.48 | 0.99 | 1.05 | 0.70 |
| 2013 | -0.02 | -0.53 | -1.08 | -0.53 | -1.08 | -0.45 | -0.82 |
| 2014 | 0.00 | 1.09 | 0.55 | 1.09 | 0.55 | 1.38 | 1.01 |
| 2015 | 0.23 | 1.15 | 0.68 | 1.15 | 0.68 | 1.46 | 1.13 |
| 2016 | 0.86 | 3.41 | 3.00 | 3.41 | 3.00 | 3.12 | 2.83 |
| 2017 | 0.09 | 0.65 | 0.18 | 0.65 | 0.18 | 0.39 | 0.06 |
| 2018 | -0.11 | 0.04 | -0.44 | 0.04 | -0.44 | -0.42 | -0.75 |
| 2019 | 0.20 | 1.02 | 0.54 | 1.02 | 0.54 | 0.63 | 0.29 |
| 2020 | -0.85 | -2.04 | -2.29 | -2.04 | -2.29 | -1.84 | -2.02 |
| 2021 | 0.73 | 0.84 | 0.54 | 0.84 | 0.54 | 1.32 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 19% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.91% against 0.89%).
- Against the market: long side 0.76% a year (Sharpe 0.62), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 8.64%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 292% | 2.58% | 0.95 | 0.35 |
| mid | -89% | -0.78% | -0.60 | 0.33 |
| high | -103% | -0.91% | -0.67 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.063% | -7.1% | 2501 |
| MGNX@2013-10-10 | MGNX | 0.041% | 4.6% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.037% | 4.1% | 1911 |
| CD@2004-01-02 | CAR | -0.034% | -3.8% | 2517 |
| SZI@2004-05-12 | XPO | -0.029% | -3.3% | 2370 |
| CTRN@2005-05-18 | CTRN | 0.028% | 3.2% | 2490 |
| SQ@2015-11-19 | SQ | -0.028% | -3.2% | 1279 |
| DAR@2004-01-02 | DAR | 0.028% | 3.2% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.028% | -3.2% | 1449 |
| TTEC@2004-01-02 | TTEC | 0.028% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2235% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00149 | 146.0% | 0.2177% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1731% | -2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00126 | 130.4% | 0.1642% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00046 | 281.1% | 0.1293% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1210% | -1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00134 | 83.0% | 0.1110% | 1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00128 | 84.2% | 0.1082% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1068% | 1.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00112 | -89.9% | -0.1010% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.22 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **77,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
