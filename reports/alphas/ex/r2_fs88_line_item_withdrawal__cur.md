# r2_fs88_line_item_withdrawal__cur

As the main score, a line counts as reported when it has a value for the filing's own period end (withdrawn = no current value).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10740% / 28% / -1915% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.05 |
| residual Sharpe after momentum and reversal | 0.11 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.00 |
| rank IC x 100 | 0.24 | -0.07 |
| IC t-stat | 1.45 | -0.45 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.17 |
| Sharpe, gross, best-net half-life | 0.02 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **0.11** | 0.02 | -0.08 | 0.02 |
| unsmoothed (h0) | -0.01 | 0.07 | 0.01 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.01 | 0.02 | 0.02 | -0.08 | -0.03 | 0.04 | 0.15 | 0.06 | 0.04 | -0.01 | -0.07 | -0.08 | -0.03 | 0.04 | 0.04 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.01 | -0.81% | 0.56% | 4.4% |
| 2 | -0.35 | -0.07 | -0.85% | 0.45% | 3.5% |
| 5 | -0.36 | -0.09 | -0.85% | 0.39% | 3.1% |
| 10 | -0.36 | -0.11 | -0.85% | 0.36% | 2.8% |
| 20 | -0.34 | -0.09 | -0.75% | 0.33% | 2.6% |
| 40 | -0.29 | -0.03 | -0.60% | 0.30% | 2.4% |
| 60 | -0.25 | 0.02 | -0.49% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.25 | 0.19 | 0.20 | 0.21 | 0.22 | 0.22 | 0.20 | 0.22 | 0.23 | 0.24 | 0.23 | 0.21 | 0.20 | 0.18 | 0.16 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.93 | 0.27 | 0.15 | 0.23 | 0.07 | 0.27 | 0.15 |
| 2013 | 0.62 | 0.82 | 0.55 | 0.81 | 0.34 | 0.82 | 0.55 |
| 2014 | 0.77 | -0.84 | -1.10 | -0.30 | -0.69 | -0.84 | -1.10 |
| 2015 | -0.75 | 0.71 | 0.41 | 0.33 | 0.03 | 0.71 | 0.41 |
| 2016 | -0.40 | -0.97 | -1.26 | -0.93 | -1.28 | -0.97 | -1.26 |
| 2017 | 1.15 | 0.51 | 0.25 | 0.18 | -0.16 | 0.51 | 0.25 |
| 2018 | 0.38 | -0.10 | -0.43 | -0.54 | -0.90 | -0.10 | -0.43 |
| 2019 | 0.30 | 0.00 | -0.33 | -0.03 | -0.41 | 0.00 | -0.33 |
| 2020 | 0.89 | -0.29 | -0.54 | -1.05 | -1.33 | -0.29 | -0.54 |
| 2021 | -0.22 | 0.09 | -0.21 | 1.58 | 1.23 | 0.09 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -10740% of the gross P&L (28% of the absolute contributions); top 10 names: -1915%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.03%).
- Against the market: long side 0.17% a year (Sharpe 0.16), short side -0.13% (Sharpe -0.06; positive = its names lagged the market); long share 425%. Raw: long 7.76%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -420% | -0.13% | -0.11 | 0.26 |
| mid | 833% | 0.26% | 0.22 | 0.30 |
| high | -313% | -0.10% | -0.08 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.167% | -532.5% | 2377 |
| YHOO@2004-01-02 | AABA | -0.158% | -500.9% | 1287 |
| GOOG@2004-08-19 | GOOG | -0.153% | -487.0% | 843 |
| SGRY@2015-10-01 | SGRY | -0.152% | -482.6% | 464 |
| GME@2004-01-02 | GME | 0.126% | 401.4% | 2145 |
| WFR@2004-01-02 | SUNE | 0.118% | 374.3% | 671 |
| OMI@2004-01-02 | OMI | -0.114% | -363.5% | 2227 |
| ITT@2004-01-02 | ITT | -0.105% | -332.7% | 2377 |
| NIHD@2004-01-02 | NIHD | 0.103% | 326.6% | 280 |
| CRR@2004-01-02 | CRR | -0.100% | -318.1% | 1581 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-07 | NIHD@2004-01-02 | NIHD | -0.03977 | -24.4% | 0.9696% | 308.7% |  |
| 2012-08-06 | NIHD@2004-01-02 | NIHD | -0.03994 | 18.8% | -0.7519% | -239.4% |  |
| 2012-09-20 | NIHD@2004-01-02 | NIHD | -0.02930 | 17.5% | -0.5114% | -162.8% |  |
| 2012-08-03 | ITT@2004-01-02 | ITT | -0.04027 | 11.5% | -0.4630% | -147.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00472 | 98.0% | -0.4628% | -147.3% |  |
| 2013-10-31 | CRR@2004-01-02 | CRR | -0.01573 | 28.3% | -0.4454% | -141.8% |  |
| 2012-07-25 | NIHD@2004-01-02 | NIHD | -0.04419 | -9.9% | 0.4379% | 139.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00525 | 81.4% | -0.4269% | -135.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00484 | -87.3% | 0.4228% | 134.6% | yes |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03167 | -12.9% | 0.4077% | 129.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 32778% of the gross P&L (35% of the absolute contributions); top 10 names: 3077%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.07% against -0.01%).
- Against the market: long side 0.52% a year (Sharpe 0.45), short side -0.52% (Sharpe -0.21; positive = its names lagged the market); long share -36029%. Raw: long 7.98%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2224% | -0.32% | -0.21 | 0.26 |
| mid | -5190% | 0.75% | 0.49 | 0.30 |
| high | 3066% | -0.44% | -0.31 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.174% | -1207.4% | 671 |
| COH@2004-01-02 | TPR | -0.139% | 959.6% | 2358 |
| SGRY@2015-10-01 | SGRY | -0.128% | 889.7% | 464 |
| MRO@2004-01-02 | MRO | -0.122% | 847.8% | 2295 |
| FMI@2013-09-25 |  | -0.114% | 792.0% | 862 |
| INSP@2004-01-02 | BCOR | -0.114% | 789.8% | 2358 |
| CREE@2004-01-02 | WOLF | -0.105% | 725.2% | 2358 |
| GME@2004-01-02 | GME | 0.105% | -725.0% | 2126 |
| SYNA@2004-01-02 | SYNA | -0.104% | 720.7% | 2358 |
| NTN@2004-01-02 | BTX | 0.103% | -715.3% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01381 | -87.3% | 1.2065% | -836.4% | yes |
| 2012-08-07 | NIHD@2004-01-02 | NIHD | -0.03451 | -24.4% | 0.8414% | -583.3% |  |
| 2012-08-06 | NIHD@2004-01-02 | NIHD | -0.03674 | 18.8% | -0.6916% | 479.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00685 | 98.0% | -0.6708% | 465.0% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01384 | 45.6% | -0.6315% | 437.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | -0.01410 | 41.7% | -0.5881% | 407.7% |  |
| 2014-02-06 | AKAM@2004-01-02 | AKAM | -0.02366 | 20.6% | -0.4869% | 337.5% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | -0.01250 | -38.4% | 0.4800% | -332.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01266 | 37.7% | -0.4767% | 330.5% |  |
| 2013-01-31 | CBT@2004-01-02 | CBT | -0.03624 | -12.9% | 0.4665% | -323.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.32 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **48,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
