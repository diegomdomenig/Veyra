# r2_ma4_credit_leads_equity__baa_k1

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(-dBAA10Y; 1): the news known at the last decision only.

Family MA, catalogue idea MA4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.53** |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.52 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.38 / -0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / 33% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 16.6% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.59% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.53 | 1.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.65 | -1.18 |
| residual Sharpe after momentum and reversal | 1.52 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.09 |
| rank IC x 100 | -0.08 | -0.39 |
| IC t-stat | -0.41 | -1.37 |
| P&L t-stat, gross, unsmoothed | -0.92 | -1.69 |
| Sharpe, gross, best-net half-life | 1.53 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.53 | **1.52** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.65 | -0.64 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | -0.01 | -0.03 | -0.21 | -0.02 | 0.04 | -0.10 | -0.01 | 0.08 | 0.11 | 0.22 | 0.07 | 0.29 | 0.05 | 0.13 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.70 | -0.65 | -14.03% | 12.84% | 101.9% |
| 2 | -4.87 | 0.30 | -8.32% | 8.55% | 67.9% |
| 5 | -3.47 | 0.19 | -6.28% | 6.35% | 50.4% |
| 10 | -2.75 | 0.43 | -4.41% | 4.83% | 38.3% |
| 20 | -1.43 | 0.93 | -2.38% | 3.65% | 29.0% |
| 40 | -0.40 | 1.44 | -0.63% | 2.62% | 20.8% |
| 60 | 0.03 | 1.53 | 0.04% | 2.10% | 16.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.39 | 0.02 | -0.05 | 0.11 | 0.02 | -0.09 | 0.33 | 0.29 | -0.04 | -0.00 | -0.20 | 0.02 | 0.06 | 0.08 | 0.21 | 0.18 | 0.18 | 0.41 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.62 | 1.58 | -0.42 | -2.39 | -9.47 | 1.58 | -0.42 |
| 2023 | 0.47 | 1.48 | 0.50 | 1.09 | -7.90 | 1.48 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.53

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.13% against 2.39%).
- Against the market: long side 2.59% a year (Sharpe 1.86), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share 109%. Raw: long 3.50%, short -1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.11% | 0.10 | 0.33 |
| mid | 86% | 2.04% | 1.97 | 0.33 |
| high | 10% | 0.23% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.288% | 12.1% | 206 |
| BBIO@2019-06-27 | BBIO | 0.196% | 8.2% | 456 |
| KCAC@2020-08-17 | QS | 0.165% | 6.9% | 246 |
| BEAM@2020-02-06 | BEAM | 0.143% | 6.0% | 393 |
| SMCI@2007-03-29 | SMCI | -0.134% | -5.6% | 376 |
| SIGA@2004-01-02 | SIGA | 0.130% | 5.5% | 274 |
| NMRK@2017-12-15 | NMRK | 0.129% | 5.4% | 500 |
| LOVE@2018-06-27 | LOVE | -0.122% | -5.1% | 288 |
| GSAH@2018-07-30 | VRT | 0.120% | 5.0% | 498 |
| PING@2019-09-19 |  | -0.118% | -5.0% | 165 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-09 | BBIO@2019-06-27 | BBIO | 0.02744 | 9.5% | 0.2593% | 5.5% |  |
| 2022-11-10 | AZEK@2020-06-12 | AZEK | 0.01496 | 16.0% | 0.2390% | 5.0% |  |
| 2023-08-10 | APP@2021-04-15 | APP | 0.00887 | 26.5% | 0.2349% | 5.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00090 | 259.7% | 0.2335% | 4.9% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.00778 | -27.9% | 0.2168% | 4.6% |  |
| 2022-03-09 | PGNY@2019-10-25 | PGNY | 0.03091 | 7.0% | 0.2165% | 4.6% |  |
| 2022-11-10 | LOVE@2018-06-27 | LOVE | -0.01538 | 12.1% | -0.1867% | -3.9% |  |
| 2022-02-02 | MGI@2004-07-01 | MGI | 0.02000 | 9.3% | 0.1866% | 3.9% |  |
| 2023-01-09 | KCAC@2020-08-17 | QS | 0.01568 | 11.7% | 0.1835% | 3.9% |  |
| 2022-11-10 | LMND@2020-07-02 | LMND | 0.01112 | 15.8% | 0.1760% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.65

- Top 1% of name-days: 37% of the gross P&L (9% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.45 (return a year -0.65% against -0.95%).
- Against the market: long side 0.84% a year (Sharpe 0.53), short side -1.79% (Sharpe -1.14; positive = its names lagged the market); long share -88%. Raw: long 2.85%, short -3.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 113% | -1.07% | -1.16 | 0.31 |
| mid | -23% | 0.22% | 0.32 | 0.31 |
| high | 10% | -0.09% | -0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWOU@2014-03-28 | TWOU | 0.128% | -13.4% | 344 |
| PRVB@2018-07-24 |  | -0.126% | 13.2% | 80 |
| DDOG@2019-09-19 | DDOG | 0.109% | -11.4% | 481 |
| CTLT@2014-07-31 | CTLT | -0.087% | 9.1% | 483 |
| PRAA@2004-01-02 | PRAA | -0.083% | 8.8% | 483 |
| BEAM@2020-02-06 | BEAM | 0.076% | -8.0% | 377 |
| HLF@2004-12-16 | HLF | -0.074% | 7.8% | 483 |
| EVH@2015-06-05 | EVH | 0.073% | -7.6% | 483 |
| MANH@2004-01-02 | MANH | 0.071% | -7.5% | 483 |
| CROX@2006-02-08 | CROX | -0.070% | 7.3% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00079 | 259.7% | -0.2060% | 10.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00118 | 118.4% | -0.1395% | 7.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00119 | 79.2% | -0.0945% | 5.0% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | 0.00093 | 81.8% | 0.0759% | -4.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00075 | 81.7% | -0.0616% | 3.3% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00022 | 268.1% | -0.0598% | 3.2% |  |
| 2023-08-07 | SAGE@2014-07-18 | SAGE | -0.00110 | -53.6% | 0.0589% | -3.1% |  |
| 2022-11-08 | RCM@2017-03-15 | RCM | 0.00116 | -49.8% | -0.0579% | 3.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00027 | 198.9% | -0.0539% | 2.8% |  |
| 2023-05-05 | LASR@2018-04-26 | LASR | -0.00131 | 38.1% | -0.0501% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | 0.11 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **988**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
