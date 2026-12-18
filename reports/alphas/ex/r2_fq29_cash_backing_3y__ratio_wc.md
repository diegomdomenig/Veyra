# r2_fq29_cash_backing_3y__ratio_wc

Among firms with positive 12-quarter net income: (CFO - D&A) / net income over 12 quarters (the ratio's working-capital part).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 31% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.70 |
| residual Sharpe after momentum and reversal | 0.60 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.66 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 1.91 | 1.81 |
| P&L t-stat, gross, unsmoothed | 1.91 | 2.32 |
| Sharpe, gross, best-net half-life | 0.59 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.60** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.60 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.01 | 0.02 | 0.02 | -0.00 | -0.01 | 0.03 | -0.09 | -0.00 | -0.02 | -0.06 | -0.04 | -0.02 | -0.04 | 0.03 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.59 | 0.22% | 0.35% | 2.8% |
| 2 | 0.13 | 0.53 | 0.18% | 0.30% | 2.4% |
| 5 | 0.10 | 0.49 | 0.14% | 0.29% | 2.3% |
| 10 | 0.05 | 0.43 | 0.07% | 0.28% | 2.2% |
| 20 | 0.08 | 0.46 | 0.11% | 0.27% | 2.2% |
| 40 | 0.05 | 0.42 | 0.07% | 0.27% | 2.1% |
| 60 | 0.11 | 0.49 | 0.16% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.12 | 0.12 | 0.13 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -1.50 | -1.97 | -1.50 | -1.97 | -1.50 | -1.97 |
| 2013 | -0.16 | 1.26 | 0.76 | 1.26 | 0.76 | 1.26 | 0.76 |
| 2014 | 0.61 | 1.05 | 0.57 | 1.05 | 0.57 | 1.05 | 0.57 |
| 2015 | 0.31 | 0.96 | 0.51 | 0.96 | 0.51 | 0.96 | 0.51 |
| 2016 | 0.12 | 1.12 | 0.75 | 1.12 | 0.75 | 1.12 | 0.75 |
| 2017 | 0.35 | 1.49 | 1.03 | 1.49 | 1.03 | 1.49 | 1.03 |
| 2018 | 0.68 | 1.36 | 0.93 | 1.36 | 0.93 | 1.36 | 0.93 |
| 2019 | -0.28 | -0.13 | -0.58 | -0.13 | -0.58 | -0.13 | -0.58 |
| 2020 | -0.36 | -0.68 | -1.09 | -0.68 | -1.09 | -0.68 | -1.09 |
| 2021 | 0.35 | 1.32 | 0.95 | 1.32 | 0.95 | 1.32 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.74% against 0.82%).
- Against the market: long side 0.40% a year (Sharpe 0.29), short side 0.44% (Sharpe 0.34; positive = its names lagged the market); long share 48%. Raw: long 8.26%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.05% | 0.06 | 0.32 |
| mid | 67% | 0.54% | 0.59 | 0.33 |
| high | 27% | 0.22% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.080% | -9.8% | 999 |
| FTNT@2009-11-18 | FTNT | 0.080% | 9.7% | 2429 |
| ADPT@2014-06-25 | ADPT | 0.069% | 8.4% | 420 |
| AMZN@2004-01-02 | AMZN | 0.066% | 8.0% | 2390 |
| NFLX@2004-01-02 | NFLX | -0.063% | -7.8% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.061% | 7.5% | 2428 |
| TASR@2004-01-02 | AXON | 0.059% | 7.2% | 2102 |
| CWH@2016-10-07 | CWH | 0.058% | 7.0% | 1041 |
| CRC@2014-12-01 | CRC | 0.055% | 6.7% | 275 |
| FTAI@2015-05-15 | FTAI | -0.054% | -6.6% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00322 | 86.9% | -0.2794% | -3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00336 | 68.6% | 0.2308% | 2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00263 | 87.7% | 0.2303% | 2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00185 | 114.4% | 0.2111% | 2.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00204 | 84.2% | 0.1716% | 2.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00243 | -68.0% | 0.1654% | 2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00170 | 91.1% | -0.1547% | -1.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00216 | 69.6% | 0.1502% | 1.8% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00240 | 62.4% | 0.1501% | 1.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00167 | 89.7% | -0.1497% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.26 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **52,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
