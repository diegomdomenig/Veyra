# r2_al48_pat_grant_window_return__diff_rare_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 13 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / -1.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.34 |
| residual Sharpe after momentum and reversal | 0.35 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.35 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.66 | 1.04 |
| P&L t-stat, gross, unsmoothed | 1.09 | 1.14 |
| Sharpe, gross, best-net half-life | 0.21 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.35** | -0.03 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.35 | -0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | -0.02 | -0.01 | 0.02 | -0.02 | -0.12 | 0.04 | -0.08 | 0.00 | 0.02 | 0.05 | 0.02 | -0.01 | -0.05 | 0.02 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.33 | -0.79% | 1.25% | 9.9% |
| 2 | -0.24 | 0.30 | -0.51% | 0.90% | 7.2% |
| 5 | -0.26 | 0.19 | -0.56% | 0.71% | 5.7% |
| 10 | -0.29 | 0.11 | -0.62% | 0.60% | 4.8% |
| 20 | -0.31 | 0.04 | -0.68% | 0.52% | 4.1% |
| 40 | -0.20 | 0.12 | -0.43% | 0.45% | 3.6% |
| 60 | -0.10 | 0.21 | -0.22% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.01 | -0.02 | -0.00 | 0.04 | 0.02 | 0.01 | -0.02 | 0.03 | 0.01 | -0.01 | -0.04 | -0.03 | -0.06 | -0.06 | -0.02 | -0.01 | -0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.35 | 0.54 | 1.35 | 0.54 | 0.53 | 0.19 |
| 2013 | 0.46 | 1.22 | 0.36 | 1.22 | 0.36 | 0.82 | 0.48 |
| 2014 | 0.27 | 0.96 | 0.04 | 0.96 | 0.04 | 0.45 | 0.11 |
| 2015 | 0.09 | 0.65 | -0.09 | 0.65 | -0.09 | -1.03 | -1.36 |
| 2016 | -0.05 | 0.75 | 0.06 | 0.75 | 0.06 | 0.96 | 0.60 |
| 2017 | -0.21 | -1.43 | -2.14 | -1.43 | -2.14 | -1.92 | -2.21 |
| 2018 | 0.02 | 0.35 | -0.31 | 0.35 | -0.31 | 1.04 | 0.76 |
| 2019 | 0.37 | 0.34 | -0.28 | 0.34 | -0.28 | 0.90 | 0.65 |
| 2020 | -0.16 | -0.14 | -0.74 | -0.14 | -0.74 | 0.74 | 0.47 |
| 2021 | -0.26 | -0.17 | -0.83 | -0.17 | -0.83 | -0.59 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.69% against 0.71%).
- Against the market: long side 1.61% a year (Sharpe 0.58), short side -0.90% (Sharpe -0.31; positive = its names lagged the market); long share 229%. Raw: long 9.48%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.21% | 0.15 | 0.32 |
| mid | 32% | 0.23% | 0.15 | 0.35 |
| high | 38% | 0.27% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEX@2004-01-02 | TEX | -0.115% | -16.2% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.107% | 15.0% | 1319 |
| AAOI@2013-09-26 | AAOI | -0.106% | -14.9% | 1553 |
| ARRY@2004-01-02 |  | -0.105% | -14.8% | 1023 |
| MMSI@2004-01-02 | MMSI | 0.093% | 13.0% | 2495 |
| ENDP@2004-01-02 | ENDP | 0.092% | 12.9% | 1948 |
| CCXI@2012-02-08 | CCXI | -0.092% | -12.9% | 483 |
| OSTK@2004-01-02 | OSTK | -0.091% | -12.8% | 1818 |
| FLDM@2011-02-10 | FLDM | 0.091% | 12.8% | 881 |
| MNTA@2004-06-22 |  | 0.086% | 12.1% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00379 | 230.9% | -0.8753% | -12.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00271 | 295.4% | 0.8005% | 11.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00320 | 193.5% | -0.6199% | -8.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00417 | 130.4% | 0.5441% | 7.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00316 | 168.1% | -0.5310% | -7.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00535 | 84.2% | 0.4502% | 6.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00473 | 82.2% | 0.3887% | 5.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00257 | 145.0% | 0.3719% | 5.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00535 | 68.7% | -0.3677% | -5.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00416 | 87.7% | -0.3650% | -5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.15 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **46,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
