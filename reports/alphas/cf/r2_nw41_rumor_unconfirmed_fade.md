# r2_nw41_rumor_unconfirmed_fade

Fade unconfirmed takeover rumours: a NARROW rumors-channel article in the close-to-close window of session k with CAR(k-1, k) >= +2%; -zr (CAR over sigma63 sqrt 2, cap 6) on rows k+1 .. k+15, ended from the row a confirming m&a article (W_DEAL word, not rumour-tagged, known_safe) is known; against every other name at 0 (variant a).

Family NW, catalogue idea NW41; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.60 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.76 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 31% / -1% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 1.79% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.52 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.31 | 0.16 |
| residual Sharpe after momentum and reversal | 0.60 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.67 |
| rank IC x 100 | -0.36 | -0.66 |
| IC t-stat | -0.69 | -1.41 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.21 |
| Sharpe, gross, best-net half-life | 0.57 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.35 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.57 | **0.60** | -0.11 | 0.13 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.31 | -0.08 | 0.15 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.12 | -0.11 | -0.03 | -0.05 | -0.11 | -0.16 | -0.14 | 0.08 | -0.09 | 0.03 | 0.04 | 0.08 | 0.09 | 0.10 | 0.15 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.31 | -0.93% | 2.56% | 20.3% |
| 2 | -0.00 | 0.32 | -0.02% | 1.52% | 12.0% |
| 5 | 0.00 | 0.29 | 0.00% | 1.14% | 9.1% |
| 10 | 0.08 | 0.34 | 0.35% | 0.85% | 6.8% |
| 20 | 0.33 | 0.57 | 1.22% | 0.62% | 4.9% |
| 40 | 0.14 | 0.36 | 0.44% | 0.48% | 3.8% |
| 60 | 0.08 | 0.30 | 0.24% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.12 | 0.01 | -0.38 | -0.30 | -0.34 | -0.37 | -0.23 | -0.28 | -0.15 | -0.00 | 0.02 | -0.20 | 0.03 | 0.11 | 0.27 | 0.39 | 0.21 | 0.04 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.46 | 1.33 | 1.11 | 1.09 | 0.68 | 1.33 | 1.11 |
| 2023 | 0.72 | -0.32 | -0.58 | -0.73 | -1.27 | -0.32 | -0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.57

- Top 1% of name-days: -8% of the gross P&L (31% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.52% against 2.10%).
- Against the market: long side 0.27% a year (Sharpe 0.11), short side 1.79% (Sharpe 0.43; positive = its names lagged the market); long share 13%. Raw: long 1.18%, short 0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.31% | 0.19 | 0.20 |
| mid | 50% | 1.04% | 0.40 | 0.29 |
| high | 35% | 0.74% | 0.29 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWS@2020-07-06 | CANO | 0.935% | 44.6% | 103 |
| SG@2021-11-18 | SG | 0.888% | 42.4% | 270 |
| GCT@2022-08-18 | GCT | -0.820% | -39.1% | 40 |
| DWAC@2021-09-30 | DWAC | -0.667% | -31.9% | 312 |
| COIN@2021-04-14 | COIN | -0.580% | -27.7% | 438 |
| CYTK@2004-04-29 | CYTK | -0.544% | -26.0% | 501 |
| CUTR@2004-03-31 | CUTR | 0.493% | 23.5% | 461 |
| TGTX@2013-05-30 | TGTX | -0.386% | -18.4% | 416 |
| MRTX@2013-07-15 | MRTX | 0.335% | 16.0% | 501 |
| TTI@2004-01-02 | TTI | 0.334% | 15.9% | 22 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.03021 | 66.5% | -2.0085% | -48.2% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.02014 | -42.5% | 0.8565% | 20.6% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00931 | 82.5% | -0.7682% | -18.4% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.02081 | -34.8% | 0.7247% | 17.4% |  |
| 2023-12-01 | GCT@2022-08-18 | GCT | -0.03334 | 21.4% | -0.7134% | -17.1% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.02256 | 24.0% | -0.5413% | -13.0% |  |
| 2022-11-09 | DWAC@2021-09-30 | DWAC | -0.02740 | -19.7% | 0.5395% | 13.0% |  |
| 2023-02-07 | OSH@2020-08-06 | OSH | -0.01531 | 29.7% | -0.4553% | -10.9% |  |
| 2022-12-06 | SG@2021-11-18 | SG | -0.04401 | -9.8% | 0.4315% | 10.4% |  |
| 2022-11-16 | DWAC@2021-09-30 | DWAC | -0.02670 | -16.1% | 0.4295% | 10.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 285% of the gross P&L (46% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.35% against 1.88%).
- Against the market: long side -0.84% a year (Sharpe -0.28), short side 2.67% (Sharpe 0.41; positive = its names lagged the market); long share -46%. Raw: long -2.33%, short 4.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.31% | 0.52 | 0.21 |
| mid | 29% | 0.55% | 0.12 | 0.28 |
| high | 1% | 0.02% | 0.00 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DWAC@2021-09-30 | DWAC | -1.941% | -103.4% | 297 |
| JWS@2020-07-06 | CANO | 1.902% | 101.3% | 103 |
| MRTX@2013-07-15 | MRTX | 1.140% | 60.7% | 486 |
| FOUR@2020-06-05 | FOUR | -1.014% | -54.0% | 486 |
| COIN@2021-04-14 | COIN | -0.972% | -51.8% | 423 |
| BBBY@2004-01-02 | BBBY | 0.951% | 50.6% | 190 |
| TGTX@2013-05-30 | TGTX | -0.903% | -48.1% | 401 |
| SG@2021-11-18 | SG | 0.864% | 46.0% | 261 |
| ZI@2020-06-04 | ZI | -0.847% | -45.1% | 486 |
| GME@2004-01-02 | GME | 0.769% | 41.0% | 486 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.05146 | 66.5% | -3.4205% | -91.6% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.05721 | -42.5% | 2.4330% | 65.2% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.02632 | -40.5% | 1.0668% | 28.6% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.03384 | -30.7% | 1.0375% | 27.8% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | -0.03120 | 32.1% | -1.0006% | -26.8% |  |
| 2022-07-26 | AUPH@2014-09-02 | AUPH | -0.06083 | -16.0% | 0.9733% | 26.1% |  |
| 2023-09-11 | RIMM@2004-01-02 | BB | -0.06476 | 14.5% | -0.9374% | -25.1% |  |
| 2022-12-30 | TGTX@2013-05-30 | TGTX | -0.06750 | 13.8% | -0.9281% | -24.9% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.03243 | 26.7% | -0.8650% | -23.2% |  |
| 2022-12-21 | SNTA@2007-02-06 | MDGL | -0.05108 | 15.8% | -0.8056% | -21.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.82 | -0.96 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **5,916**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
