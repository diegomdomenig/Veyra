# r2_xs51_insider_vs_short__sht_nobuy_ctrl

Control: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IB = 0 only, score SHT (the doubt test's shorting effect without insider buys); position inputs where at least half the universe has u (2018 on), flow inputs before.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.04 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.08 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 13% / 71% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.39 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.03 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.04 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | -0.11 |
| rank IC x 100 | -0.11 | -0.46 |
| IC t-stat | -1.20 | -3.06 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.15 |
| Sharpe, gross, best-net half-life | 0.07 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.19 |
| best-net half-life | 10 | 10 |
| style R² | 0.50 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.07 | **0.04** | 0.07 | -0.02 | 0.02 |
| unsmoothed (h0) | -0.04 | -0.02 | 0.07 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.07 | 0.33 | 0.09 | -0.18 | 0.57 | 0.12 | 0.10 | 0.15 | -0.02 | -0.17 | -0.20 | -0.21 | -0.14 | 0.27 | 0.50 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.04 | -0.98% | 0.65% | 5.1% |
| 2 | -0.32 | 0.01 | -0.69% | 0.47% | 3.7% |
| 5 | -0.26 | 0.05 | -0.55% | 0.40% | 3.2% |
| 10 | -0.22 | 0.07 | -0.47% | 0.36% | 2.9% |
| 20 | -0.23 | 0.05 | -0.47% | 0.32% | 2.6% |
| 40 | -0.30 | -0.02 | -0.59% | 0.30% | 2.4% |
| 60 | -0.36 | -0.08 | -0.70% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.08 | -0.07 | -0.06 | -0.07 | -0.07 | -0.07 | -0.06 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.32 | 0.85 | 1.14 | 0.42 | 1.32 | 0.85 |
| 2013 | -0.06 | -0.27 | -0.70 | -0.47 | -1.09 | -0.27 | -0.70 |
| 2014 | 0.00 | -0.21 | -0.66 | 0.05 | -0.59 | -0.21 | -0.66 |
| 2015 | -0.32 | -0.40 | -0.82 | -0.37 | -0.96 | -0.40 | -0.82 |
| 2016 | -0.23 | -0.17 | -0.56 | -0.65 | -1.21 | -0.17 | -0.56 |
| 2017 | -0.14 | -0.97 | -1.40 | -1.22 | -1.83 | -0.97 | -1.40 |
| 2018 | 0.15 | -0.20 | -0.56 | -0.63 | -1.16 | -0.20 | -0.56 |
| 2019 | -0.25 | -1.59 | -1.96 | -1.65 | -2.17 | -1.59 | -1.96 |
| 2020 | 0.86 | 2.43 | 2.25 | 2.20 | 1.97 | 2.43 | 2.25 |
| 2021 | -1.05 | -1.46 | -1.66 | -1.38 | -1.65 | -1.46 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.07

- Top 1% of name-days: 129% of the gross P&L (13% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.16% against 0.14%).
- Against the market: long side 0.21% a year (Sharpe 0.16), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 112%. Raw: long 8.04%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1516% | -2.19% | -0.65 | 0.32 |
| mid | 989% | 1.43% | 0.72 | 0.33 |
| high | 627% | 0.90% | 0.66 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.049% | 34.0% | 2260 |
| CENX@2004-01-02 | CENX | -0.047% | -32.6% | 1824 |
| TWP@2004-01-02 | TREX | 0.046% | 31.8% | 2309 |
| EXAS@2004-01-02 | EXAS | 0.045% | 30.9% | 2242 |
| SYNA@2004-01-02 | SYNA | 0.043% | 29.7% | 2499 |
| AMD@2004-01-02 | AMD | 0.042% | 29.4% | 1406 |
| PRTA@2012-12-21 | PRTA | -0.040% | -27.6% | 1785 |
| WATT@2014-03-28 | WATT | -0.036% | -24.8% | 543 |
| NTN@2004-01-02 | BTX | 0.034% | 23.6% | 127 |
| TTEC@2004-01-02 | TTEC | -0.034% | -23.4% | 2413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00245 | 168.1% | -0.4113% | -28.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00163 | 170.8% | -0.2778% | -19.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1832% | 12.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00207 | 82.2% | -0.1705% | -11.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1517% | 10.5% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00175 | -85.4% | 0.1491% | 10.3% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00180 | 81.6% | -0.1467% | -10.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00210 | 68.7% | -0.1442% | -10.0% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00214 | -62.8% | 0.1346% | 9.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00162 | -81.4% | 0.1317% | 9.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: -129%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.12% against -0.08%).
- Against the market: long side 0.07% a year (Sharpe 0.05), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share -260%. Raw: long 7.88%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2750% | -2.27% | -0.67 | 0.32 |
| mid | -1618% | 1.34% | 0.69 | 0.33 |
| high | -1032% | 0.85% | 0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.061% | -74.3% | 1721 |
| EXAS@2004-01-02 | EXAS | 0.052% | -62.8% | 1871 |
| WATT@2014-03-28 | WATT | -0.046% | 55.8% | 543 |
| CENX@2004-01-02 | CENX | -0.042% | 50.7% | 1684 |
| TWP@2004-01-02 | TREX | 0.042% | -50.7% | 2309 |
| SYNA@2004-01-02 | SYNA | 0.042% | -50.4% | 2499 |
| PRTA@2012-12-21 | PRTA | -0.040% | 48.3% | 1722 |
| AMD@2004-01-02 | AMD | 0.037% | -44.9% | 1356 |
| W@2014-10-02 | W | 0.036% | -43.9% | 1103 |
| RUSHA@2004-01-02 | RUSHA | -0.035% | 42.8% | 2235 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00300 | 168.1% | -0.5043% | 61.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00109 | 170.8% | -0.1855% | 22.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1770% | -21.5% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00197 | 82.2% | -0.1620% | 19.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00187 | -81.4% | 0.1519% | -18.4% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00172 | -85.4% | 0.1472% | -17.9% | yes |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00231 | 62.9% | -0.1453% | 17.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00210 | 68.7% | -0.1441% | 17.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1440% | -17.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00166 | 81.6% | -0.1356% | 16.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.08 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **66,845**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
