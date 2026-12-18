# r2_al48_pat_grant_window_return__diff_quiet2_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 13 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 14% / 57% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / -1.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.29 |
| residual Sharpe after momentum and reversal | 0.27 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.36 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.24 | 0.61 |
| P&L t-stat, gross, unsmoothed | 0.83 | 0.89 |
| Sharpe, gross, best-net half-life | 0.31 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.27** | 0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.27 | 0.31 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.02 | -0.01 | 0.01 | 0.05 | -0.01 | -0.02 | -0.01 | 0.02 | 0.02 | 0.01 | 0.03 | 0.02 | -0.01 | 0.01 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.27 | -0.93% | 1.11% | 8.8% |
| 2 | -0.45 | 0.23 | -0.75% | 0.88% | 7.0% |
| 5 | -0.44 | 0.13 | -0.73% | 0.70% | 5.5% |
| 10 | -0.43 | 0.08 | -0.71% | 0.59% | 4.7% |
| 20 | -0.34 | 0.10 | -0.58% | 0.50% | 4.0% |
| 40 | -0.13 | 0.26 | -0.23% | 0.43% | 3.4% |
| 60 | -0.06 | 0.31 | -0.10% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.02 | -0.02 | -0.02 | -0.01 | 0.02 | 0.01 | -0.01 | -0.02 | -0.04 | -0.06 | -0.08 | -0.11 | -0.12 | -0.09 | -0.11 | -0.10 | -0.09 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.14 | -0.54 | 0.27 | -0.58 | -0.14 | -0.54 |
| 2013 | 0.48 | 1.51 | 1.10 | 1.51 | 0.49 | 1.51 | 1.10 |
| 2014 | 0.27 | -0.01 | -0.40 | 1.40 | 0.46 | -0.01 | -0.40 |
| 2015 | -0.02 | 0.64 | 0.22 | 0.26 | -0.56 | 0.64 | 0.22 |
| 2016 | -0.24 | -0.00 | -0.36 | -0.18 | -0.97 | -0.00 | -0.36 |
| 2017 | -0.02 | -1.01 | -1.39 | -0.39 | -1.25 | -1.01 | -1.39 |
| 2018 | -0.07 | 0.22 | -0.10 | -1.03 | -1.87 | 0.22 | -0.10 |
| 2019 | 0.24 | 2.43 | 2.07 | 2.27 | 1.47 | 2.43 | 2.07 |
| 2020 | -0.13 | 0.40 | 0.09 | -0.05 | -0.73 | 0.40 | 0.09 |
| 2021 | -0.20 | -0.86 | -1.21 | -1.03 | -1.90 | -0.86 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: 67% of the gross P&L (14% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.53% against 0.55%).
- Against the market: long side 2.06% a year (Sharpe 0.81), short side -1.52% (Sharpe -0.59; positive = its names lagged the market); long share 378%. Raw: long 9.93%, short -9.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.36% | 0.32 | 0.26 |
| mid | -13% | -0.07% | -0.06 | 0.32 |
| high | 48% | 0.27% | 0.25 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | -0.106% | -19.3% | 1023 |
| ENPH@2012-03-30 | ENPH | 0.096% | 17.5% | 989 |
| TEX@2004-01-02 | TEX | -0.089% | -16.3% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.084% | 15.4% | 1948 |
| PTCT@2013-06-20 | PTCT | 0.083% | 15.1% | 1826 |
| ABMD@2004-01-02 | ABMD | 0.082% | 15.0% | 2132 |
| UBNT@2011-10-14 | UI | 0.081% | 14.8% | 2195 |
| MNTA@2004-06-22 |  | 0.079% | 14.3% | 2224 |
| MMSI@2004-01-02 | MMSI | 0.079% | 14.3% | 2517 |
| HUN@2005-02-11 | HUN | -0.078% | -14.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00532 | 120.1% | 0.6392% | 11.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00286 | 170.8% | 0.4883% | 8.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00495 | 87.7% | -0.4342% | -7.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00229 | 171.6% | -0.3922% | -7.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00233 | 168.1% | -0.3911% | -7.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00580 | -62.9% | -0.3652% | -6.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00406 | 87.3% | -0.3545% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00236 | 130.4% | 0.3076% | 5.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00271 | 99.8% | -0.2704% | -4.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00329 | 80.4% | -0.2648% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 104% of the gross P&L (12% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.34% against 0.44%).
- Against the market: long side 1.93% a year (Sharpe 0.80), short side -1.51% (Sharpe -0.62; positive = its names lagged the market); long share 453%. Raw: long 9.81%, short -9.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.24% | 0.22 | 0.26 |
| mid | -21% | -0.09% | -0.08 | 0.33 |
| high | 67% | 0.29% | 0.30 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.096% | 22.1% | 1338 |
| IRBT@2005-11-09 | IRBT | -0.095% | -21.7% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.093% | -21.3% | 483 |
| WATT@2014-03-28 | WATT | -0.088% | -20.1% | 669 |
| ENDP@2004-01-02 | ENDP | 0.083% | 19.0% | 1948 |
| ARRY@2004-01-02 |  | -0.077% | -17.8% | 1023 |
| TEX@2004-01-02 | TEX | -0.073% | -16.9% | 2517 |
| W@2014-10-02 | W | 0.072% | 16.4% | 473 |
| NKTR@2004-01-02 | NKTR | -0.071% | -16.4% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.071% | -16.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00189 | 295.4% | 0.5575% | 12.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00328 | 168.1% | -0.5508% | -12.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00221 | 230.9% | -0.5105% | -11.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00198 | 193.5% | -0.3826% | -8.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00279 | 130.4% | 0.3645% | 8.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00412 | 84.2% | 0.3470% | 8.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00255 | 130.0% | 0.3312% | 7.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00363 | 87.7% | -0.3188% | -7.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00263 | 120.1% | 0.3163% | 7.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00250 | 119.6% | 0.2986% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.09 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **45,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
