# r2_sh77_short_constraint_index__c2_fm

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; component 2 alone: -xz(ln(fm_126 + 0.001%)), the fails level (doubt test).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.15 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.45 | 0.15 |
| residual Sharpe after momentum and reversal | 0.53 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.24 |
| rank IC x 100 | 0.17 | 0.59 |
| IC t-stat | 1.72 | 3.37 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.43 |
| Sharpe, gross, best-net half-life | 0.41 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.53** | -0.09 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.45 | 0.53 | -0.09 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.05 | -0.41 | -0.11 | 0.23 | -0.68 | -0.20 | 0.01 | -0.11 | 0.12 | 0.19 | 0.22 | 0.34 | 0.18 | -0.29 | 0.65 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.45 | 0.14% | 0.53% | 4.2% |
| 2 | 0.12 | 0.44 | 0.24% | 0.41% | 3.2% |
| 5 | 0.13 | 0.43 | 0.27% | 0.36% | 2.9% |
| 10 | 0.13 | 0.42 | 0.26% | 0.33% | 2.6% |
| 20 | 0.13 | 0.41 | 0.26% | 0.31% | 2.5% |
| 40 | 0.14 | 0.41 | 0.28% | 0.30% | 2.4% |
| 60 | 0.14 | 0.41 | 0.29% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.17 | 0.17 | 0.18 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.62 | 1.13 | 1.62 | 1.13 | 1.10 | 0.74 |
| 2013 | 0.01 | -0.43 | -0.97 | -0.43 | -0.97 | -0.39 | -0.75 |
| 2014 | 0.01 | 1.07 | 0.54 | 1.07 | 0.54 | 1.35 | 0.98 |
| 2015 | 0.22 | 1.01 | 0.55 | 1.01 | 0.55 | 1.33 | 1.00 |
| 2016 | 0.87 | 3.46 | 3.05 | 3.46 | 3.05 | 3.13 | 2.84 |
| 2017 | 0.11 | 0.68 | 0.21 | 0.68 | 0.21 | 0.39 | 0.07 |
| 2018 | -0.11 | 0.05 | -0.43 | 0.05 | -0.43 | -0.44 | -0.76 |
| 2019 | 0.21 | 1.00 | 0.52 | 1.00 | 0.52 | 0.61 | 0.28 |
| 2020 | -0.86 | -2.03 | -2.29 | -2.03 | -2.29 | -1.85 | -2.04 |
| 2021 | 0.74 | 0.84 | 0.54 | 0.84 | 0.54 | 1.27 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 11% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.96% against 0.92%).
- Against the market: long side 0.81% a year (Sharpe 0.65), short side 0.06% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 8.69%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 281% | 2.58% | 0.94 | 0.35 |
| mid | -83% | -0.77% | -0.58 | 0.33 |
| high | -98% | -0.90% | -0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.061% | -6.7% | 2501 |
| MGNX@2013-10-10 | MGNX | 0.040% | 4.4% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.036% | 3.9% | 1911 |
| CD@2004-01-02 | CAR | -0.035% | -3.8% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 3.3% | 2490 |
| SZI@2004-05-12 | XPO | -0.029% | -3.2% | 2370 |
| AIR@2004-01-02 | AIR | 0.029% | 3.1% | 2517 |
| DAR@2004-01-02 | DAR | 0.028% | 3.0% | 2517 |
| SQ@2015-11-19 | SQ | -0.028% | -3.0% | 1279 |
| SEDG@2015-03-26 | SEDG | -0.028% | -3.0% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 230.9% | 0.2237% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00150 | 146.0% | 0.2185% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1771% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1653% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00137 | 83.0% | 0.1136% | 1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00131 | 84.2% | 0.1102% | 1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00088 | 119.6% | 0.1052% | 1.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00094 | 110.5% | -0.1039% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00036 | 281.1% | 0.1021% | 1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00113 | -89.9% | -0.1011% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.23 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **75,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
