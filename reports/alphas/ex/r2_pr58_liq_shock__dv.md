# r2_pr58_liq_shock__dv

Volume only: ln(mean dv over 21 sessions / mean dv over the 252 before).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 14% / 13% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 1.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.29 | 0.05 |
| residual Sharpe after momentum and reversal | 0.81 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.37 |
| rank IC x 100 | 0.39 | 0.32 |
| IC t-stat | 3.12 | 2.05 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.17 |
| Sharpe, gross, best-net half-life | 0.68 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.83 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.81** | 0.63 | -0.01 | 0.81 |
| unsmoothed (h0) | 0.29 | 0.06 | 0.47 | -0.05 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.05 | 0.05 | -0.05 | -0.02 | 0.83 | -0.00 | 0.36 | 0.36 | -0.29 | -0.31 | -0.19 | -0.22 | 0.23 | 0.83 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.29 | -0.74% | 1.25% | 9.9% |
| 2 | -0.11 | 0.32 | -0.29% | 0.88% | 7.0% |
| 5 | 0.02 | 0.38 | 0.04% | 0.72% | 5.8% |
| 10 | 0.17 | 0.47 | 0.48% | 0.60% | 4.7% |
| 20 | 0.32 | 0.57 | 0.95% | 0.48% | 3.8% |
| 40 | 0.43 | 0.64 | 1.32% | 0.40% | 3.2% |
| 60 | 0.48 | 0.68 | 1.54% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.41 | 0.43 | 0.44 | 0.45 | 0.46 | 0.47 | 0.49 | 0.49 | 0.51 | 0.52 | 0.53 | 0.55 | 0.55 | 0.57 | 0.58 | 0.59 | 0.62 | 0.63 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.36 | 0.11 | 0.05 | -0.63 | 0.36 | 0.11 |
| 2013 | 0.34 | 0.74 | 0.45 | 0.30 | -0.72 | 0.74 | 0.45 |
| 2014 | 0.24 | 0.78 | 0.50 | 0.23 | -0.78 | 0.78 | 0.50 |
| 2015 | 1.10 | 1.53 | 1.33 | 1.70 | 1.11 | 1.53 | 1.33 |
| 2016 | -0.19 | -0.45 | -0.67 | -0.71 | -1.36 | -0.45 | -0.67 |
| 2017 | 0.20 | 1.18 | 0.94 | 0.69 | -0.08 | 1.18 | 0.94 |
| 2018 | 0.42 | 0.81 | 0.58 | 0.85 | 0.13 | 0.81 | 0.58 |
| 2019 | -0.03 | 0.30 | 0.12 | -0.29 | -0.82 | 0.30 | 0.12 |
| 2020 | 0.21 | 0.57 | 0.43 | -0.65 | -0.98 | 0.57 | 0.43 |
| 2021 | 1.27 | 1.28 | 1.12 | 1.54 | 1.06 | 1.28 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -46% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 2.15% against 2.16%).
- Against the market: long side 1.19% a year (Sharpe 0.60), short side 1.00% (Sharpe 0.59; positive = its names lagged the market); long share 54%. Raw: long 9.04%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.12% | -0.07 | 0.36 |
| mid | 72% | 1.55% | 0.83 | 0.35 |
| high | 34% | 0.73% | 0.66 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.052% | 2.4% | 695 |
| ICPT@2012-10-11 | ICPT | 0.049% | 2.3% | 2014 |
| GPAC@2015-10-29 | PRPL | 0.048% | 2.2% | 442 |
| FLGT@2016-09-29 | FLGT | 0.045% | 2.1% | 442 |
| AEGR@2010-10-22 | AEGR | 0.045% | 2.1% | 817 |
| CVNA@2017-04-28 | CVNA | 0.043% | 2.0% | 903 |
| MGNX@2013-10-10 | MGNX | -0.040% | -1.8% | 1742 |
| AAVL@2014-07-31 | ADVM | 0.036% | 1.7% | 650 |
| BCEI@2011-12-15 |  | 0.036% | 1.7% | 1590 |
| WRLD@2004-01-02 | WRLD | -0.035% | -1.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00158 | 281.1% | 0.4444% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3092% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2575% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00150 | 168.1% | -0.2524% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00170 | 140.1% | 0.2377% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00114 | 199.7% | 0.2282% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00111 | 172.2% | 0.1905% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00161 | 109.7% | -0.1761% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00157 | 112.4% | -0.1761% | -0.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00188 | 86.9% | 0.1633% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -127% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.75% against 0.76%).
- Against the market: long side 0.33% a year (Sharpe 0.24), short side 0.45% (Sharpe 0.31; positive = its names lagged the market); long share 43%. Raw: long 8.19%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.27% | -0.17 | 0.36 |
| mid | 79% | 0.60% | 0.43 | 0.35 |
| high | 57% | 0.43% | 0.49 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.033% | 4.4% | 695 |
| AMHC@2004-01-02 | TVTY | -0.032% | -4.2% | 2517 |
| STMP@2004-01-02 |  | -0.031% | -4.1% | 2463 |
| GPAC@2015-10-29 | PRPL | 0.030% | 4.0% | 442 |
| NTLA@2016-05-06 | NTLA | 0.030% | 4.0% | 1048 |
| AERI@2013-10-25 | AERI | -0.029% | -3.9% | 1723 |
| CVI@2007-10-23 | CVI | -0.029% | -3.9% | 2517 |
| TUP@2004-01-02 | TUP | 0.029% | 3.8% | 2368 |
| ICPT@2012-10-11 | ICPT | 0.028% | 3.8% | 2014 |
| IMMU@2004-01-02 |  | 0.028% | 3.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2508% | 3.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1726% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00099 | 172.2% | 0.1713% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1553% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00089 | 168.1% | -0.1488% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1469% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1428% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1362% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1243% | -1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00100 | 121.7% | 0.1217% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.28 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **36,192**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
