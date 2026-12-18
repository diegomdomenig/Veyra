# r2_pr37_max_on_vs_id__onx_mkt

Minus (overnight MAX ⟂ intraday MAX), both on market-adjusted pieces.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -1.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.30 / -1.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -1.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 13% / -163% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -1.29 |
| IC t-stat (Newey-West, 10 lags) | -1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0033 / -1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.87% / 1.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -1.30 | -1.30 |
| residual Sharpe after momentum and reversal | 0.30 | -0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | -0.52 |
| rank IC x 100 | -0.33 | -0.68 |
| IC t-stat | -1.80 | -2.43 |
| P&L t-stat, gross, unsmoothed | -1.97 | -2.14 |
| Sharpe, gross, best-net half-life | 0.09 | -0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **0.30** | -0.29 | 0.02 | 0.40 |
| unsmoothed (h0) | -1.30 | -1.40 | -0.07 | 0.12 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.09 | -0.25 | 0.08 | 0.04 | 0.23 | -0.62 | -0.12 | -0.02 | -0.21 | -0.06 | -0.06 | 0.14 | -0.01 | -0.13 | 0.50 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.81 | -1.30 | -4.93% | 2.40% | 19.1% |
| 2 | -2.03 | -1.10 | -3.61% | 1.40% | 11.1% |
| 5 | -1.45 | -0.70 | -2.64% | 1.11% | 8.8% |
| 10 | -0.97 | -0.34 | -1.82% | 0.93% | 7.3% |
| 20 | -0.57 | -0.07 | -1.14% | 0.75% | 6.0% |
| 40 | -0.40 | -0.02 | -0.89% | 0.61% | 4.8% |
| 60 | -0.25 | 0.09 | -0.58% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.36 | -0.34 | -0.35 | -0.32 | -0.33 | -0.32 | -0.24 | -0.19 | -0.18 | -0.20 | -0.18 | -0.22 | -0.24 | -0.25 | -0.21 | -0.19 | -0.13 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.86 | 0.16 | -0.15 | -2.13 | -3.56 | 0.16 | -0.15 |
| 2023 | 0.20 | 0.01 | -0.37 | -0.32 | -1.94 | 0.01 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: 30% of the gross P&L (13% of the absolute contributions); top 10 names: -163%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.34% against 0.22%).
- Against the market: long side -0.87% a year (Sharpe -0.51), short side 1.10% (Sharpe 0.84; positive = its names lagged the market); long share -384%. Raw: long 0.03%, short 0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -231% | -0.50% | -0.47 | 0.35 |
| mid | 288% | 0.63% | 0.56 | 0.34 |
| high | 43% | 0.09% | 0.08 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | -0.188% | -86.6% | 333 |
| OM@2020-09-15 | OM | -0.139% | -63.7% | 147 |
| EHTH@2006-10-13 | EHTH | -0.130% | -59.6% | 189 |
| IMGN@2004-01-02 | IMGN | -0.129% | -59.4% | 210 |
| PSAC@2020-09-02 | FFIE | 0.123% | 56.4% | 20 |
| ARQT@2020-01-31 | ARQT | 0.109% | 49.9% | 251 |
| YNDX@2011-05-24 |  | 0.103% | 47.3% | 40 |
| PTGX@2016-08-11 | PTGX | -0.103% | -47.2% | 480 |
| RXDX@2021-03-12 |  | 0.097% | 44.8% | 187 |
| RNA@2020-06-12 | RNA | -0.097% | -44.7% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00131 | 165.7% | 0.2173% | 50.2% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00349 | 50.6% | -0.1767% | -40.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00064 | 259.7% | 0.1668% | 38.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00122 | 135.8% | -0.1658% | -38.3% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00170 | 82.0% | -0.1390% | -32.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00164 | 82.5% | -0.1355% | -31.3% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00188 | 69.3% | 0.1300% | 30.1% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00209 | -49.9% | -0.1043% | -24.1% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.00247 | 40.2% | -0.0992% | -22.9% |  |
| 2023-06-28 | RTP@2020-11-09 | JOBY | -0.00244 | 40.2% | -0.0981% | -22.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.30

- Top 1% of name-days: 1% of the gross P&L (10% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -1.29 (return a year -2.18% against -2.28%).
- Against the market: long side -1.20% a year (Sharpe -1.03), short side -1.06% (Sharpe -0.98; positive = its names lagged the market); long share 53%. Raw: long -0.29%, short -1.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | -0.95% | -0.93 | 0.35 |
| mid | 15% | -0.35% | -0.37 | 0.34 |
| high | 43% | -0.98% | -1.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.179% | 7.8% | 501 |
| RYTM@2017-10-05 | RYTM | -0.119% | 5.2% | 437 |
| ARQT@2020-01-31 | ARQT | 0.113% | -4.9% | 251 |
| FRC@2010-12-09 |  | -0.106% | 4.7% | 333 |
| TGTX@2013-05-30 | TGTX | -0.105% | 4.6% | 416 |
| IMGN@2004-01-02 | IMGN | -0.102% | 4.5% | 210 |
| YMAB@2018-09-21 | YMAB | -0.099% | 4.4% | 210 |
| AI@2020-12-09 | AI | -0.098% | 4.3% | 501 |
| ESTA@2018-07-19 | ESTA | 0.083% | -3.6% | 249 |
| MSTR@2004-01-02 | MSTR | -0.083% | 3.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00120 | 268.1% | -0.3205% | 7.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00122 | 135.8% | -0.1663% | 3.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00062 | 259.7% | -0.1611% | 3.6% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00058 | 165.7% | 0.0965% | -2.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00084 | 109.2% | 0.0921% | -2.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00109 | -83.1% | 0.0910% | -2.0% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00102 | -80.4% | 0.0819% | -1.8% | yes |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00095 | 79.2% | 0.0753% | -1.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00086 | 87.8% | -0.0753% | 1.7% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00126 | 57.7% | 0.0727% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.25 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **1,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
