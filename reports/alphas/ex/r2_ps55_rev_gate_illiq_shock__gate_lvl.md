# r2_ps55_rev_gate_illiq_shock__gate_lvl

-Z_3 * 2 R(S_63): the spread-level gate term alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.05 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.41 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 387% / 14% / 5% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.33 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.21 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.39 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | 0.25 |
| residual Sharpe after momentum and reversal | 0.05 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.41 |
| rank IC x 100 | -0.14 | -0.16 |
| IC t-stat | -2.33 | -2.31 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.66 |
| Sharpe, gross, best-net half-life | -0.08 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.35 | **0.05** | -0.06 | 0.21 | 0.24 |
| unsmoothed (h0) | 0.13 | -0.25 | -0.02 | 0.19 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.23 | 0.11 | -0.01 | -0.05 | 0.11 | -0.43 | -0.18 | -0.11 | -0.30 | 0.11 | 0.24 | 0.01 | 0.12 | -0.04 | 0.35 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.30 | 0.13 | -9.28% | 9.21% | 73.1% |
| 2 | -3.35 | 0.34 | -5.47% | 5.78% | 45.9% |
| 5 | -2.21 | 0.35 | -3.77% | 4.12% | 32.7% |
| 10 | -1.56 | 0.31 | -2.77% | 3.07% | 24.3% |
| 20 | -1.14 | 0.18 | -2.17% | 2.26% | 17.9% |
| 40 | -0.92 | 0.01 | -1.90% | 1.68% | 13.4% |
| 60 | -0.85 | -0.08 | -1.86% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.07 | -0.10 | -0.14 | -0.15 | -0.04 | -0.05 | -0.07 | -0.07 | -0.04 | -0.00 | -0.08 | -0.04 | -0.05 | -0.00 | -0.11 | -0.02 | 0.02 | 0.00 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 1.88 | -1.72 | 1.52 | -8.18 | 1.46 | 0.65 |
| 2013 | 0.04 | 0.07 | -3.73 | 0.58 | -9.01 | -0.97 | -2.05 |
| 2014 | -0.22 | -0.69 | -2.96 | -0.08 | -6.64 | -1.33 | -1.94 |
| 2015 | -0.16 | -0.07 | -2.40 | -0.52 | -7.03 | -0.96 | -1.60 |
| 2016 | -0.33 | -0.11 | -2.70 | -0.63 | -6.88 | 0.77 | -0.09 |
| 2017 | -0.05 | 1.45 | -2.15 | 0.09 | -8.69 | 1.33 | 0.24 |
| 2018 | 0.17 | 0.57 | -2.69 | 2.10 | -5.57 | -0.25 | -1.27 |
| 2019 | -0.64 | -0.79 | -3.86 | -2.27 | -10.08 | -0.44 | -1.39 |
| 2020 | -0.05 | 1.40 | -0.68 | 1.19 | -3.50 | 0.87 | 0.15 |
| 2021 | -0.04 | 0.33 | -1.38 | -0.34 | -4.61 | -0.57 | -1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.35

- Top 1% of name-days: 387% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.68% against 0.60%).
- Against the market: long side 0.28% a year (Sharpe 0.24), short side 0.32% (Sharpe 0.34; positive = its names lagged the market); long share 47%. Raw: long 8.14%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.31% | 0.31 | 0.33 |
| mid | 53% | 0.31% | 0.32 | 0.34 |
| high | -4% | -0.02% | -0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.050% | -8.3% | 2014 |
| SM@2004-01-02 | SM | -0.048% | -8.1% | 2307 |
| INSM@2004-01-02 | INSM | 0.040% | 6.7% | 2055 |
| INSP@2004-01-02 | BCOR | -0.032% | -5.3% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.030% | 5.0% | 2223 |
| OCN@2004-01-02 | OCN | 0.030% | 5.0% | 1125 |
| SABR@2014-04-17 | SABR | 0.029% | 4.9% | 1701 |
| AVII@2004-01-02 | SRPT | -0.029% | -4.9% | 2328 |
| UAUA@2006-02-02 | UAL | 0.028% | 4.8% | 2517 |
| CRBP@2015-04-16 | CRBP | 0.028% | 4.7% | 859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00204 | 281.1% | -0.5738% | -9.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00174 | 199.7% | -0.3484% | -5.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00192 | 146.0% | 0.2797% | 4.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00199 | 112.4% | -0.2237% | -3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00157 | 140.1% | 0.2193% | 3.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00121 | 170.8% | 0.2060% | 3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 130.4% | 0.1944% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00135 | 134.8% | -0.1824% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00106 | 171.6% | 0.1815% | 3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00207 | 85.8% | -0.1780% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 623% of the gross P&L (12% of the absolute contributions); top 10 names: -72%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.22% against 0.18%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.17% (Sharpe 0.20; positive = its names lagged the market); long share 7%. Raw: long 7.90%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 184% | 0.34% | 0.38 | 0.33 |
| mid | 167% | 0.31% | 0.37 | 0.34 |
| high | -251% | -0.46% | -0.61 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.044% | -24.0% | 2327 |
| PBYI@2012-10-19 | PBYI | 0.039% | 21.0% | 1951 |
| SGMS@2004-01-02 | SGMS | -0.038% | -20.6% | 2517 |
| RAD@2004-01-02 | RAD | -0.031% | -16.5% | 1488 |
| XONE@2013-02-07 |  | -0.030% | -16.1% | 1185 |
| INSM@2004-01-02 | INSM | 0.030% | 16.0% | 2054 |
| YELL@2004-01-02 | YRCW | -0.029% | -15.7% | 1386 |
| TDSC@2004-01-02 | DDD | -0.028% | -15.3% | 2434 |
| ICPT@2012-10-11 | ICPT | -0.028% | -15.2% | 2013 |
| CRZO@2004-01-02 |  | 0.027% | 14.7% | 2009 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3331% | 18.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2705% | -14.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00122 | 146.0% | 0.1785% | 9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00107 | 151.2% | 0.1615% | 8.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00078 | 199.7% | -0.1566% | -8.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1516% | 8.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1442% | -7.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1441% | 7.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1413% | 7.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1385% | 7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.13 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **57,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
