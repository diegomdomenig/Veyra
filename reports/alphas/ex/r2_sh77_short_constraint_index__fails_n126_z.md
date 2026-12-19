# r2_sh77_short_constraint_index__fails_n126_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), fd_126 in component 1, z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.64 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -136% / 16% / -27% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.96% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.25 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.55 | 0.25 |
| residual Sharpe after momentum and reversal | 0.60 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.36 |
| rank IC x 100 | 0.12 | 0.54 |
| IC t-stat | 1.15 | 3.67 |
| P&L t-stat, gross, unsmoothed | 1.58 | 0.70 |
| Sharpe, gross, best-net half-life | 0.55 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.14 |
| best-net half-life | 5 | 40 |
| style R² | 0.64 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.55 | **0.60** | -0.08 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.55 | 0.58 | -0.08 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.49 | 0.00 | 0.16 | -0.67 | -0.14 | -0.03 | -0.04 | 0.18 | 0.11 | 0.18 | 0.32 | 0.17 | -0.21 | 0.64 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.55 | 0.76% | 0.59% | 4.7% |
| 2 | 0.31 | 0.55 | 0.90% | 0.45% | 3.6% |
| 5 | 0.33 | 0.55 | 0.95% | 0.40% | 3.2% |
| 10 | 0.33 | 0.54 | 0.94% | 0.37% | 2.9% |
| 20 | 0.33 | 0.54 | 0.93% | 0.35% | 2.8% |
| 40 | 0.32 | 0.53 | 0.92% | 0.35% | 2.8% |
| 60 | 0.31 | 0.52 | 0.89% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.78 | 1.48 | 1.81 | 1.45 | 1.72 | 1.44 |
| 2013 | -0.04 | -0.16 | -0.49 | -0.10 | -0.49 | -0.18 | -0.48 |
| 2014 | -0.00 | 2.42 | 2.09 | 2.37 | 1.96 | 2.40 | 2.09 |
| 2015 | -0.10 | 1.81 | 1.50 | 1.82 | 1.44 | 1.86 | 1.57 |
| 2016 | 0.97 | 2.58 | 2.29 | 2.61 | 2.27 | 2.60 | 2.33 |
| 2017 | -0.01 | 0.35 | 0.05 | 0.32 | -0.03 | 0.33 | 0.06 |
| 2018 | -0.16 | -0.03 | -0.36 | 0.06 | -0.33 | -0.14 | -0.44 |
| 2019 | 0.11 | 0.56 | 0.23 | 0.57 | 0.18 | 0.54 | 0.23 |
| 2020 | -0.59 | -1.86 | -2.04 | -1.85 | -2.08 | -1.82 | -1.99 |
| 2021 | 0.63 | 0.73 | 0.58 | 0.67 | 0.49 | 0.75 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.55

- Top 1% of name-days: -136% of the gross P&L (16% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.80% against 1.60%).
- Against the market: long side 0.62% a year (Sharpe 0.50), short side 0.94% (Sharpe 0.36; positive = its names lagged the market); long share 40%. Raw: long 8.49%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 183% | 2.93% | 0.99 | 0.36 |
| mid | -11% | -0.18% | -0.11 | 0.35 |
| high | -71% | -1.15% | -0.62 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.133% | -8.3% | 2501 |
| AVII@2004-01-02 | SRPT | -0.081% | -5.1% | 2328 |
| STRP@2013-08-01 |  | -0.066% | -4.1% | 565 |
| GPRO@2014-06-26 | GPRO | 0.059% | 3.7% | 1244 |
| W@2014-10-02 | W | -0.055% | -3.4% | 1574 |
| SPWRA@2008-09-30 | SPWR | -0.055% | -3.4% | 2331 |
| LCC@2005-09-27 | AAL | -0.054% | -3.3% | 2516 |
| SZI@2004-05-12 | XPO | -0.053% | -3.3% | 2370 |
| ESPR@2013-06-26 | ESPR | 0.050% | 3.1% | 1762 |
| TDOC@2015-07-01 | TDOC | -0.048% | -3.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00216 | 171.6% | -0.3709% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00105 | 281.1% | 0.2961% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00170 | 168.1% | -0.2862% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00130 | 199.7% | -0.2600% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00112 | 230.9% | 0.2586% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00168 | 151.2% | -0.2543% | -1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00227 | 110.5% | -0.2504% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00154 | 130.0% | -0.2002% | -1.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00188 | 97.6% | -0.1832% | -1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00221 | 82.2% | -0.1819% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -126% of the gross P&L (16% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.79% against 1.60%).
- Against the market: long side 0.65% a year (Sharpe 0.51), short side 0.91% (Sharpe 0.34; positive = its names lagged the market); long share 42%. Raw: long 8.52%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 185% | 2.96% | 1.00 | 0.36 |
| mid | -12% | -0.19% | -0.12 | 0.35 |
| high | -73% | -1.17% | -0.63 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.134% | -8.3% | 2501 |
| AVII@2004-01-02 | SRPT | -0.081% | -5.0% | 2328 |
| STRP@2013-08-01 |  | -0.066% | -4.1% | 565 |
| GPRO@2014-06-26 | GPRO | 0.059% | 3.7% | 1244 |
| W@2014-10-02 | W | -0.055% | -3.4% | 1574 |
| SPWRA@2008-09-30 | SPWR | -0.054% | -3.4% | 2331 |
| LCC@2005-09-27 | AAL | -0.053% | -3.3% | 2516 |
| ESPR@2013-06-26 | ESPR | 0.053% | 3.3% | 1762 |
| SZI@2004-05-12 | XPO | -0.052% | -3.3% | 2370 |
| TDOC@2015-07-01 | TDOC | -0.048% | -3.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00215 | 171.6% | -0.3689% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00104 | 281.1% | 0.2924% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00169 | 168.1% | -0.2847% | -1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00134 | 199.7% | -0.2671% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 230.9% | 0.2566% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00169 | 151.2% | -0.2553% | -1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00227 | 110.5% | -0.2514% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00152 | 130.0% | -0.1970% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00195 | 97.6% | -0.1907% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00128 | 146.0% | 0.1862% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.27 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **77,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
