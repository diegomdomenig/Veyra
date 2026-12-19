# r2_pa36_slow_twins__ctrl_match_1530

Control: __ctrl_match with the gap ending at 15:30 of t (like for like with __1530).

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.71 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.02 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.20% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.72 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.94 | 0.70 |
| residual Sharpe after momentum and reversal | 0.71 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.75 |
| rank IC x 100 | 0.42 | 0.42 |
| IC t-stat | 2.69 | 2.32 |
| P&L t-stat, gross, unsmoothed | 2.42 | 1.95 |
| Sharpe, gross, best-net half-life | 0.64 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.09 |
| best-net half-life | 40 | 40 |
| style R² | 0.61 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.98 | **0.71** | -0.10 | 0.67 | 0.67 |
| unsmoothed (h0) | 0.94 | 0.51 | 0.00 | 0.67 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.29 | -0.03 | -0.11 | 0.07 | 0.17 | -0.58 | -0.40 | -0.17 | -0.31 | 0.27 | 0.32 | 0.22 | 0.22 | -0.14 | 0.61 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.94 | -5.33% | 7.95% | 63.1% |
| 2 | -0.52 | 0.92 | -1.66% | 4.37% | 34.7% |
| 5 | -0.12 | 0.98 | -0.38% | 3.19% | 25.3% |
| 10 | -0.03 | 0.87 | -0.08% | 2.49% | 19.7% |
| 20 | 0.09 | 0.78 | 0.25% | 1.84% | 14.6% |
| 40 | 0.12 | 0.64 | 0.37% | 1.30% | 10.3% |
| 60 | 0.08 | 0.51 | 0.24% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.17 | 0.14 | 0.12 | 0.12 | 0.09 | 0.07 | 0.08 | -0.01 | 0.06 | 0.07 | 0.01 | 0.04 | -0.02 | -0.09 | -0.05 | -0.05 | -0.13 | -0.17 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.45 | -0.48 | 1.02 | -3.73 | 2.14 | 1.41 |
| 2013 | 0.41 | 0.97 | -1.06 | 1.22 | -4.48 | 0.69 | -0.17 |
| 2014 | 0.23 | -1.03 | -2.54 | -0.45 | -4.59 | -0.83 | -1.57 |
| 2015 | 0.81 | 0.09 | -1.18 | 0.80 | -2.55 | -1.10 | -1.59 |
| 2016 | 0.05 | 0.70 | -0.78 | 0.09 | -3.10 | 1.05 | 0.37 |
| 2017 | 0.58 | 2.60 | 0.60 | 1.94 | -3.01 | 1.68 | 0.97 |
| 2018 | 0.29 | 0.39 | -1.31 | 0.62 | -3.74 | -0.77 | -1.38 |
| 2019 | 0.04 | 1.91 | 0.14 | -0.01 | -4.35 | 2.16 | 1.47 |
| 2020 | 1.38 | 2.00 | 1.49 | 2.59 | 1.37 | 1.53 | 1.24 |
| 2021 | -0.00 | 1.07 | 0.14 | 0.41 | -1.81 | 0.11 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.98

- Top 1% of name-days: 42% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 3.12% against 3.06%).
- Against the market: long side 1.17% a year (Sharpe 0.50), short side 1.91% (Sharpe 0.94; positive = its names lagged the market); long share 38%. Raw: long 9.03%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.76% | 0.69 | 0.22 |
| mid | 31% | 0.94% | 0.73 | 0.32 |
| high | 44% | 1.36% | 0.73 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LEAP@2005-06-29 | LEAP | -0.065% | -2.1% | 159 |
| BTE@2006-03-27 | BTE | -0.065% | -2.1% | 879 |
| TDSC@2004-01-02 | DDD | -0.064% | -2.1% | 1998 |
| BAS@2005-12-09 | BAS | 0.051% | 1.7% | 1223 |
| UAUA@2006-02-02 | UAL | 0.051% | 1.7% | 2517 |
| CDE@2004-01-02 | CDE | -0.049% | -1.6% | 1949 |
| WLT@2004-01-02 | WLT | -0.047% | -1.5% | 667 |
| MOH@2004-01-02 | MOH | 0.046% | 1.5% | 2343 |
| MTW@2004-01-02 | MTW | 0.046% | 1.5% | 2021 |
| CWEI@2004-01-02 |  | -0.045% | -1.5% | 949 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00608 | 112.4% | -0.6834% | -2.2% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00506 | 61.9% | -0.3137% | -1.0% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00358 | 71.5% | 0.2560% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00208 | 119.6% | 0.2486% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00190 | 124.5% | 0.2364% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00302 | 74.6% | 0.2249% | 0.7% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00370 | 55.9% | -0.2072% | -0.7% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | 0.00449 | -46.1% | -0.2068% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00233 | -84.5% | 0.1969% | 0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00176 | 108.0% | -0.1904% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.86% against 2.88%).
- Against the market: long side 0.74% a year (Sharpe 0.33), short side 2.14% (Sharpe 0.95; positive = its names lagged the market); long share 26%. Raw: long 8.63%, short -5.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.28% | 1.16 | 0.22 |
| mid | 30% | 0.86% | 0.66 | 0.32 |
| high | 26% | 0.73% | 0.41 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.060% | -2.1% | 894 |
| SABR@2014-04-17 | SABR | 0.059% | 2.0% | 480 |
| WYNw@2006-07-19 | TNL | 0.055% | 1.9% | 1462 |
| PDC@2004-01-05 | PES | 0.055% | 1.9% | 707 |
| PAAS@2004-01-02 | PAAS | 0.055% | 1.9% | 2517 |
| BTE@2006-03-27 | BTE | -0.048% | -1.7% | 817 |
| CNC@2004-01-02 | CNC | 0.047% | 1.6% | 2205 |
| SGMO@2004-01-02 | SGMO | 0.045% | 1.6% | 1400 |
| SLCA@2012-02-01 | SLCA | 0.044% | 1.5% | 1210 |
| CLF@2004-01-02 | CLF | -0.043% | -1.5% | 1939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00269 | 119.6% | 0.3213% | 1.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00344 | 71.5% | 0.2456% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00346 | 66.2% | 0.2293% | 0.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00336 | 55.9% | -0.1880% | -0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00194 | 92.6% | 0.1800% | 0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00194 | -86.4% | 0.1678% | 0.6% | yes |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00279 | 57.2% | -0.1596% | -0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00182 | -84.5% | 0.1538% | 0.5% | yes |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00279 | -52.4% | -0.1463% | -0.5% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00278 | 50.6% | 0.1403% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.17 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **78,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
