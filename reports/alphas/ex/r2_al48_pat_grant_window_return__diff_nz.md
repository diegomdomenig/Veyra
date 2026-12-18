# r2_al48_pat_grant_window_return__diff_nz

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week have no score; grant weeks against non-grant Tuesdays over 26 weeks, names with both only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 11% / 63% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / -1.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.17 |
| residual Sharpe after momentum and reversal | 0.12 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.10 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.37 | 0.99 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.55 |
| Sharpe, gross, best-net half-life | -0.00 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.12** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.12 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.05 | 0.01 | 0.01 | -0.04 | -0.15 | 0.04 | -0.11 | 0.02 | 0.06 | 0.08 | 0.05 | 0.06 | -0.06 | 0.03 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.10 | -0.94% | 0.86% | 6.9% |
| 2 | -0.42 | 0.08 | -0.73% | 0.62% | 4.9% |
| 5 | -0.38 | 0.05 | -0.66% | 0.50% | 4.0% |
| 10 | -0.40 | -0.02 | -0.71% | 0.43% | 3.5% |
| 20 | -0.40 | -0.04 | -0.71% | 0.39% | 3.1% |
| 40 | -0.34 | -0.00 | -0.60% | 0.35% | 2.8% |
| 60 | -0.41 | -0.09 | -0.74% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | 0.00 | -0.00 | 0.00 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.31 | -0.38 | 0.31 | -0.38 | 0.30 | -0.07 |
| 2013 | 0.62 | 1.36 | 0.61 | 1.36 | 0.61 | 0.45 | 0.07 |
| 2014 | 0.17 | 1.59 | 0.85 | 1.59 | 0.85 | 0.04 | -0.35 |
| 2015 | -0.16 | -0.41 | -1.07 | -0.41 | -1.07 | -0.58 | -0.97 |
| 2016 | 0.19 | 0.48 | -0.17 | 0.48 | -0.17 | 1.37 | 0.99 |
| 2017 | -0.20 | -1.49 | -2.12 | -1.49 | -2.12 | -0.98 | -1.31 |
| 2018 | 0.25 | 0.15 | -0.42 | 0.15 | -0.42 | 0.47 | 0.12 |
| 2019 | 0.21 | 0.73 | 0.13 | 0.73 | 0.13 | 0.47 | 0.14 |
| 2020 | -0.52 | -0.63 | -1.20 | -0.63 | -1.20 | -0.88 | -1.19 |
| 2021 | -0.33 | -0.50 | -1.08 | -0.50 | -1.08 | -0.23 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -43% of the gross P&L (11% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.04% against 0.17%).
- Against the market: long side 1.67% a year (Sharpe 0.66), short side -1.49% (Sharpe -0.56; positive = its names lagged the market); long share 949%. Raw: long 9.53%, short -9.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.16% | 0.14 | 0.26 |
| mid | -60% | -0.10% | -0.09 | 0.33 |
| high | 69% | 0.12% | 0.12 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.126% | -72.2% | 1302 |
| AVII@2004-01-02 | SRPT | 0.104% | 59.8% | 2328 |
| ARRY@2004-01-02 |  | -0.102% | -58.6% | 1023 |
| CPS@2013-10-17 | CPS | 0.093% | 53.6% | 1405 |
| EXAS@2004-01-02 | EXAS | 0.087% | 49.7% | 2215 |
| SGMS@2004-01-02 | SGMS | -0.084% | -48.3% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.075% | -42.9% | 1553 |
| PRTA@2012-12-21 | PRTA | 0.072% | 41.1% | 1300 |
| AMRS@2010-09-28 | AMRS | 0.071% | 40.6% | 296 |
| PANL@2004-01-02 | OLED | 0.071% | 40.6% | 2275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00230 | 230.9% | -0.5317% | -30.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00463 | 84.2% | 0.3895% | 22.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00264 | 130.4% | 0.3440% | 19.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3348% | 19.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00197 | 168.1% | -0.3312% | -19.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00238 | 130.0% | 0.3092% | 17.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00253 | 119.6% | -0.3029% | -17.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00329 | 87.7% | -0.2883% | -16.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00239 | 120.1% | 0.2870% | 16.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00374 | 76.3% | 0.2859% | 16.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.17 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **44,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
