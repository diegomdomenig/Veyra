# r2_al48_pat_grant_window_return__diff_quiet2_rare_strict

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only; grants matched by exact name only (catalogue D7).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 11% / 31% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.78% / -0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.80 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.68 | 0.76 |
| residual Sharpe after momentum and reversal | 0.62 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.81 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.14 | 1.52 |
| P&L t-stat, gross, unsmoothed | 2.18 | 2.49 |
| Sharpe, gross, best-net half-life | 0.67 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.52 |
| best-net half-life | 10 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.62** | 0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.68 | 0.62 | 0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | -0.05 | -0.02 | 0.01 | 0.04 | -0.00 | -0.08 | -0.03 | 0.02 | -0.00 | 0.02 | 0.05 | 0.04 | -0.00 | 0.02 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.68 | 0.48% | 0.92% | 7.3% |
| 2 | 0.27 | 0.65 | 0.67% | 0.66% | 5.2% |
| 5 | 0.34 | 0.66 | 0.82% | 0.54% | 4.3% |
| 10 | 0.38 | 0.67 | 0.94% | 0.47% | 3.7% |
| 20 | 0.37 | 0.64 | 0.91% | 0.42% | 3.3% |
| 40 | 0.31 | 0.56 | 0.77% | 0.38% | 3.0% |
| 60 | 0.30 | 0.54 | 0.78% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.10 | 0.11 | 0.09 | 0.10 | 0.12 | 0.12 | 0.11 | 0.08 | 0.05 | 0.04 | 0.03 | 0.02 | 0.03 | 0.05 | 0.07 | 0.07 | 0.11 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.54 | -0.01 | 0.54 | -0.01 | 0.75 | 0.43 |
| 2013 | 0.44 | 0.31 | -0.25 | 0.31 | -0.25 | 0.40 | 0.06 |
| 2014 | 0.03 | 1.58 | 1.01 | 1.58 | 1.01 | 1.51 | 1.18 |
| 2015 | 0.20 | 1.70 | 1.17 | 1.70 | 1.17 | 1.21 | 0.90 |
| 2016 | -0.16 | 0.70 | 0.24 | 0.70 | 0.24 | 1.44 | 1.16 |
| 2017 | 0.03 | -0.74 | -1.24 | -0.74 | -1.24 | -1.28 | -1.56 |
| 2018 | 0.05 | -0.65 | -1.08 | -0.65 | -1.08 | 0.24 | -0.03 |
| 2019 | 0.65 | 2.24 | 1.75 | 2.24 | 1.75 | 2.26 | 1.98 |
| 2020 | -0.17 | 1.10 | 0.69 | 1.10 | 0.69 | 0.46 | 0.21 |
| 2021 | 0.30 | 0.23 | -0.21 | 0.23 | -0.21 | -0.07 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.42% against 1.65%).
- Against the market: long side 1.81% a year (Sharpe 0.58), short side -0.18% (Sharpe -0.05; positive = its names lagged the market); long share 111%. Raw: long 9.68%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.17% | 0.66 | 0.37 |
| mid | 17% | 0.28% | 0.16 | 0.34 |
| high | 12% | 0.21% | 0.17 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.138% | 8.4% | 989 |
| CROX@2006-02-08 | CROX | 0.134% | 8.2% | 2517 |
| CPS@2013-10-17 | CPS | 0.121% | 7.3% | 1428 |
| PI@2016-07-21 | PI | -0.115% | -7.0% | 1113 |
| MNTA@2004-06-22 |  | 0.113% | 6.8% | 2224 |
| EXAS@2004-01-02 | EXAS | 0.111% | 6.7% | 1727 |
| MMSI@2004-01-02 | MMSI | 0.111% | 6.7% | 2495 |
| CCXI@2012-02-08 | CCXI | -0.107% | -6.5% | 483 |
| INSM@2004-01-02 | INSM | 0.104% | 6.3% | 1963 |
| SPR@2006-11-21 | SPR | -0.103% | -6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00394 | 230.9% | -0.9108% | -5.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00366 | 199.7% | 0.7315% | 4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00496 | 130.4% | 0.6474% | 3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00500 | 119.6% | 0.5977% | 3.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00700 | -85.4% | 0.5976% | 3.6% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00415 | 130.0% | 0.5400% | 3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00611 | 87.7% | -0.5361% | -3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00470 | 99.8% | -0.4690% | -2.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00528 | 88.3% | 0.4666% | 2.8% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00558 | -82.8% | 0.4617% | 2.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.05 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **46,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
