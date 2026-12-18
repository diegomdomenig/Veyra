# r2_al48_pat_grant_window_return__diff_univ_quiet2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against the company's quiet non-grant Tuesdays over 26 weeks; the whole universe as the zero-score control group.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 18% / 47% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.97% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.60 |
| residual Sharpe after momentum and reversal | 0.48 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.52 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.11 | 0.57 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.94 |
| Sharpe, gross, best-net half-life | 0.44 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.48** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.48 | -0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.04 | 0.01 | -0.03 | 0.05 | -0.03 | -0.03 | -0.06 | 0.04 | 0.03 | 0.06 | 0.05 | 0.06 | -0.04 | 0.02 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.53 | -0.29% | 0.77% | 6.1% |
| 2 | -0.18 | 0.46 | -0.24% | 0.63% | 5.0% |
| 5 | -0.12 | 0.42 | -0.17% | 0.51% | 4.0% |
| 10 | -0.08 | 0.42 | -0.11% | 0.44% | 3.5% |
| 20 | -0.02 | 0.44 | -0.02% | 0.39% | 3.1% |
| 40 | 0.03 | 0.46 | 0.05% | 0.35% | 2.8% |
| 60 | 0.04 | 0.44 | 0.06% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.00 | 0.00 | -0.02 | -0.01 | 0.02 | -0.01 | -0.03 | -0.06 | -0.05 | -0.05 | -0.05 | -0.07 | -0.07 | -0.04 | -0.01 | -0.02 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.34 | -1.15 | -0.34 | -1.15 | -0.67 | -1.10 |
| 2013 | 0.23 | 0.64 | -0.29 | 0.64 | -0.29 | 1.03 | 0.58 |
| 2014 | -0.27 | 1.10 | 0.23 | 1.10 | 0.23 | 0.12 | -0.29 |
| 2015 | 0.19 | 2.33 | 1.55 | 2.33 | 1.55 | 0.80 | 0.37 |
| 2016 | 0.30 | -0.66 | -1.37 | -0.66 | -1.37 | 0.49 | 0.06 |
| 2017 | -0.01 | 0.65 | -0.13 | 0.65 | -0.13 | -0.09 | -0.49 |
| 2018 | -0.18 | 0.01 | -0.66 | 0.01 | -0.66 | 1.26 | 0.90 |
| 2019 | -0.17 | 1.66 | 0.94 | 1.66 | 0.94 | 1.75 | 1.33 |
| 2020 | -0.32 | 0.28 | -0.40 | 0.28 | -0.40 | -0.18 | -0.55 |
| 2021 | 0.13 | -0.00 | -0.69 | -0.00 | -0.69 | 0.06 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 84% of the gross P&L (18% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.57% against 0.72%).
- Against the market: long side 1.56% a year (Sharpe 0.82), short side -0.84% (Sharpe -0.42; positive = its names lagged the market); long share 216%. Raw: long 9.43%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.42% | 0.48 | 0.28 |
| mid | -0% | -0.00% | -0.00 | 0.33 |
| high | 42% | 0.30% | 0.39 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CROX@2006-02-08 | CROX | 0.074% | 10.3% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.064% | 8.8% | 989 |
| SGMS@2004-01-02 | SGMS | -0.058% | -8.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.056% | 7.7% | 1911 |
| ISIS@2004-01-02 | IONS | 0.054% | 7.5% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.052% | 7.2% | 1319 |
| W@2014-10-02 | W | 0.050% | 6.9% | 1574 |
| EXAS@2004-01-02 | EXAS | 0.049% | 6.8% | 2517 |
| CPS@2013-10-17 | CPS | 0.048% | 6.7% | 1428 |
| PI@2016-07-21 | PI | -0.045% | -6.3% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00148 | 295.4% | 0.4379% | 6.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00160 | 230.9% | -0.3689% | -5.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00163 | 199.7% | 0.3253% | 4.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00148 | 193.5% | 0.2867% | 4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00139 | 170.8% | 0.2373% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00181 | 130.4% | 0.2362% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00131 | 172.2% | -0.2264% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00182 | 120.1% | 0.2182% | 3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00165 | 130.0% | 0.2145% | 3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00122 | 171.6% | 0.2089% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.07 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **45,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
