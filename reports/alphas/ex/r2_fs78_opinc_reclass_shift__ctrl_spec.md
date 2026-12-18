# r2_fs78_opinc_reclass_shift__ctrl_spec

Control: minus (restructuring + impairments, TTM) / revenue_ttm, whole universe (missing items 0 where op_income_ttm is known): low special items long.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.37 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.48 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -186% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.27 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.26 |
| residual Sharpe after momentum and reversal | 0.37 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.24 |
| rank IC x 100 | 0.31 | 0.19 |
| IC t-stat | 3.66 | 2.10 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.79 |
| Sharpe, gross, best-net half-life | 0.46 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.01 |
| best-net half-life | 60 | 2 |
| style R² | 0.48 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.37** | 0.18 | -0.01 | 0.22 |
| unsmoothed (h0) | 0.46 | 0.35 | 0.18 | -0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.09 | 0.27 | 0.00 | 0.03 | -0.00 | 0.41 | 0.01 | 0.46 | -0.02 | -0.33 | -0.38 | -0.37 | -0.44 | 0.35 | 0.48 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.46 | 0.18% | 0.36% | 2.8% |
| 2 | 0.15 | 0.48 | 0.25% | 0.32% | 2.5% |
| 5 | 0.15 | 0.47 | 0.26% | 0.30% | 2.4% |
| 10 | 0.15 | 0.47 | 0.26% | 0.29% | 2.3% |
| 20 | 0.14 | 0.45 | 0.25% | 0.28% | 2.2% |
| 40 | 0.16 | 0.46 | 0.28% | 0.27% | 2.1% |
| 60 | 0.17 | 0.46 | 0.30% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.32 | 0.33 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.33 | 0.31 | 0.31 | 0.31 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.15 | -0.63 | -0.17 | -0.68 | -0.32 | -0.77 |
| 2013 | 0.30 | -0.75 | -1.27 | -0.70 | -1.26 | -1.03 | -1.45 |
| 2014 | 0.22 | 0.32 | -0.18 | 0.41 | -0.13 | -0.22 | -0.63 |
| 2015 | 0.69 | 2.26 | 1.89 | 2.27 | 1.88 | 1.90 | 1.55 |
| 2016 | -0.23 | -1.40 | -1.72 | -1.55 | -1.89 | -1.04 | -1.33 |
| 2017 | 0.48 | 1.78 | 1.40 | 1.74 | 1.34 | 2.12 | 1.77 |
| 2018 | 0.77 | 2.10 | 1.75 | 2.12 | 1.75 | 2.38 | 2.07 |
| 2019 | 0.11 | -0.21 | -0.53 | -0.28 | -0.63 | -0.28 | -0.57 |
| 2020 | 0.66 | 1.42 | 1.16 | 1.35 | 1.07 | 1.42 | 1.20 |
| 2021 | 0.34 | -0.42 | -0.66 | -0.34 | -0.60 | -0.45 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: -186% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.80% against 0.82%).
- Against the market: long side 1.08% a year (Sharpe 1.00), short side -0.27% (Sharpe -0.20; positive = its names lagged the market); long share 134%. Raw: long 8.95%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.25% | 0.30 | 0.31 |
| mid | 62% | 0.51% | 0.58 | 0.32 |
| high | 7% | 0.06% | 0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URI@2004-01-02 | URI | -0.054% | -6.6% | 2491 |
| SPWRA@2008-09-30 | SPWR | -0.054% | -6.6% | 2326 |
| NFLX@2004-01-02 | NFLX | 0.053% | 6.5% | 2517 |
| WFR@2004-01-02 | SUNE | 0.051% | 6.3% | 671 |
| APPY@2007-08-28 | RIOT | 0.050% | 6.1% | 439 |
| UNFI@2004-01-02 | UNFI | -0.049% | -6.0% | 2506 |
| LPSN@2004-01-02 | LPSN | -0.046% | -5.7% | 2467 |
| X@2004-01-02 | X | -0.046% | -5.7% | 2517 |
| PKI@2004-01-02 | PKI | -0.046% | -5.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.045% | 5.6% | 2478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00238 | 82.2% | -0.1953% | -2.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00203 | 92.8% | -0.1880% | -2.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00212 | -82.8% | 0.1754% | 2.1% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00192 | 81.1% | -0.1557% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00175 | 87.7% | -0.1535% | -1.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00174 | 84.2% | -0.1467% | -1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00154 | 83.0% | -0.1277% | -1.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.00205 | -58.7% | 0.1204% | 1.5% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00203 | 58.3% | -0.1183% | -1.4% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | -0.00183 | -61.1% | 0.1117% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -190% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.77% against 0.79%).
- Against the market: long side 1.07% a year (Sharpe 0.99), short side -0.29% (Sharpe -0.21; positive = its names lagged the market); long share 137%. Raw: long 8.94%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.25% | 0.30 | 0.31 |
| mid | 64% | 0.50% | 0.57 | 0.32 |
| high | 4% | 0.03% | 0.04 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.055% | -6.9% | 2322 |
| NFLX@2004-01-02 | NFLX | 0.053% | 6.7% | 2517 |
| URI@2004-01-02 | URI | -0.052% | -6.6% | 2491 |
| WFR@2004-01-02 | SUNE | 0.050% | 6.4% | 671 |
| X@2004-01-02 | X | -0.049% | -6.2% | 2516 |
| UNFI@2004-01-02 | UNFI | -0.049% | -6.2% | 2502 |
| APPY@2007-08-28 | RIOT | 0.048% | 6.1% | 439 |
| BYD@2004-01-02 | BYD | -0.048% | -6.1% | 2430 |
| LPSN@2004-01-02 | LPSN | -0.048% | -6.0% | 2467 |
| TDW@2004-01-02 | TDW | 0.046% | 5.8% | 1460 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00223 | 95.9% | 0.2141% | 2.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00237 | 82.2% | -0.1948% | -2.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00203 | 92.8% | -0.1879% | -2.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00212 | -82.8% | 0.1753% | 2.2% | yes |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00195 | 81.1% | -0.1585% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00179 | 87.7% | -0.1573% | -2.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00174 | 84.2% | -0.1461% | -1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00154 | 83.0% | -0.1276% | -1.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.00205 | -58.7% | 0.1203% | 1.5% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | -0.00200 | 58.3% | -0.1167% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.43 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **39,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
