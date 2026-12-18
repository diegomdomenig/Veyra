# r2_fs78_opinc_reclass_shift__pens

Adoption-year filings only (fiscal years starting 2017-12-16 to 2018-12-15: mostly the ASU 2017-07 pension-cost recast), both legs at full weight (-ro).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.53 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 175% / 31% / 81% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0051 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 0.8% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.63 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.25 | 0.32 |
| residual Sharpe after momentum and reversal | 0.53 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.65 |
| rank IC x 100 | -0.16 | 0.26 |
| IC t-stat | -0.76 | 1.28 |
| P&L t-stat, gross, unsmoothed | 0.85 | 1.13 |
| Sharpe, gross, best-net half-life | 0.52 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.49 |
| best-net half-life | 20 | 40 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.52 | **0.53** | -0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.34 | -0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | 0.03 | -0.04 | -0.03 | 0.10 | -0.06 | -0.02 | -0.04 | -0.04 | 0.03 | 0.08 | 0.07 | 0.06 | -0.03 | 0.03 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.25 | 0.11% | 0.14% | 1.1% |
| 2 | 0.12 | 0.26 | 0.15% | 0.12% | 0.9% |
| 5 | 0.14 | 0.27 | 0.17% | 0.11% | 0.9% |
| 10 | 0.23 | 0.36 | 0.28% | 0.10% | 0.8% |
| 20 | 0.38 | 0.52 | 0.46% | 0.10% | 0.8% |
| 40 | 0.35 | 0.51 | 0.39% | 0.10% | 0.8% |
| 60 | 0.30 | 0.47 | 0.32% | 0.11% | 0.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.26 | -0.34 | -0.30 | -0.31 | -0.36 | -0.38 | -0.37 | -0.36 | -0.38 | -0.38 | -0.43 | -0.40 | -0.37 | -0.29 | -0.32 | -0.32 | -0.32 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.02 | 0.20 | -0.16 | 0.07 | -0.38 | 0.20 | -0.16 |
| 2019 | -0.27 | -0.24 | -0.53 | -0.11 | -0.44 | -0.24 | -0.53 |
| 2020 | -0.18 | 1.65 | 1.44 | 0.93 | 0.67 | 1.65 | 1.44 |
| 2021 | nan | 1.64 | 1.55 | n/a | n/a | 1.64 | 1.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.52

- Top 1% of name-days: 175% of the gross P&L (31% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.63% against 0.63%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side 0.64% (Sharpe 0.51; positive = its names lagged the market); long share -2%. Raw: long 2.51%, short -1.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.02 | 0.08 |
| mid | 3% | 0.02% | 0.02 | 0.09 |
| high | 99% | 0.63% | 0.73 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVYA@2018-01-17 | AVYA | 0.194% | 30.9% | 489 |
| AQUA@2017-11-02 | AQUA | 0.150% | 23.9% | 534 |
| LEVI@2019-03-21 | LEVI | -0.150% | -23.8% | 207 |
| KEYSw@2014-10-20 | KEYS | 0.126% | 20.1% | 693 |
| HPQ@2004-01-02 | HPQ | 0.113% | 18.0% | 693 |
| JBX@2004-01-02 | JACK | -0.111% | -17.7% | 693 |
| ARM@2004-01-02 | MTOR | 0.097% | 15.4% | 693 |
| MATW@2004-01-02 | MATW | -0.094% | -14.9% | 693 |
| A@2004-01-02 | A | 0.091% | 14.5% | 693 |
| LEN@2004-01-02 | LEN | 0.091% | 14.5% | 693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00468 | 74.6% | 0.3492% | 5.6% |  |
| 2021-01-08 | AVYA@2018-01-17 | AVYA | 0.02824 | 11.7% | 0.3302% | 5.3% |  |
| 2020-11-09 | HAYN@2007-03-20 | HAYN | -0.02118 | 14.8% | -0.3131% | -5.0% |  |
| 2020-05-22 | ACXM@2004-01-02 | RAMP | -0.01210 | 24.3% | -0.2942% | -4.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00275 | 99.8% | 0.2745% | 4.4% |  |
| 2020-08-03 | VAR@2004-01-02 | VAR | 0.01225 | 22.0% | 0.2699% | 4.3% |  |
| 2020-06-01 | COTY@2013-06-13 | COTY | -0.01265 | 20.9% | -0.2648% | -4.2% |  |
| 2020-11-09 | ARM@2004-01-02 | MTOR | 0.02421 | 10.7% | 0.2592% | 4.1% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00394 | 63.2% | -0.2491% | -4.0% |  |
| 2020-11-09 | MOG.A@2004-01-02 | MOG.A | -0.02495 | 9.9% | -0.2476% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 257% of the gross P&L (36% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.34% against 0.32%).
- Against the market: long side -0.07% a year (Sharpe -0.05), short side 0.39% (Sharpe 0.32; positive = its names lagged the market); long share -22%. Raw: long 1.93%, short -1.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.05% | -0.06 | 0.07 |
| mid | -70% | -0.22% | -0.22 | 0.08 |
| high | 186% | 0.59% | 0.66 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVYA@2018-01-17 | AVYA | 0.165% | 52.3% | 449 |
| LEVI@2019-03-21 | LEVI | -0.144% | -45.6% | 167 |
| BWS@2004-01-02 | CAL | -0.141% | -44.7% | 653 |
| AQUA@2017-11-02 | AQUA | 0.141% | 44.4% | 494 |
| FD@2004-01-02 | M | 0.133% | 42.1% | 632 |
| JBX@2004-01-02 | JACK | -0.121% | -38.2% | 653 |
| RKT@2004-01-02 | WRK | 0.109% | 34.5% | 509 |
| MDP@2004-01-02 | MDP | -0.104% | -32.9% | 653 |
| LEN@2004-01-02 | LEN | 0.100% | 31.5% | 653 |
| A@2004-01-02 | A | 0.093% | 29.5% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | AVYA@2018-01-17 | AVYA | 0.01414 | 39.2% | 0.5545% | 17.5% |  |
| 2020-03-19 | BWS@2004-01-02 | CAL | 0.01302 | 40.6% | 0.5292% | 16.7% |  |
| 2020-03-18 | COTY@2013-06-13 | COTY | -0.01474 | -31.4% | 0.4625% | 14.6% |  |
| 2020-03-16 | JBX@2004-01-02 | JACK | -0.01363 | -32.3% | 0.4396% | 13.9% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.01460 | -28.9% | -0.4220% | -13.4% |  |
| 2020-03-17 | BWS@2004-01-02 | CAL | 0.01261 | -32.5% | -0.4094% | -13.0% |  |
| 2020-08-03 | VAR@2004-01-02 | VAR | 0.01831 | 22.0% | 0.4034% | 12.8% |  |
| 2020-03-19 | JBX@2004-01-02 | JACK | -0.01449 | 27.0% | -0.3912% | -12.4% |  |
| 2020-05-22 | ACXM@2004-01-02 | RAMP | -0.01549 | 24.3% | -0.3766% | -11.9% |  |
| 2020-03-26 | COTY@2013-06-13 | COTY | -0.01540 | 24.2% | -0.3720% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.28 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **39,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
