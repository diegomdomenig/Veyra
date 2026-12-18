# r2_al48_pat_grant_window_return__diff_quiet2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against the company's quiet non-grant Tuesdays over 26 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / 41% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 25% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.02% / -1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.55 |
| residual Sharpe after momentum and reversal | 0.44 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.46 |
| rank IC x 100 | 0.06 | 0.10 |
| IC t-stat | 0.94 | 1.42 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.81 |
| Sharpe, gross, best-net half-life | 0.44 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.22 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.44** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.44 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.02 | 0.00 | -0.02 | 0.07 | -0.00 | -0.03 | -0.03 | 0.04 | 0.03 | 0.03 | 0.01 | 0.04 | -0.03 | 0.01 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.48 | -0.27% | 0.79% | 6.3% |
| 2 | -0.08 | 0.45 | -0.12% | 0.60% | 4.7% |
| 5 | -0.03 | 0.43 | -0.04% | 0.49% | 3.9% |
| 10 | -0.00 | 0.41 | -0.00% | 0.42% | 3.4% |
| 20 | 0.04 | 0.42 | 0.06% | 0.38% | 3.0% |
| 40 | 0.09 | 0.44 | 0.15% | 0.34% | 2.7% |
| 60 | 0.08 | 0.41 | 0.13% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.06 | 0.05 | 0.04 | 0.04 | 0.06 | 0.05 | 0.04 | 0.02 | 0.01 | -0.00 | 0.01 | 0.01 | 0.02 | 0.03 | 0.04 | 0.06 | 0.06 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.36 | -0.33 | 0.36 | -0.33 | 0.08 | -0.29 |
| 2013 | 0.61 | 1.11 | 0.29 | 1.11 | 0.29 | 1.29 | 0.89 |
| 2014 | 0.06 | 0.86 | 0.10 | 0.86 | 0.10 | 0.05 | -0.33 |
| 2015 | 0.18 | 1.65 | 0.96 | 1.65 | 0.96 | 0.76 | 0.37 |
| 2016 | -0.16 | -0.47 | -1.08 | -0.47 | -1.08 | 0.67 | 0.31 |
| 2017 | 0.16 | 0.21 | -0.48 | 0.21 | -0.48 | -0.53 | -0.88 |
| 2018 | 0.15 | -0.39 | -0.97 | -0.39 | -0.97 | 1.29 | 0.99 |
| 2019 | 0.27 | 1.73 | 1.11 | 1.73 | 1.11 | 1.69 | 1.31 |
| 2020 | -0.27 | 0.53 | -0.03 | 0.53 | -0.03 | 0.01 | -0.31 |
| 2021 | -0.07 | -0.35 | -0.99 | -0.35 | -0.99 | -0.64 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.59% against 0.77%).
- Against the market: long side 1.94% a year (Sharpe 0.81), short side -1.18% (Sharpe -0.48; positive = its names lagged the market); long share 253%. Raw: long 9.81%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.54% | 0.52 | 0.26 |
| mid | -20% | -0.16% | -0.14 | 0.32 |
| high | 51% | 0.39% | 0.41 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.084% | 10.9% | 2511 |
| CROX@2006-02-08 | CROX | 0.080% | 10.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.073% | 9.5% | 989 |
| CPS@2013-10-17 | CPS | 0.073% | 9.4% | 1428 |
| ENDP@2004-01-02 | ENDP | 0.069% | 8.9% | 1948 |
| SGMS@2004-01-02 | SGMS | -0.067% | -8.7% | 2517 |
| ISIS@2004-01-02 | IONS | 0.066% | 8.5% | 2517 |
| PI@2016-07-21 | PI | -0.062% | -8.1% | 1113 |
| ARRY@2004-01-02 |  | -0.062% | -8.0% | 1023 |
| AVII@2004-01-02 | SRPT | 0.062% | 8.0% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00165 | 295.4% | 0.4879% | 6.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00199 | 230.9% | -0.4596% | -5.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00217 | 199.7% | 0.4327% | 5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00175 | 193.5% | 0.3389% | 4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00257 | 130.4% | 0.3354% | 4.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00274 | 120.1% | 0.3290% | 4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00239 | 130.0% | 0.3109% | 4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00250 | 119.6% | 0.2994% | 3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00306 | 87.7% | -0.2683% | -3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00257 | 96.0% | -0.2471% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.08 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **45,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
