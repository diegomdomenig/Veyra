# r2_al48_pat_grant_window_return__diff_rare39

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names with at most 39 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 11% / 110% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / -1.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.20 |
| residual Sharpe after momentum and reversal | 0.16 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.12 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.47 | 0.93 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.66 |
| Sharpe, gross, best-net half-life | -0.03 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.16** | -0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.16 | -0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.04 | -0.02 | 0.02 | -0.02 | -0.14 | 0.03 | -0.10 | 0.00 | 0.05 | 0.07 | 0.04 | 0.05 | -0.06 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.13 | -0.95% | 0.94% | 7.5% |
| 2 | -0.37 | 0.10 | -0.69% | 0.63% | 5.0% |
| 5 | -0.35 | 0.06 | -0.65% | 0.51% | 4.0% |
| 10 | -0.37 | -0.00 | -0.69% | 0.44% | 3.5% |
| 20 | -0.36 | -0.02 | -0.67% | 0.39% | 3.1% |
| 40 | -0.35 | -0.03 | -0.66% | 0.35% | 2.8% |
| 60 | -0.36 | -0.05 | -0.69% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.02 | 0.00 | -0.01 | -0.02 | 0.00 | -0.00 | -0.01 | -0.02 | -0.03 | -0.04 | -0.03 | -0.03 | -0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.35 | -0.35 | 0.35 | -0.35 | 0.17 | -0.18 |
| 2013 | 0.45 | 1.04 | 0.29 | 1.04 | 0.29 | 0.52 | 0.17 |
| 2014 | 0.13 | 1.61 | 0.86 | 1.61 | 0.86 | 0.27 | -0.11 |
| 2015 | -0.07 | -0.21 | -0.91 | -0.21 | -0.91 | -1.27 | -1.63 |
| 2016 | 0.14 | 0.55 | -0.14 | 0.55 | -0.14 | 1.60 | 1.25 |
| 2017 | -0.03 | -1.25 | -1.89 | -1.25 | -1.89 | -0.80 | -1.10 |
| 2018 | 0.32 | 0.46 | -0.10 | 0.46 | -0.10 | 0.40 | 0.09 |
| 2019 | 0.21 | 0.54 | -0.05 | 0.54 | -0.05 | 0.44 | 0.14 |
| 2020 | -0.56 | -0.52 | -1.09 | -0.52 | -1.09 | -0.63 | -0.91 |
| 2021 | -0.35 | -0.72 | -1.32 | -0.72 | -1.32 | -0.61 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.08% against 0.24%).
- Against the market: long side 1.61% a year (Sharpe 0.63), short side -1.36% (Sharpe -0.51; positive = its names lagged the market); long share 634%. Raw: long 9.47%, short -9.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.14% | 0.11 | 0.29 |
| mid | -40% | -0.10% | -0.08 | 0.35 |
| high | 84% | 0.21% | 0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.131% | -53.8% | 1302 |
| AVII@2004-01-02 | SRPT | 0.111% | 45.3% | 2328 |
| ARRY@2004-01-02 |  | -0.108% | -44.4% | 1023 |
| EXAS@2004-01-02 | EXAS | 0.099% | 40.5% | 2511 |
| SGMS@2004-01-02 | SGMS | -0.095% | -39.1% | 2517 |
| CPS@2013-10-17 | CPS | 0.094% | 38.5% | 1428 |
| PRTA@2012-12-21 | PRTA | 0.076% | 31.2% | 1330 |
| AMRS@2010-09-28 | AMRS | 0.076% | 31.0% | 296 |
| LPSN@2004-01-02 | LPSN | 0.075% | 30.6% | 1861 |
| MMSI@2004-01-02 | MMSI | 0.073% | 29.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00255 | 230.9% | -0.5891% | -24.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00485 | 84.2% | 0.4082% | 16.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00234 | 168.1% | -0.3937% | -16.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00300 | 130.4% | 0.3908% | 16.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3509% | 14.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00258 | 130.0% | 0.3351% | 13.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00271 | 120.1% | 0.3259% | 13.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00268 | 119.6% | -0.3201% | -13.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00343 | 87.7% | -0.3008% | -12.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00375 | 76.3% | 0.2865% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.19 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **46,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
