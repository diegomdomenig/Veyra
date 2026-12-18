# r2_fl78_lockup_predrift__fo90_post

FL78 follow-on lock-up (adapted to members): -1 on X' and the 9 sessions after it = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN; post hoc.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 54% / 42% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0080 / -1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -3.58 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 29.1% |
| cost-model cost a year | 27.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.89% / 4.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.65 |
| residual Sharpe after momentum and reversal | 0.72 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.61 |
| rank IC x 100 | -0.54 | -0.23 |
| IC t-stat | -2.69 | -1.38 |
| P&L t-stat, gross, unsmoothed | 1.92 | 2.18 |
| Sharpe, gross, best-net half-life | 0.58 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.72** | -0.30 | -0.09 | 0.05 |
| unsmoothed (h0) | 0.58 | 0.72 | -0.30 | -0.09 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.16 | 0.06 | -0.05 | -0.11 | -0.22 | 0.06 | -0.08 | 0.01 | 0.08 | 0.10 | 0.13 | 0.09 | -0.08 | 0.08 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.58 | -0.32% | 3.67% | 29.1% |
| 2 | -0.17 | 0.28 | -0.92% | 2.25% | 17.8% |
| 5 | -0.36 | 0.01 | -1.76% | 1.55% | 12.3% |
| 10 | -0.47 | -0.16 | -2.01% | 1.10% | 8.7% |
| 20 | -0.44 | -0.17 | -1.68% | 0.77% | 6.1% |
| 40 | -0.33 | -0.10 | -1.18% | 0.58% | 4.6% |
| 60 | -0.27 | -0.04 | -0.93% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.63 | -0.69 | -0.54 | -0.44 | -0.38 | -0.42 | -0.41 | -0.43 | -0.33 | -0.37 | -0.30 | -0.39 | -0.36 | -0.38 | -0.34 | -0.30 | -0.34 | -0.57 | -0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.95 | -0.13 | -0.83 | -0.13 | -0.83 | -0.13 | -0.83 |
| 2013 | -1.00 | 0.37 | -0.33 | 0.37 | -0.33 | 0.37 | -0.33 |
| 2014 | -0.49 | 0.90 | 0.10 | 0.90 | 0.10 | 0.90 | 0.10 |
| 2015 | -0.43 | -0.65 | -1.27 | -0.65 | -1.27 | -0.65 | -1.27 |
| 2016 | -0.63 | 1.74 | 1.15 | 1.74 | 1.15 | 1.74 | 1.15 |
| 2017 | -0.55 | -0.37 | -1.11 | -0.37 | -1.11 | -0.37 | -1.11 |
| 2018 | 0.38 | 0.72 | 0.04 | 0.72 | 0.04 | 0.72 | 0.04 |
| 2019 | -0.28 | 0.10 | -0.58 | 0.10 | -0.58 | 0.10 | -0.58 |
| 2020 | -0.07 | 1.02 | 0.59 | 1.02 | 0.59 | 1.02 | 0.59 |
| 2021 | -1.40 | 1.55 | 0.99 | 1.55 | 0.99 | 1.55 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: 3% of the gross P&L (54% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.05% against 3.60%).
- Against the market: long side -0.89% a year (Sharpe -0.29), short side 4.48% (Sharpe 0.61; positive = its names lagged the market); long share -25%. Raw: long 7.09%, short -3.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.31% | 0.62 | 0.28 |
| mid | 48% | 1.74% | 0.39 | 0.36 |
| high | -13% | -0.45% | -0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.498% | 13.8% | 2316 |
| MJES@2005-01-26 | PTE | 0.375% | 10.4% | 267 |
| AER@2006-11-21 | AER | 0.326% | 9.1% | 2499 |
| GCA@2005-09-23 | EVRI | 0.323% | 9.0% | 1070 |
| FOUR@2020-06-05 | FOUR | 0.287% | 8.0% | 149 |
| RARE@2014-01-31 | RARE | -0.276% | -7.7% | 1730 |
| MCP@2010-07-29 | MCP | -0.258% | -7.2% | 518 |
| BULKU@2005-11-03 | NM | 0.237% | 6.6% | 169 |
| ACTY@2004-02-05 | ALTO | -0.232% | -6.5% | 630 |
| MRIN@2013-03-22 | MRIN | 0.230% | 6.4% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.07338 | -54.9% | 4.0250% | 11.2% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.04752 | 50.7% | -2.4090% | -6.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.03800 | -59.5% | 2.2620% | 6.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.02304 | 95.9% | -2.2103% | -6.2% |  |
| 2012-10-03 | ELLI@2011-04-15 | ELLI | -0.23425 | 8.0% | -1.8814% | -5.2% |  |
| 2012-12-03 | ACHN@2006-10-26 | ACHN | -0.29817 | -6.3% | 1.8756% | 5.2% |  |
| 2016-01-21 | CRZO@2004-01-02 | CRZO | -0.09633 | 19.4% | -1.8682% | -5.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.01994 | 87.3% | -1.7407% | -4.8% |  |
| 2013-10-08 | CLNE@2007-05-25 | CLNE | -0.13129 | -12.4% | 1.6272% | 4.5% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.04480 | 34.5% | -1.5440% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.43 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **69,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
