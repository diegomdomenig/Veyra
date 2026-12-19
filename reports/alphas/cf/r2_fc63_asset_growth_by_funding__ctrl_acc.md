# r2_fc63_asset_growth_by_funding__ctrl_acc

Control: accruals on the same book, -(net_income_ttm - cfo_ttm) / AX[4] (__cfo minus the catalogue main); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.56 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.46 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 17% / 67% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.04% / 3.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.28 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.54 | 0.27 |
| residual Sharpe after momentum and reversal | 0.56 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.18 |
| rank IC x 100 | -0.01 | -0.12 |
| IC t-stat | -0.07 | -0.53 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.40 |
| Sharpe, gross, best-net half-life | 0.57 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.30 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.57 | **0.56** | 0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.52 | 0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.12 | 0.27 | 0.14 | 0.07 | 0.06 | 0.03 | 0.02 | -0.04 | -0.21 | -0.29 | -0.43 | -0.32 | -0.37 | 0.13 | 0.30 | 0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.54 | 0.58% | 0.55% | 4.4% |
| 2 | 0.21 | 0.49 | 0.52% | 0.48% | 3.8% |
| 5 | 0.21 | 0.49 | 0.52% | 0.45% | 3.5% |
| 10 | 0.27 | 0.54 | 0.67% | 0.42% | 3.3% |
| 20 | 0.31 | 0.57 | 0.77% | 0.40% | 3.1% |
| 40 | 0.31 | 0.56 | 0.76% | 0.37% | 2.9% |
| 60 | 0.19 | 0.44 | 0.46% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | 0.02 | 0.03 | 0.02 | 0.00 | 0.00 | -0.01 | 0.02 | 0.00 | -0.00 | -0.03 | -0.03 | -0.03 | -0.02 | -0.02 | -0.03 | -0.02 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.30 | 0.26 | 0.00 | -0.21 | -0.51 | 0.26 | 0.00 |
| 2023 | 0.28 | 0.92 | 0.65 | 1.40 | 1.07 | 0.92 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.57

- Top 1% of name-days: 85% of the gross P&L (17% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.09% against 1.41%).
- Against the market: long side -2.04% a year (Sharpe -0.66), short side 3.50% (Sharpe 1.42; positive = its names lagged the market); long share -141%. Raw: long -1.17%, short 2.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.12 | 0.31 |
| mid | 13% | 0.18% | 0.14 | 0.35 |
| high | 75% | 1.06% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.413% | 29.2% | 481 |
| AEHR@2004-01-02 | AEHR | -0.268% | -19.0% | 501 |
| APPY@2007-08-28 | RIOT | 0.263% | 18.6% | 421 |
| SMCI@2007-03-29 | SMCI | -0.223% | -15.7% | 376 |
| SI@2019-11-07 | SI | 0.211% | 14.9% | 314 |
| JWS@2020-07-06 | CANO | 0.192% | 13.6% | 103 |
| RYTM@2017-10-05 | RYTM | 0.192% | 13.6% | 389 |
| RDFN@2017-07-28 | RDFN | 0.179% | 12.7% | 420 |
| EVA@2015-04-29 | EVA | -0.170% | -12.0% | 378 |
| CLSK@2020-01-24 | CLSK | 0.164% | 11.6% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00125 | 259.7% | 0.3245% | 11.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00364 | 82.8% | -0.3010% | -10.7% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00242 | 82.0% | 0.1986% | 7.1% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00338 | 50.6% | 0.1713% | 6.1% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00347 | -45.6% | 0.1583% | 5.6% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00319 | -49.0% | -0.1563% | -5.6% |  |
| 2023-05-10 | UPST@2020-12-16 | UPST | -0.00433 | 34.6% | -0.1499% | -5.3% |  |
| 2023-11-02 | RELY@2021-09-23 | RELY | -0.00465 | -31.9% | 0.1481% | 5.3% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00286 | 51.2% | -0.1463% | -5.2% |  |
| 2022-12-07 | CVNA@2017-04-28 | CVNA | -0.00308 | -42.9% | 0.1324% | 4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.03% against 1.38%).
- Against the market: long side -2.04% a year (Sharpe -0.65), short side 3.45% (Sharpe 1.40; positive = its names lagged the market); long share -144%. Raw: long -1.16%, short 2.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.10% | -0.07 | 0.31 |
| mid | -2% | -0.02% | -0.02 | 0.36 |
| high | 109% | 1.51% | 1.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.529% | 38.3% | 368 |
| AEHR@2004-01-02 | AEHR | -0.279% | -20.2% | 501 |
| SI@2019-11-07 | SI | 0.270% | 19.6% | 314 |
| EGRX@2014-02-12 | EGRX | 0.208% | 15.0% | 412 |
| JWS@2020-07-06 | CANO | 0.193% | 14.0% | 103 |
| SILK@2019-04-04 | SILK | -0.190% | -13.8% | 210 |
| RDFN@2017-07-28 | RDFN | 0.181% | 13.1% | 148 |
| APPY@2007-08-28 | RIOT | 0.178% | 12.9% | 213 |
| ARQT@2020-01-31 | ARQT | -0.174% | -12.6% | 183 |
| SMCI@2007-03-29 | SMCI | -0.165% | -12.0% | 298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00130 | 259.7% | 0.3367% | 12.3% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00330 | 82.8% | -0.2732% | -9.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00268 | 82.0% | 0.2198% | 8.0% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00324 | 50.6% | 0.1643% | 6.0% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00320 | -49.0% | -0.1568% | -5.7% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | -0.00339 | -44.2% | 0.1499% | 5.5% |  |
| 2023-05-10 | UPST@2020-12-16 | UPST | -0.00426 | 34.6% | -0.1475% | -5.4% |  |
| 2023-11-02 | RELY@2021-09-23 | RELY | -0.00454 | -31.9% | 0.1445% | 5.3% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00272 | 51.2% | -0.1395% | -5.1% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | -0.00304 | -45.6% | 0.1386% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | 0.01 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **6,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
