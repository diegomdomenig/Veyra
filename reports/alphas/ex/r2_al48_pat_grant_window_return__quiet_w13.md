# r2_al48_pat_grant_window_return__quiet_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks, quiet grant windows only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 13% / 51% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / -1.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.39 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.11 | -0.00 |
| residual Sharpe after momentum and reversal | 0.24 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.37 |
| rank IC x 100 | 0.24 | 0.24 |
| IC t-stat | 2.81 | 2.27 |
| P&L t-stat, gross, unsmoothed | 0.36 | -0.01 |
| Sharpe, gross, best-net half-life | 0.44 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.14 |
| best-net half-life | 60 | 40 |
| style R² | 0.33 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.24** | 0.27 | 0.02 | 0.31 |
| unsmoothed (h0) | 0.11 | 0.08 | 0.14 | -0.06 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | 0.09 | 0.06 | -0.06 | 0.00 | 0.53 | -0.03 | 0.31 | 0.11 | -0.27 | -0.22 | -0.21 | -0.18 | 0.20 | 0.33 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.11 | -1.05% | 1.01% | 8.0% |
| 2 | -0.38 | 0.16 | -0.71% | 0.77% | 6.1% |
| 5 | -0.22 | 0.24 | -0.41% | 0.63% | 5.0% |
| 10 | -0.11 | 0.30 | -0.21% | 0.54% | 4.3% |
| 20 | -0.02 | 0.34 | -0.04% | 0.46% | 3.7% |
| 40 | 0.12 | 0.43 | 0.26% | 0.40% | 3.2% |
| 60 | 0.16 | 0.44 | 0.35% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.26 | 0.26 | 0.28 | 0.28 | 0.30 | 0.31 | 0.33 | 0.34 | 0.35 | 0.35 | 0.34 | 0.33 | 0.35 | 0.36 | 0.33 | 0.34 | 0.35 | 0.37 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -0.74 | -1.14 | -1.72 | -2.52 | -0.74 | -1.14 |
| 2013 | 0.51 | 0.66 | 0.28 | 0.87 | 0.03 | 0.66 | 0.28 |
| 2014 | 0.39 | 0.19 | -0.18 | 1.41 | 0.62 | 0.19 | -0.18 |
| 2015 | 0.34 | 1.17 | 0.85 | 0.95 | 0.20 | 1.17 | 0.85 |
| 2016 | -0.06 | 0.33 | 0.01 | 0.20 | -0.53 | 0.33 | 0.01 |
| 2017 | 0.25 | -0.60 | -0.89 | -1.13 | -1.83 | -0.60 | -0.89 |
| 2018 | 0.66 | 0.76 | 0.52 | -0.36 | -0.97 | 0.76 | 0.52 |
| 2019 | 0.14 | 1.30 | 1.04 | 1.05 | 0.36 | 1.30 | 1.04 |
| 2020 | 0.51 | 1.17 | 0.96 | 0.58 | 0.07 | 1.17 | 0.96 |
| 2021 | 0.14 | -0.46 | -0.70 | -0.70 | -1.32 | -0.46 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -117% of the gross P&L (13% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.92% against 0.97%).
- Against the market: long side 2.18% a year (Sharpe 0.77), short side -1.21% (Sharpe -0.55; positive = its names lagged the market); long share 225%. Raw: long 10.05%, short -9.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.06% | 0.06 | 0.24 |
| mid | 36% | 0.34% | 0.30 | 0.29 |
| high | 58% | 0.57% | 0.39 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.097% | 10.0% | 989 |
| UBNT@2011-10-14 | UI | 0.084% | 8.7% | 2195 |
| ABMD@2004-01-02 | ABMD | 0.083% | 8.6% | 2132 |
| PTCT@2013-06-20 | PTCT | 0.082% | 8.4% | 1826 |
| TEX@2004-01-02 | TEX | -0.080% | -8.3% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.078% | 8.0% | 1449 |
| MRNA@2018-12-07 | MRNA | 0.075% | 7.8% | 525 |
| MNTA@2004-06-22 |  | 0.073% | 7.5% | 2224 |
| IMGN@2004-01-02 | IMGN | 0.069% | 7.1% | 1508 |
| TSRA@2004-01-02 | XPER | -0.066% | -6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00448 | 120.1% | 0.5386% | 5.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00281 | 130.4% | 0.3659% | 3.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00178 | 193.5% | 0.3453% | 3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00202 | 170.8% | 0.3446% | 3.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00376 | 87.7% | -0.3294% | -3.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00369 | 78.6% | 0.2901% | 3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00439 | -62.9% | -0.2760% | -2.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00340 | 76.3% | -0.2599% | -2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00178 | 145.0% | -0.2575% | -2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00149 | 171.6% | -0.2562% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -227% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.21%).
- Against the market: long side 1.69% a year (Sharpe 0.66), short side -1.48% (Sharpe -0.66; positive = its names lagged the market); long share 792%. Raw: long 9.56%, short -9.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.10% | 0.10 | 0.22 |
| mid | -33% | -0.07% | -0.07 | 0.29 |
| high | 86% | 0.18% | 0.15 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.080% | 38.7% | 1338 |
| TEX@2004-01-02 | TEX | -0.074% | -35.4% | 2517 |
| MNTA@2004-06-22 |  | 0.067% | 32.1% | 2224 |
| WATT@2014-03-28 | WATT | -0.067% | -32.1% | 669 |
| ENDP@2004-01-02 | ENDP | 0.066% | 31.8% | 1948 |
| FLDM@2011-02-10 | FLDM | 0.065% | 31.3% | 881 |
| CCXI@2012-02-08 | CCXI | -0.065% | -31.2% | 483 |
| INFN@2007-06-07 | INFN | -0.062% | -30.0% | 1909 |
| VC@2011-01-10 | VC | -0.062% | -29.7% | 2516 |
| INSM@2004-01-02 | INSM | 0.059% | 28.5% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00214 | 295.4% | 0.6316% | 30.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00299 | 130.4% | 0.3899% | 18.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00285 | 119.6% | 0.3412% | 16.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00396 | 84.2% | 0.3336% | 16.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00137 | 230.9% | -0.3174% | -15.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00252 | 120.1% | 0.3031% | 14.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00316 | -85.4% | 0.2698% | 13.0% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00293 | 87.7% | -0.2569% | -12.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2556% | -12.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00354 | 70.5% | 0.2500% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.18 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **45,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
