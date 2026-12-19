# r2_sh77_short_constraint_index__c4_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 4 alone (shorting fell while fails were present), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 17% / -21% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.12 |
| residual Sharpe after momentum and reversal | 0.70 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.59 |
| rank IC x 100 | -0.13 | -0.01 |
| IC t-stat | -0.90 | -0.07 |
| P&L t-stat, gross, unsmoothed | 0.21 | 0.38 |
| Sharpe, gross, best-net half-life | 0.65 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.70** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.11 | -0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.05 | -0.26 | -0.09 | 0.16 | -0.44 | -0.07 | -0.01 | -0.03 | 0.03 | 0.09 | 0.13 | 0.21 | 0.08 | -0.18 | 0.29 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.07 | -2.12% | 2.04% | 16.2% |
| 2 | -0.63 | -0.03 | -1.61% | 1.29% | 10.2% |
| 5 | -0.49 | 0.01 | -1.24% | 1.01% | 8.0% |
| 10 | -0.25 | 0.18 | -0.63% | 0.81% | 6.4% |
| 20 | 0.05 | 0.42 | 0.12% | 0.64% | 5.0% |
| 40 | 0.27 | 0.59 | 0.65% | 0.51% | 4.1% |
| 60 | 0.35 | 0.65 | 0.86% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.12 | -0.12 | -0.12 | -0.17 | -0.17 | -0.16 | -0.14 | -0.13 | -0.12 | -0.15 | -0.19 | -0.22 | -0.21 | -0.19 | -0.18 | -0.18 | -0.19 | -0.16 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 2.12 | 1.81 | 0.20 | -0.81 | 2.12 | 1.81 |
| 2013 | 0.41 | 0.08 | -0.26 | -0.81 | -1.86 | 0.08 | -0.26 |
| 2014 | -0.65 | 1.17 | 0.83 | 0.08 | -1.00 | 1.17 | 0.83 |
| 2015 | -0.20 | 2.07 | 1.75 | 0.45 | -0.44 | 2.07 | 1.75 |
| 2016 | 0.68 | 2.07 | 1.75 | 1.96 | 1.02 | 2.07 | 1.75 |
| 2017 | -0.56 | 0.05 | -0.27 | -0.78 | -1.60 | 0.05 | -0.27 |
| 2018 | 0.16 | -0.32 | -0.66 | 1.35 | 0.47 | -0.32 | -0.66 |
| 2019 | -0.14 | 1.89 | 1.53 | 1.50 | 0.58 | 1.89 | 1.53 |
| 2020 | -0.35 | -1.86 | -2.08 | -1.69 | -2.41 | -1.86 | -2.08 |
| 2021 | -0.47 | 1.00 | 0.74 | -0.92 | -1.72 | 1.00 | 0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -65% of the gross P&L (17% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.48% against 1.57%).
- Against the market: long side 1.17% a year (Sharpe 0.53), short side 0.39% (Sharpe 0.16; positive = its names lagged the market); long share 75%. Raw: long 9.04%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 166% | 2.61% | 1.00 | 0.63 |
| mid | -66% | -1.04% | -0.53 | 0.36 |
| high | -0% | -0.00% | -0.02 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | -0.102% | -6.5% | 1867 |
| ITCI@2014-01-31 | ITCI | -0.096% | -6.1% | 1594 |
| ESPR@2013-06-26 | ESPR | 0.096% | 6.1% | 1761 |
| OSTK@2004-01-02 | OSTK | -0.081% | -5.1% | 1885 |
| CYRX@2015-07-24 | CYRX | -0.074% | -4.7% | 587 |
| PRTA@2012-12-21 | PRTA | 0.073% | 4.6% | 1910 |
| RUBI@2014-04-02 | MGNI | -0.073% | -4.6% | 942 |
| FTSV@2018-06-28 |  | -0.069% | -4.4% | 61 |
| DBD@2004-01-02 | DBD | 0.068% | 4.3% | 1931 |
| PAMT@2012-03-22 | HEAR | -0.067% | -4.2% | 786 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00929 | 86.9% | -0.8070% | -5.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00776 | 76.3% | -0.5924% | -3.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00438 | 130.0% | -0.5696% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00173 | 281.1% | 0.4870% | 3.1% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00672 | 61.9% | -0.4159% | -2.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00428 | -87.3% | 0.3734% | 2.4% | yes |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00239 | 145.0% | 0.3458% | 2.2% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00860 | 37.0% | -0.3183% | -2.0% |  |
| 2014-07-09 | GIMO@2013-06-12 | GIMO | -0.00980 | -32.4% | 0.3175% | 2.0% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.00875 | -36.0% | 0.3147% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -2028% of the gross P&L (19% of the absolute contributions); top 10 names: -212%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against 0.17%).
- Against the market: long side 0.15% a year (Sharpe 0.06), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 91%. Raw: long 8.03%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1161% | 1.95% | 0.75 | 0.63 |
| mid | -1050% | -1.76% | -0.87 | 0.37 |
| high | -11% | -0.02% | -0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | -0.106% | -62.9% | 960 |
| ESPR@2013-06-26 | ESPR | 0.105% | 62.5% | 1204 |
| ITCI@2014-01-31 | ITCI | -0.101% | -59.9% | 1410 |
| BCEI@2011-12-15 |  | -0.094% | -56.0% | 1133 |
| ASPS@2009-08-10 | ASPS | 0.091% | 54.0% | 1912 |
| IMGN@2004-01-02 | IMGN | -0.085% | -50.7% | 1469 |
| PTCT@2013-06-20 | PTCT | -0.083% | -49.6% | 1203 |
| GHQ@2008-03-20 | IRDM | -0.083% | -49.6% | 2458 |
| ECYT@2011-02-04 | ECYT | 0.082% | 48.8% | 910 |
| EBIX@2004-01-02 | EBIX | -0.081% | -48.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00592 | 86.9% | -0.5141% | -30.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00581 | 87.3% | -0.5076% | -30.3% |  |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | -0.00696 | 71.9% | -0.5009% | -29.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00557 | 87.7% | -0.4885% | -29.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00639 | 76.3% | -0.4875% | -29.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00584 | 82.2% | -0.4799% | -28.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00699 | 68.1% | -0.4757% | -28.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00868 | 52.1% | -0.4525% | -27.0% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | -0.00709 | -61.9% | 0.4387% | 26.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00594 | -72.3% | 0.4293% | 25.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.04 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **77,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
