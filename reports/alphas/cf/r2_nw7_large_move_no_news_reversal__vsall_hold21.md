# r2_nw7_large_move_no_news_reversal__vsall_hold21

As __vsall, held flat for 21 sessions (the event study's reversal runs through k+22 on both signs).

Family NW, catalogue idea NW7; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.45 / -0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.11 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 176% / 20% / 193% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.90 |
| annual return, net of 5 bps | -2.47% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -1.10% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | 0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.46 | -0.08 |
| residual Sharpe after momentum and reversal | -0.45 | -0.68 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | 0.13 |
| rank IC x 100 | -0.13 | 0.35 |
| IC t-stat | -0.40 | 1.26 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.11 |
| Sharpe, gross, best-net half-life | -0.25 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.49 |
| best-net half-life | 2 | 2 |
| style R² | 0.37 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.25 | **-0.45** | 0.12 | 0.34 | 0.26 |
| unsmoothed (h0) | -0.46 | -0.72 | 0.13 | 0.41 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.13 | -0.02 | 0.03 | -0.16 | 0.06 | 0.19 | -0.46 | 0.20 | -0.00 | -0.06 | 0.18 | 0.15 | 0.24 | 0.11 | 0.37 | -1.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | -0.46 | -3.85% | 2.17% | 17.2% |
| 2 | -0.88 | -0.25 | -2.47% | 1.53% | 12.1% |
| 5 | -0.99 | -0.40 | -2.51% | 1.24% | 9.8% |
| 10 | -1.10 | -0.57 | -2.55% | 0.99% | 7.8% |
| 20 | -1.18 | -0.72 | -2.51% | 0.74% | 5.9% |
| 40 | -1.11 | -0.69 | -2.18% | 0.57% | 4.5% |
| 60 | -1.02 | -0.63 | -1.96% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.10 | 0.04 | -0.05 | -0.19 | -0.03 | 0.01 | -0.16 | -0.24 | -0.36 | -0.34 | -0.22 | -0.27 | -0.36 | -0.30 | -0.33 | -0.52 | -0.61 | -0.60 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.23 | -0.17 | -0.79 | -0.59 | -1.36 | -0.17 | -0.79 |
| 2023 | -0.03 | -0.34 | -0.99 | -0.30 | -1.08 | -0.34 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.25

- Top 1% of name-days: 176% of the gross P&L (20% of the absolute contributions); top 10 names: 193%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.28% against -0.70%).
- Against the market: long side 0.44% a year (Sharpe 0.25), short side -1.10% (Sharpe -0.58; positive = its names lagged the market); long share -66%. Raw: long 1.34%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | -0.70% | -0.49 | 0.38 |
| mid | -27% | 0.19% | 0.12 | 0.34 |
| high | 26% | -0.18% | -0.15 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.407% | 58.5% | 81 |
| PTGX@2016-08-11 | PTGX | -0.230% | 33.1% | 480 |
| RETA@2016-05-26 |  | 0.228% | -32.8% | 439 |
| SNTA@2007-02-06 | MDGL | -0.222% | 31.9% | 501 |
| FRC@2010-12-09 |  | -0.219% | 31.5% | 333 |
| DMYI@2021-01-04 | IONQ | -0.191% | 27.4% | 418 |
| PRTA@2012-12-21 | PRTA | -0.156% | 22.4% | 501 |
| KCAC@2020-08-17 | QS | -0.143% | 20.6% | 501 |
| TMDX@2019-05-02 | TMDX | 0.128% | -18.5% | 501 |
| ADTN@2004-01-02 | ADTN | -0.128% | 18.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00357 | 259.7% | -0.9273% | 67.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00270 | 198.9% | 0.5364% | -38.8% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00476 | 66.3% | 0.3159% | -22.8% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00339 | 87.5% | -0.2969% | 21.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00096 | 268.1% | -0.2569% | 18.6% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00337 | 68.5% | 0.2308% | -16.7% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00371 | -54.8% | -0.2032% | 14.7% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00385 | -49.9% | -0.1922% | 13.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00190 | 93.9% | 0.1782% | -12.9% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00275 | -61.8% | -0.1699% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 159% of the gross P&L (21% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.73% against -1.43%).
- Against the market: long side 0.66% a year (Sharpe 0.33), short side -2.07% (Sharpe -0.99; positive = its names lagged the market); long share -47%. Raw: long 1.57%, short -3.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | -0.98% | -0.66 | 0.38 |
| mid | 12% | -0.17% | -0.10 | 0.34 |
| high | 20% | -0.28% | -0.21 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.595% | 41.6% | 501 |
| PRVB@2018-07-24 |  | -0.352% | 24.6% | 81 |
| FRC@2010-12-09 |  | -0.260% | 18.2% | 333 |
| RETA@2016-05-26 |  | 0.231% | -16.2% | 439 |
| PTGX@2016-08-11 | PTGX | -0.224% | 15.6% | 480 |
| INDO@2019-12-19 | INDO | -0.180% | 12.6% | 169 |
| BBBY@2004-01-02 | BBBY | -0.174% | 12.2% | 190 |
| EBIX@2004-01-02 | EBIX | 0.170% | -11.9% | 482 |
| DMYI@2021-01-04 | IONQ | -0.159% | 11.1% | 418 |
| BEAM@2020-02-06 | BEAM | -0.149% | 10.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00369 | 268.1% | -0.9879% | 34.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00318 | 259.7% | -0.8271% | 29.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00341 | 198.9% | 0.6779% | -23.8% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00501 | 66.3% | 0.3321% | -11.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00306 | 87.5% | -0.2675% | 9.4% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00360 | 68.5% | 0.2465% | -8.7% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00375 | -61.8% | -0.2320% | 8.1% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | 0.00422 | -54.8% | -0.2312% | 8.1% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00421 | -49.9% | -0.2103% | 7.4% |  |
| 2022-08-23 | INDO@2019-12-19 | INDO | -0.00415 | 49.4% | -0.2049% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.05 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **4,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
