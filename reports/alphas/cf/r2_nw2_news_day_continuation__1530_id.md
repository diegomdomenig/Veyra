# r2_nw2_news_day_continuation__1530_id

[1530] as __1530 scoring the intraday part: the open -> 15:30 move of t (row t), then the open -> close move zi[t] (later rows), each over its own sigma63.

Family NW, catalogue idea NW2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | -0.93 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / -0.90 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / -0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 23% / 8% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0029 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.45% / 2.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.42 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.93 | -0.95 |
| residual Sharpe after momentum and reversal | 0.61 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.36 |
| rank IC x 100 | -0.07 | -0.13 |
| IC t-stat | -0.73 | -1.28 |
| P&L t-stat, gross, unsmoothed | -1.31 | -1.40 |
| Sharpe, gross, best-net half-life | 0.62 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.61** | 0.10 | -0.06 | 0.07 |
| unsmoothed (h0) | -0.93 | -0.90 | -0.23 | -0.46 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | -0.10 | 0.10 | -0.04 | -0.22 | 0.22 | 0.06 | 0.06 | 0.18 | -0.02 | -0.01 | 0.11 | 0.02 | 0.08 | 0.13 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.93 | -22.60% | 10.48% | 83.2% |
| 2 | -1.94 | -1.23 | -13.86% | 4.86% | 38.6% |
| 5 | -1.34 | -0.70 | -6.36% | 2.78% | 22.0% |
| 10 | -0.55 | 0.01 | -1.93% | 1.71% | 13.6% |
| 20 | 0.02 | 0.51 | 0.06% | 1.07% | 8.5% |
| 40 | 0.19 | 0.62 | 0.46% | 0.76% | 6.0% |
| 60 | -0.01 | 0.36 | -0.03% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.05 | -0.04 | 0.01 | 0.02 | 0.06 | 0.03 | 0.04 | -0.11 | -0.03 | 0.09 | 0.09 | 0.15 | 0.04 | 0.20 | 0.29 | 0.09 | 0.07 | -0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.02 | 1.24 | 0.80 | -0.59 | -1.75 | 1.24 | 0.80 |
| 2023 | -0.16 | 0.03 | -0.38 | -1.18 | -1.88 | 0.03 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: 26% of the gross P&L (23% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.25% against 1.46%).
- Against the market: long side -1.45% a year (Sharpe -0.73), short side 2.92% (Sharpe 1.24; positive = its names lagged the market); long share -98%. Raw: long -0.54%, short 2.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.74% | 0.48 | 0.28 |
| mid | 55% | 0.80% | 0.52 | 0.33 |
| high | -5% | -0.07% | -0.05 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APRN@2017-06-29 | APRN | 0.465% | 31.8% | 21 |
| CABA@2019-10-25 | CABA | -0.457% | -31.3% | 37 |
| VTYX@2021-10-21 | VTYX | 0.419% | 28.6% | 214 |
| PTIE@2004-01-02 | SAVA | 0.373% | 25.5% | 501 |
| FRC@2010-12-09 |  | -0.321% | -21.9% | 333 |
| HAQ.U@2005-07-29 | ALT | -0.300% | -20.5% | 230 |
| RETA@2016-05-26 |  | -0.276% | -18.9% | 439 |
| SMCI@2007-03-29 | SMCI | -0.252% | -17.2% | 363 |
| TPTX@2019-04-17 |  | 0.237% | 16.2% | 168 |
| VRX@2004-01-02 | BHC | 0.226% | 15.5% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00271 | 198.9% | -0.5390% | -18.5% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00602 | -80.6% | 0.4854% | 16.7% | yes |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00377 | 118.4% | 0.4462% | 15.3% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | -0.00511 | -63.8% | 0.3263% | 11.2% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00451 | 65.7% | 0.2962% | 10.2% |  |
| 2022-10-05 | HAQ.U@2005-07-29 | ALT | 0.03768 | -7.7% | -0.2898% | -10.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00106 | 268.1% | 0.2855% | 9.8% |  |
| 2022-10-05 | APRN@2017-06-29 | APRN | -0.03857 | -7.3% | 0.2829% | 9.7% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | -0.00511 | -53.6% | 0.2735% | 9.4% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | 0.00541 | -47.1% | -0.2549% | -8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.93

- Top 1% of name-days: 82% of the gross P&L (17% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe -0.72 (return a year -6.54% against -11.87%).
- Against the market: long side -1.70% a year (Sharpe -0.25), short side -10.21% (Sharpe -0.93; positive = its names lagged the market); long share 14%. Raw: long -0.68%, short -11.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.52% | 0.10 | 0.26 |
| mid | 107% | -12.71% | -1.22 | 0.30 |
| high | -3% | 0.32% | 0.05 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -5.431% | 45.8% | 25 |
| SWTX@2019-09-13 | SWTX | 2.034% | -17.1% | 34 |
| DWAC@2021-09-30 | DWAC | -1.833% | 15.4% | 78 |
| GOSS@2019-02-08 | GOSS | 1.669% | -14.1% | 10 |
| ABMD@2004-01-02 | ABMD | -1.561% | 13.1% | 30 |
| TGTX@2013-05-30 | TGTX | 1.489% | -12.5% | 40 |
| FHC@2007-07-09 | VERU | -1.387% | 11.7% | 20 |
| SBNY@2004-03-23 |  | 1.113% | -9.4% | 24 |
| ZYME@2017-04-28 | ZYME | -1.109% | 9.3% | 43 |
| SIVB@2004-01-02 |  | 0.981% | -8.3% | 10 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.05895 | 198.9% | -11.7253% | 49.7% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | -0.06164 | 49.9% | -3.0748% | 13.0% |  |
| 2022-12-29 | TGTX@2013-05-30 | TGTX | 0.09992 | 22.9% | 2.2914% | -9.7% |  |
| 2022-07-14 | GOSS@2019-02-08 | GOSS | 0.13030 | 16.2% | 2.1100% | -8.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.03676 | -55.0% | 2.0219% | -8.6% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.05851 | -33.3% | -1.9494% | 8.3% |  |
| 2023-03-14 | FRC@2010-12-09 | FRC | 0.07207 | 27.0% | 1.9445% | -8.2% |  |
| 2023-02-21 | RTRX@2014-01-10 | TVTX | -0.08862 | 19.5% | -1.7306% | 7.3% |  |
| 2023-05-15 | AVII@2004-01-02 | SRPT | -0.05523 | 30.8% | -1.6997% | 7.2% |  |
| 2023-05-01 | FRC@2010-12-09 |  | -0.05316 | -30.0% | 1.5947% | -6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.01 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **1,702**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
