# r2_fc63_asset_growth_by_funding__cfo

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash, in place of net income); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.62 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.71 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 15% / 23% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 2.69 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.15% / 2.99% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.70 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.70 |
| residual Sharpe after momentum and reversal | 0.62 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.77 |
| rank IC x 100 | 0.57 | 0.81 |
| IC t-stat | 2.69 | 3.20 |
| P&L t-stat, gross, unsmoothed | 0.82 | 1.06 |
| Sharpe, gross, best-net half-life | 0.64 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.57 |
| best-net half-life | 40 | 40 |
| style R² | 0.56 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.64 | **0.62** | 0.22 | -0.05 | 0.15 |
| unsmoothed (h0) | 0.59 | 0.56 | 0.24 | -0.04 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.35 | -0.35 | 0.00 | -0.08 | -0.28 | 0.35 | 0.10 | 0.02 | 0.26 | 0.03 | 0.07 | 0.65 | 0.12 | -0.05 | 0.56 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.59 | 1.03% | 0.52% | 4.1% |
| 2 | 0.30 | 0.53 | 0.91% | 0.46% | 3.6% |
| 5 | 0.29 | 0.51 | 0.86% | 0.43% | 3.4% |
| 10 | 0.31 | 0.53 | 0.92% | 0.41% | 3.2% |
| 20 | 0.38 | 0.59 | 1.11% | 0.38% | 3.1% |
| 40 | 0.43 | 0.64 | 1.27% | 0.36% | 2.9% |
| 60 | 0.40 | 0.60 | 1.17% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.54 | 0.54 | 0.54 | 0.54 | 0.55 | 0.52 | 0.49 | 0.50 | 0.49 | 0.47 | 0.45 | 0.45 | 0.45 | 0.44 | 0.41 | 0.42 | 0.46 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.52 | 0.84 | 0.64 | 0.55 | 0.30 | 0.84 | 0.64 |
| 2023 | 0.62 | 0.40 | 0.18 | 0.64 | 0.38 | 0.40 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.64

- Top 1% of name-days: -94% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.03% against 1.88%).
- Against the market: long side -1.15% a year (Sharpe -0.48), short side 2.99% (Sharpe 0.96; positive = its names lagged the market); long share -63%. Raw: long -0.23%, short 2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.96% | 0.75 | 0.32 |
| mid | -5% | -0.09% | -0.05 | 0.35 |
| high | 53% | 1.01% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.357% | 19.0% | 378 |
| PRVB@2018-07-24 |  | -0.180% | -9.5% | 81 |
| MRVI@2020-11-20 | MRVI | -0.170% | -9.0% | 460 |
| AEHR@2004-01-02 | AEHR | 0.151% | 8.0% | 501 |
| GSHD@2018-04-27 | GSHD | 0.148% | 7.9% | 501 |
| OPHT@2013-09-25 |  | -0.145% | -7.7% | 375 |
| ELF@2016-09-22 | ELF | 0.142% | 7.5% | 501 |
| SIGA@2004-01-02 | SIGA | -0.142% | -7.5% | 274 |
| MCAC@2020-08-31 | PLBY | 0.135% | 7.2% | 168 |
| BCC@2013-02-06 | BCC | 0.129% | 6.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00154 | 259.7% | -0.4008% | -10.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00384 | -67.2% | 0.2579% | 6.9% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00497 | -45.6% | -0.2267% | -6.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00199 | 68.4% | -0.1358% | -3.6% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | 0.00445 | -30.2% | -0.1347% | -3.6% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00208 | -62.6% | 0.1302% | 3.5% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00143 | 82.8% | -0.1186% | -3.2% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00177 | 66.3% | -0.1172% | -3.1% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00206 | 56.0% | -0.1155% | -3.1% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00220 | 50.6% | 0.1116% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: -157% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.08% against 1.80%).
- Against the market: long side -1.17% a year (Sharpe -0.46), short side 2.93% (Sharpe 0.94; positive = its names lagged the market); long share -67%. Raw: long -0.25%, short 2.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.05% | 0.75 | 0.32 |
| mid | -13% | -0.23% | -0.13 | 0.35 |
| high | 55% | 0.98% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.404% | 22.5% | 378 |
| ELF@2016-09-22 | ELF | 0.195% | 10.9% | 288 |
| PRVB@2018-07-24 |  | -0.178% | -9.9% | 81 |
| GSHD@2018-04-27 | GSHD | 0.163% | 9.1% | 468 |
| OPHT@2013-09-25 |  | -0.152% | -8.5% | 375 |
| UBNT@2011-10-14 | UI | 0.152% | 8.4% | 252 |
| INSW@2016-12-01 | INSW | -0.150% | -8.4% | 389 |
| MRVI@2020-11-20 | MRVI | -0.144% | -8.0% | 361 |
| NEO@2012-12-10 | NEO | 0.142% | 7.9% | 152 |
| SIGA@2004-01-02 | SIGA | -0.138% | -7.7% | 148 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00154 | 259.7% | -0.3990% | -11.1% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00426 | -67.2% | 0.2861% | 8.0% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00488 | -45.6% | -0.2226% | -6.2% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00258 | 69.7% | -0.1797% | -5.0% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00264 | 56.0% | -0.1478% | -4.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00212 | 68.4% | -0.1450% | -4.1% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | 0.00454 | -30.2% | -0.1374% | -3.8% |  |
| 2023-01-09 | RVNC@2014-02-06 | RVNC | -0.00248 | 54.3% | -0.1346% | -3.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00162 | 82.8% | -0.1342% | -3.7% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | -0.00195 | 66.3% | -0.1292% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.58 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **6,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
