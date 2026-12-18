# r2_al48_pat_grant_window_return__diff_quiet2_rare13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 13 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.57 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.48 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 12% / 51% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.00 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 25% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.56 |
| residual Sharpe after momentum and reversal | 0.57 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.51 |
| rank IC x 100 | 0.00 | 0.02 |
| IC t-stat | 0.01 | 0.24 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.70 |
| Sharpe, gross, best-net half-life | 0.58 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.32 |
| best-net half-life | 5 | 20 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.58 | **0.57** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.53 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.02 | 0.00 | 0.01 | 0.04 | -0.04 | -0.01 | -0.02 | 0.01 | 0.01 | 0.04 | 0.00 | -0.00 | -0.02 | 0.01 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.54 | 0.18% | 0.96% | 7.6% |
| 2 | 0.21 | 0.58 | 0.52% | 0.70% | 5.6% |
| 5 | 0.26 | 0.58 | 0.65% | 0.58% | 4.6% |
| 10 | 0.25 | 0.55 | 0.64% | 0.50% | 4.0% |
| 20 | 0.25 | 0.53 | 0.61% | 0.45% | 3.5% |
| 40 | 0.22 | 0.49 | 0.55% | 0.40% | 3.2% |
| 60 | 0.20 | 0.46 | 0.50% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.00 | 0.03 | 0.03 | 0.01 | 0.01 | 0.02 | 0.00 | 0.01 | 0.01 | -0.03 | -0.02 | -0.03 | -0.03 | -0.01 | -0.00 | 0.02 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 0.86 | 0.52 | 0.50 | -0.01 | 0.86 | 0.52 |
| 2013 | 0.60 | 0.57 | 0.17 | 0.23 | -0.36 | 0.57 | 0.17 |
| 2014 | -0.12 | 0.61 | 0.25 | 0.81 | 0.29 | 0.61 | 0.25 |
| 2015 | 0.05 | 1.04 | 0.71 | 1.09 | 0.62 | 1.04 | 0.71 |
| 2016 | -0.48 | -0.02 | -0.32 | -0.31 | -0.73 | -0.02 | -0.32 |
| 2017 | 0.31 | 0.31 | -0.04 | 0.71 | 0.19 | 0.31 | -0.04 |
| 2018 | -0.03 | -0.11 | -0.41 | -0.16 | -0.61 | -0.11 | -0.41 |
| 2019 | 0.25 | 2.88 | 2.57 | 2.47 | 2.02 | 2.88 | 2.57 |
| 2020 | -0.08 | 0.36 | 0.02 | 0.55 | 0.11 | 0.36 | 0.02 |
| 2021 | -0.08 | -0.52 | -0.83 | -0.34 | -0.78 | -0.52 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.58

- Top 1% of name-days: 74% of the gross P&L (12% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.10% against 1.48%).
- Against the market: long side 1.61% a year (Sharpe 0.52), short side -0.13% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 9.48%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.31% | 0.75 | 0.37 |
| mid | 6% | 0.09% | 0.05 | 0.34 |
| high | 5% | 0.08% | 0.06 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.149% | 10.1% | 2505 |
| ENDP@2004-01-02 | ENDP | 0.147% | 10.0% | 1948 |
| MNTA@2004-06-22 |  | 0.138% | 9.3% | 2125 |
| TEX@2004-01-02 | TEX | -0.135% | -9.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.129% | 8.7% | 2080 |
| MXWL@2004-01-02 | MXWL | 0.122% | 8.2% | 901 |
| SGEN@2004-01-02 | SGEN | -0.114% | -7.7% | 2410 |
| HZNP@2011-07-28 | HZNP | 0.107% | 7.2% | 1993 |
| ITMN@2004-01-02 |  | 0.106% | 7.2% | 691 |
| CPS@2013-10-17 | CPS | 0.105% | 7.1% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00458 | 199.7% | 0.9145% | 6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00295 | 295.4% | 0.8704% | 5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00606 | 130.4% | 0.7907% | 5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00378 | 193.5% | 0.7314% | 5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00574 | 120.1% | 0.6891% | 4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00424 | 130.0% | 0.5513% | 3.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00597 | -85.4% | 0.5097% | 3.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00577 | 87.7% | -0.5066% | -3.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00498 | 99.8% | -0.4966% | -3.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00592 | -82.8% | 0.4903% | 3.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.99% against 1.38%).
- Against the market: long side 1.53% a year (Sharpe 0.49), short side -0.15% (Sharpe -0.05; positive = its names lagged the market); long share 111%. Raw: long 9.40%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 1.27% | 0.72 | 0.37 |
| mid | 21% | 0.29% | 0.16 | 0.34 |
| high | -13% | -0.17% | -0.14 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CPS@2013-10-17 | CPS | 0.137% | 9.9% | 1428 |
| ENDP@2004-01-02 | ENDP | 0.134% | 9.7% | 1948 |
| CROX@2006-02-08 | CROX | 0.126% | 9.1% | 2157 |
| EXAS@2004-01-02 | EXAS | 0.126% | 9.1% | 2495 |
| SPR@2006-11-21 | SPR | -0.125% | -9.0% | 1802 |
| AVII@2004-01-02 | SRPT | 0.121% | 8.7% | 2060 |
| MNTA@2004-06-22 |  | 0.115% | 8.3% | 2110 |
| MXWL@2004-01-02 | MXWL | 0.108% | 7.8% | 901 |
| HZNP@2011-07-28 | HZNP | 0.105% | 7.6% | 1993 |
| TEX@2004-01-02 | TEX | -0.104% | -7.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00370 | 295.4% | 1.0919% | 7.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00411 | 230.9% | -0.9499% | -6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00454 | 199.7% | 0.9067% | 6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00359 | 193.5% | 0.6937% | 5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00518 | 130.4% | 0.6761% | 4.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00549 | 120.1% | 0.6588% | 4.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00515 | 119.6% | 0.6154% | 4.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00461 | 130.0% | 0.5996% | 4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00596 | 87.7% | -0.5230% | -3.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00597 | -85.4% | 0.5098% | 3.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.05 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **46,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
