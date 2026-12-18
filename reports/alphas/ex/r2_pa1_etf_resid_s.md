# r2_pa1_etf_resid_s

Minus the 60-session OU s-score of the residual against SPY and the best-fit sector/industry ETF (bars to t-1), half-life <= 30.

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.15** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.85 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 1.02% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.92 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.99 | 0.84 |
| residual Sharpe after momentum and reversal | 0.85 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.97 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 1.77 | 1.93 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.17 |
| Sharpe, gross, best-net half-life | 1.08 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.39 |
| best-net half-life | 10 | 20 |
| style R² | 0.30 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.15 | **0.85** | 0.00 | 0.31 | 0.33 |
| unsmoothed (h0) | 0.99 | 0.56 | 0.04 | 0.52 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.30 | 0.04 | -0.09 | 0.04 | 0.23 | -0.01 | -0.44 | 0.11 | -0.20 | 0.01 | 0.15 | 0.08 | 0.09 | 0.04 | 0.30 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.99 | -1.57% | 3.78% | 30.0% |
| 2 | 0.19 | 1.12 | 0.41% | 1.80% | 14.3% |
| 5 | 0.37 | 1.15 | 0.74% | 1.31% | 10.4% |
| 10 | 0.39 | 1.08 | 0.75% | 1.08% | 8.6% |
| 20 | 0.35 | 0.97 | 0.68% | 0.94% | 7.4% |
| 40 | 0.26 | 0.80 | 0.54% | 0.82% | 6.5% |
| 60 | 0.20 | 0.68 | 0.43% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.21 | 0.19 | 0.20 | 0.19 | 0.17 | 0.14 | 0.10 | 0.11 | 0.12 | 0.10 | 0.11 | 0.08 | 0.10 | 0.11 | 0.08 | 0.07 | 0.06 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.17 | 0.92 | 1.96 | -1.52 | 2.28 | 1.29 |
| 2013 | 0.02 | -1.17 | -2.69 | -0.47 | -4.41 | -1.06 | -2.32 |
| 2014 | 0.33 | -0.05 | -1.13 | -0.07 | -2.70 | -0.49 | -1.36 |
| 2015 | 0.13 | 0.15 | -0.93 | 1.34 | -1.51 | -0.39 | -1.27 |
| 2016 | 0.33 | 2.11 | 1.09 | 1.45 | -1.09 | 2.21 | 1.34 |
| 2017 | 0.16 | 0.97 | -0.36 | 0.51 | -2.86 | 1.13 | 0.02 |
| 2018 | 0.14 | 1.02 | -0.15 | 1.77 | -1.14 | 0.56 | -0.44 |
| 2019 | -0.27 | 1.36 | 0.35 | -0.34 | -2.95 | 1.60 | 0.72 |
| 2020 | 0.43 | 1.98 | 1.60 | 1.96 | 1.27 | 1.97 | 1.62 |
| 2021 | 0.39 | 2.02 | 1.34 | 1.42 | -0.09 | 1.91 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.15

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.35% against 2.30%).
- Against the market: long side 1.17% a year (Sharpe 1.14), short side 1.13% (Sharpe 1.05; positive = its names lagged the market); long share 51%. Raw: long 9.04%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.67% | 0.77 | 0.33 |
| mid | 39% | 0.89% | 1.01 | 0.33 |
| high | 32% | 0.74% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -2.0% | 2006 |
| PTCT@2013-06-20 | PTCT | 0.029% | 1.2% | 1799 |
| WLL@2004-01-02 | WLL | -0.027% | -1.2% | 2031 |
| GKOS@2015-06-25 | GKOS | 0.025% | 1.1% | 1335 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 2055 |
| FOSL@2004-01-02 | FOSL | -0.025% | -1.1% | 2049 |
| HRTX@2014-01-23 | HRTX | 0.025% | 1.1% | 1616 |
| TGI@2004-01-02 | TGI | 0.025% | 1.1% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.024% | 1.0% | 2176 |
| CLR@2007-05-15 | CLR | -0.024% | -1.0% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00120 | 281.1% | -0.3364% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00112 | 193.5% | -0.2163% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1630% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1451% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00083 | 170.8% | 0.1412% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00117 | 109.7% | 0.1287% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1281% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00099 | 112.2% | -0.1109% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00099 | 108.0% | -0.1073% | -0.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00120 | 85.8% | -0.1032% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.99

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.56% against 2.47%).
- Against the market: long side 1.41% a year (Sharpe 1.16), short side 1.06% (Sharpe 0.77; positive = its names lagged the market); long share 57%. Raw: long 9.29%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.72% | 0.74 | 0.33 |
| mid | 38% | 0.94% | 0.88 | 0.33 |
| high | 33% | 0.81% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.037% | -1.5% | 1964 |
| INSM@2004-01-02 | INSM | 0.036% | 1.4% | 2036 |
| CSTM@2013-05-23 | CSTM | 0.028% | 1.1% | 1681 |
| LL@2007-11-09 | LL | 0.027% | 1.1% | 2000 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.1% | 1614 |
| TK@2004-01-02 | TK | -0.025% | -1.0% | 1740 |
| PBYI@2012-10-19 | PBYI | 0.024% | 1.0% | 1793 |
| AHC@2004-01-02 | HES | 0.024% | 1.0% | 2512 |
| GKOS@2015-06-25 | GKOS | 0.024% | 1.0% | 1319 |
| WLL@2004-01-02 | WLL | -0.023% | -0.9% | 1966 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00103 | 281.1% | -0.2884% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1637% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1593% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1523% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1310% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00105 | 121.7% | 0.1277% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1175% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00077 | 151.2% | -0.1166% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1147% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1074% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **6,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
