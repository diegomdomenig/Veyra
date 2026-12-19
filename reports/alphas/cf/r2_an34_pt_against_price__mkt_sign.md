# r2_an34_pt_against_price__mkt_sign

As mkt with x = sign(dT).

Family AN, catalogue idea AN34; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.39 / 1.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.39 / 1.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 12% / 48% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0096 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.03 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 4.66% |
| daily turnover | 12.9% |
| cost-model cost a year | 6.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.69% / 1.79% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.80.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.28 |
| residual Sharpe after momentum and reversal | 1.39 | 1.22 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.26 |
| rank IC x 100 | 0.21 | 0.35 |
| IC t-stat | 1.47 | 1.99 |
| P&L t-stat, gross, unsmoothed | 1.71 | 1.70 |
| Sharpe, gross, best-net half-life | 1.45 | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.03 | 1.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.39** | 0.17 | -0.01 | 0.07 |
| unsmoothed (h0) | 1.45 | 1.39 | 0.17 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.08 | 0.01 | 0.05 | -0.07 | 0.29 | 0.02 | -0.01 | 0.07 | -0.15 | -0.04 | -0.06 | -0.01 | 0.07 | 0.15 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.03 | 1.45 | 4.66% | 1.63% | 12.9% |
| 2 | 0.83 | 1.17 | 3.63% | 1.22% | 9.7% |
| 5 | 0.69 | 0.99 | 2.86% | 1.00% | 8.0% |
| 10 | 0.66 | 0.93 | 2.55% | 0.82% | 6.5% |
| 20 | 0.56 | 0.81 | 2.01% | 0.65% | 5.2% |
| 40 | 0.32 | 0.55 | 1.05% | 0.52% | 4.2% |
| 60 | 0.07 | 0.29 | 0.21% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.24 | 0.23 | 0.25 | 0.24 | 0.25 | 0.22 | 0.18 | 0.13 | 0.13 | 0.15 | 0.17 | 0.15 | 0.18 | 0.12 | 0.18 | 0.24 | 0.20 | 0.20 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 3.21 | 2.83 | 3.21 | 2.83 | 3.21 | 2.83 |
| 2023 | 0.02 | -0.83 | -1.30 | -0.83 | -1.30 | -0.83 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 6.22% against 6.54%).
- Against the market: long side 4.69% a year (Sharpe 1.14), short side 1.79% (Sharpe 0.44; positive = its names lagged the market); long share 72%. Raw: long 5.62%, short 0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.04% | 0.02 | 0.14 |
| mid | 17% | 1.14% | 0.44 | 0.32 |
| high | 82% | 5.36% | 1.59 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | 0.756% | 11.6% | 320 |
| BBBY@2004-01-02 | BBBY | 0.637% | 9.8% | 91 |
| FTCH@2018-09-21 | FTCH | 0.589% | 9.0% | 111 |
| AFRM@2021-01-13 | AFRM | -0.465% | -7.1% | 324 |
| UPST@2020-12-16 | UPST | 0.463% | 7.1% | 224 |
| TSLA@2010-06-29 | TSLA | -0.442% | -6.8% | 386 |
| PLUG@2004-01-02 | PLUG | 0.424% | 6.5% | 84 |
| EVA@2015-04-29 | EVA | 0.412% | 6.3% | 21 |
| AVAN@2008-04-07 | CLDX | 0.399% | 6.1% | 79 |
| USM@2004-01-02 | USM | 0.396% | 6.1% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.01894 | -43.1% | 0.8159% | 6.3% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00759 | 92.9% | 0.7054% | 5.4% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | 0.02461 | -28.1% | -0.6910% | -5.3% |  |
| 2022-12-01 | FTCH@2018-09-21 | FTCH | -0.01469 | -35.1% | 0.5151% | 4.0% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00975 | 45.4% | -0.4431% | -3.4% |  |
| 2022-05-18 | TGT@2004-01-02 | TGT | -0.01605 | -24.9% | 0.4001% | 3.1% |  |
| 2022-07-28 | PLUG@2004-01-02 | PLUG | 0.01488 | 25.9% | 0.3854% | 3.0% |  |
| 2022-05-06 | AXSM@2015-11-19 | AXSM | -0.01933 | -18.8% | 0.3640% | 2.8% |  |
| 2022-05-26 | AFRM@2021-01-13 | AFRM | 0.01630 | 21.7% | 0.3541% | 2.7% |  |
| 2023-03-14 | FCBP@2004-01-02 | PACW | 0.01000 | 33.8% | 0.3386% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.28 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **7,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
