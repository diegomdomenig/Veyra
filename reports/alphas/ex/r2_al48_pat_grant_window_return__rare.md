# r2_al48_pat_grant_window_return__rare

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / -1.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.04 |
| residual Sharpe after momentum and reversal | 0.18 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.19 |
| rank IC x 100 | 0.16 | 0.23 |
| IC t-stat | 1.60 | 2.03 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.13 |
| Sharpe, gross, best-net half-life | 0.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.18** | 0.28 | -0.01 | 0.24 |
| unsmoothed (h0) | 0.14 | 0.11 | 0.21 | -0.09 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.11 | 0.01 | -0.02 | -0.02 | 0.46 | 0.03 | 0.16 | 0.13 | -0.18 | -0.16 | -0.18 | -0.15 | 0.13 | 0.23 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.14 | -0.73% | 0.82% | 6.5% |
| 2 | -0.22 | 0.13 | -0.54% | 0.60% | 4.8% |
| 5 | -0.17 | 0.14 | -0.41% | 0.51% | 4.0% |
| 10 | -0.07 | 0.22 | -0.16% | 0.45% | 3.5% |
| 20 | -0.03 | 0.24 | -0.06% | 0.40% | 3.2% |
| 40 | 0.02 | 0.26 | 0.04% | 0.37% | 2.9% |
| 60 | 0.09 | 0.32 | 0.22% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.17 | 0.13 | 0.14 | 0.14 | 0.15 | 0.15 | 0.16 | 0.14 | 0.13 | 0.13 | 0.13 | 0.15 | 0.16 | 0.17 | 0.19 | 0.19 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.42 | 0.17 | -0.22 | -0.70 | 0.42 | 0.17 |
| 2013 | 0.65 | 1.47 | 1.18 | 1.78 | 1.21 | 1.47 | 1.18 |
| 2014 | 0.01 | -0.45 | -0.74 | 0.73 | 0.15 | -0.45 | -0.74 |
| 2015 | 0.31 | -0.45 | -0.71 | 0.46 | -0.04 | -0.45 | -0.71 |
| 2016 | 0.12 | 0.98 | 0.69 | -0.20 | -0.68 | 0.98 | 0.69 |
| 2017 | -0.05 | -0.49 | -0.74 | -1.23 | -1.68 | -0.49 | -0.74 |
| 2018 | 0.77 | 0.95 | 0.73 | 1.30 | 0.89 | 0.95 | 0.73 |
| 2019 | 0.38 | 0.21 | 0.01 | 0.22 | -0.20 | 0.21 | 0.01 |
| 2020 | -0.07 | 0.30 | 0.11 | -0.11 | -0.43 | 0.30 | 0.11 |
| 2021 | -0.31 | 0.43 | 0.20 | -0.78 | -1.18 | 0.43 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -76% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.59% against 0.83%).
- Against the market: long side 1.97% a year (Sharpe 0.60), short side -1.11% (Sharpe -0.41; positive = its names lagged the market); long share 230%. Raw: long 9.81%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.07% | -0.05 | 0.32 |
| mid | 50% | 0.41% | 0.27 | 0.35 |
| high | 58% | 0.48% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.126% | 15.2% | 989 |
| RNG@2013-09-27 | RNG | 0.118% | 14.3% | 1616 |
| TEX@2004-01-02 | TEX | -0.107% | -13.0% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.102% | -12.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.098% | 11.9% | 2328 |
| GEVA@2011-11-04 |  | -0.097% | -11.8% | 547 |
| EXAS@2004-01-02 | EXAS | 0.094% | 11.4% | 2517 |
| TDSC@2004-01-02 | DDD | 0.090% | 10.9% | 2434 |
| HTI@2004-11-01 | HALO | -0.090% | -10.9% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.090% | 10.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00358 | 199.7% | 0.7149% | 8.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00343 | 168.1% | -0.5770% | -7.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00461 | 119.6% | -0.5517% | -6.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00436 | 120.1% | 0.5241% | 6.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00372 | 140.1% | 0.5213% | 6.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00536 | 95.1% | -0.5099% | -6.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00624 | 76.3% | 0.4763% | 5.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00659 | 68.6% | 0.4524% | 5.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00401 | 112.2% | -0.4494% | -5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00159 | 281.1% | 0.4483% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -92% of the gross P&L (12% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.34%).
- Against the market: long side 1.53% a year (Sharpe 0.50), short side -1.16% (Sharpe -0.44; positive = its names lagged the market); long share 413%. Raw: long 9.39%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.10% | 0.07 | 0.33 |
| mid | 45% | 0.15% | 0.10 | 0.35 |
| high | 27% | 0.09% | 0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.158% | 46.0% | 2328 |
| MNK@2013-07-01 | MNK | -0.132% | -38.5% | 1146 |
| ARRY@2004-01-02 |  | -0.110% | -32.0% | 1023 |
| EXAS@2004-01-02 | EXAS | 0.107% | 31.2% | 2511 |
| ENPH@2012-03-30 | ENPH | 0.100% | 29.2% | 989 |
| LPSN@2004-01-02 | LPSN | 0.096% | 28.0% | 1861 |
| PRTA@2012-12-21 | PRTA | 0.096% | 27.9% | 1330 |
| SGMS@2004-01-02 | SGMS | -0.095% | -27.7% | 2436 |
| HTI@2004-11-01 | HALO | -0.093% | -27.0% | 2517 |
| CPS@2013-10-17 | CPS | 0.089% | 25.8% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00315 | 199.7% | 0.6287% | 18.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00471 | 130.4% | 0.6142% | 17.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00250 | 230.9% | -0.5780% | -16.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00580 | 84.2% | 0.4887% | 14.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00369 | 119.6% | -0.4408% | -12.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00344 | 120.1% | 0.4137% | 12.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00245 | 168.1% | -0.4120% | -12.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00508 | 76.3% | 0.3880% | 11.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00128 | 295.4% | 0.3794% | 11.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00389 | 95.1% | -0.3695% | -10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.00 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **44,718**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
