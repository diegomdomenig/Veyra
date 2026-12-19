# r2_sh77_short_constraint_index__fails_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 16% / -29% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.81 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.23 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.42 | 0.17 |
| residual Sharpe after momentum and reversal | 0.62 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.34 |
| rank IC x 100 | 0.08 | 0.52 |
| IC t-stat | 0.81 | 3.50 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.49 |
| Sharpe, gross, best-net half-life | 0.54 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.62** | -0.08 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.42 | 0.42 | -0.06 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.45 | -0.02 | 0.18 | -0.67 | -0.13 | -0.01 | -0.02 | 0.17 | 0.10 | 0.17 | 0.31 | 0.14 | -0.21 | 0.62 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.42 | 0.25% | 0.68% | 5.4% |
| 2 | 0.15 | 0.43 | 0.43% | 0.51% | 4.0% |
| 5 | 0.20 | 0.45 | 0.57% | 0.44% | 3.5% |
| 10 | 0.25 | 0.48 | 0.69% | 0.40% | 3.2% |
| 20 | 0.30 | 0.52 | 0.83% | 0.36% | 2.9% |
| 40 | 0.32 | 0.54 | 0.90% | 0.35% | 2.8% |
| 60 | 0.33 | 0.54 | 0.91% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.41 | 1.16 | 1.82 | 1.43 | 1.41 | 1.16 |
| 2013 | -0.11 | -0.25 | -0.52 | -0.13 | -0.58 | -0.25 | -0.52 |
| 2014 | -0.01 | 2.51 | 2.24 | 2.54 | 2.07 | 2.51 | 2.24 |
| 2015 | -0.11 | 1.77 | 1.48 | 1.63 | 1.19 | 1.77 | 1.48 |
| 2016 | 0.87 | 2.64 | 2.39 | 2.03 | 1.65 | 2.64 | 2.39 |
| 2017 | -0.04 | 0.22 | -0.05 | 0.12 | -0.27 | 0.22 | -0.05 |
| 2018 | -0.13 | -0.30 | -0.58 | 0.19 | -0.27 | -0.30 | -0.58 |
| 2019 | 0.07 | 0.37 | 0.09 | 0.64 | 0.19 | 0.37 | 0.09 |
| 2020 | -0.63 | -1.84 | -2.01 | -2.21 | -2.46 | -1.84 | -2.01 |
| 2021 | 0.53 | 1.03 | 0.90 | 0.49 | 0.28 | 1.03 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -136% of the gross P&L (16% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.64% against 1.51%).
- Against the market: long side 0.72% a year (Sharpe 0.58), short side 0.77% (Sharpe 0.30; positive = its names lagged the market); long share 48%. Raw: long 8.59%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | 2.93% | 0.99 | 0.37 |
| mid | -23% | -0.34% | -0.21 | 0.34 |
| high | -71% | -1.08% | -0.63 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.142% | -9.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.066% | -4.3% | 2328 |
| STRP@2013-08-01 |  | -0.062% | -4.1% | 565 |
| SZI@2004-05-12 | XPO | -0.060% | -3.9% | 2370 |
| GPRO@2014-06-26 | GPRO | 0.058% | 3.9% | 1244 |
| W@2014-10-02 | W | -0.057% | -3.7% | 1574 |
| PRTA@2012-12-21 | PRTA | 0.055% | 3.7% | 1911 |
| Z@2011-07-20 | Z | -0.055% | -3.7% | 2391 |
| LCC@2005-09-27 | AAL | -0.055% | -3.7% | 2516 |
| X@2004-01-02 | X | -0.054% | -3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00222 | 171.6% | -0.3802% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00131 | 281.1% | 0.3681% | 2.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00255 | 110.5% | -0.2823% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00158 | 168.1% | -0.2653% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00154 | 151.2% | -0.2331% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2016% | -1.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00222 | 86.9% | -0.1931% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00134 | 140.1% | 0.1877% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1810% | 1.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00207 | 82.2% | -0.1703% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -195% of the gross P&L (16% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.35% against 1.18%).
- Against the market: long side 0.58% a year (Sharpe 0.47), short side 0.55% (Sharpe 0.22; positive = its names lagged the market); long share 51%. Raw: long 8.45%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 245% | 2.88% | 0.97 | 0.36 |
| mid | -35% | -0.41% | -0.27 | 0.35 |
| high | -110% | -1.30% | -0.69 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.126% | -10.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.087% | -7.4% | 2328 |
| W@2014-10-02 | W | -0.064% | -5.4% | 1574 |
| SPWRA@2008-09-30 | SPWR | -0.060% | -5.1% | 2331 |
| STRP@2013-08-01 |  | -0.060% | -5.1% | 565 |
| LCC@2005-09-27 | AAL | -0.049% | -4.2% | 2516 |
| GPRO@2014-06-26 | GPRO | 0.049% | 4.2% | 1244 |
| SZI@2004-05-12 | XPO | -0.049% | -4.2% | 2370 |
| ESPR@2013-06-26 | ESPR | 0.045% | 3.8% | 1762 |
| CWEI@2004-01-02 |  | -0.045% | -3.8% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00180 | 171.6% | -0.3081% | -2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00172 | 168.1% | -0.2891% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00099 | 281.1% | 0.2790% | 2.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00229 | 110.5% | -0.2528% | -2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00165 | 151.2% | -0.2494% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00122 | 199.7% | -0.2438% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00103 | 230.9% | 0.2369% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00239 | 97.6% | -0.2334% | -2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2158% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00148 | 130.0% | -0.1929% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.23 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **76,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
