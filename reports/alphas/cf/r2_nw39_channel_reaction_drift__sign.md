# r2_nw39_channel_reaction_drift__sign

Composite with x = sign(z[k]) (the direction of the reaction only).

Family NW, catalogue idea NW39; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.81** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.79 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.49 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 23% / 41% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.21 |
| Sharpe, net, traded one session later | 1.34 |
| Sharpe, net of the cost model ($100M) | 0.76 |
| annual return, net of 5 bps | 2.84% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 2.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.81 | 1.36 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.91 | 0.23 |
| residual Sharpe after momentum and reversal | 1.79 | 1.31 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.01 |
| rank IC x 100 | 0.18 | 0.10 |
| IC t-stat | 2.16 | 1.14 |
| P&L t-stat, gross, unsmoothed | 1.49 | 0.37 |
| Sharpe, gross, best-net half-life | 1.77 | 1.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 | 0.93 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.81 | **1.79** | 0.04 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.91 | 0.92 | 0.02 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | 0.17 | 0.02 | 0.02 | 0.08 | 0.12 | 0.02 | 0.00 | -0.18 | -0.08 | -0.17 | -0.08 | -0.23 | 0.06 | 0.11 | 1.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.91 | -2.49% | 5.81% | 46.1% |
| 2 | 0.07 | 1.19 | 0.21% | 3.21% | 25.5% |
| 5 | 0.59 | 1.53 | 1.49% | 2.13% | 16.9% |
| 10 | 0.99 | 1.75 | 2.21% | 1.46% | 11.6% |
| 20 | 1.21 | 1.81 | 2.57% | 1.00% | 8.0% |
| 40 | 1.31 | 1.77 | 2.84% | 0.74% | 5.9% |
| 60 | 1.22 | 1.61 | 2.79% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | 0.20 | 0.08 | 0.16 | 0.20 | 0.10 | 0.07 | 0.11 | 0.17 | 0.23 | 0.21 | 0.09 | 0.10 | 0.10 | 0.03 | 0.05 | 0.03 | 0.10 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | 1.79 | 1.23 | 1.32 | -0.09 | 1.61 | 1.16 |
| 2023 | 0.09 | 1.83 | 1.20 | 0.42 | -1.28 | 1.94 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.81

- Top 1% of name-days: 55% of the gross P&L (23% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 2.92% against 3.83%).
- Against the market: long side 1.45% a year (Sharpe 0.51), short side 2.37% (Sharpe 0.94; positive = its names lagged the market); long share 38%. Raw: long 2.34%, short 1.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.28% | 1.01 | 0.20 |
| mid | 75% | 2.87% | 1.85 | 0.25 |
| high | -8% | -0.32% | -0.22 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DWAC@2021-09-30 | DWAC | 0.355% | 9.3% | 312 |
| ZYME@2017-04-28 | ZYME | 0.297% | 7.8% | 501 |
| AEHR@2004-01-02 | AEHR | 0.275% | 7.2% | 501 |
| GOEV@2020-12-22 | GOEV | -0.242% | -6.3% | 82 |
| PRVB@2018-07-24 |  | 0.239% | 6.3% | 70 |
| APLD@2022-04-13 | APLD | 0.213% | 5.6% | 85 |
| TGTX@2013-05-30 | TGTX | 0.213% | 5.6% | 311 |
| LNTH@2015-06-25 | LNTH | 0.197% | 5.2% | 501 |
| BBIO@2019-06-27 | BBIO | 0.193% | 5.1% | 501 |
| SNAP@2017-03-02 | SNAP | -0.188% | -4.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.01148 | 66.5% | 0.7633% | 10.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00201 | 259.7% | 0.5222% | 6.9% |  |
| 2023-07-06 | APLD@2022-04-13 | APLD | -0.02724 | -14.2% | 0.3856% | 5.1% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00282 | 118.4% | 0.3338% | 4.4% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.01672 | 19.7% | -0.3289% | -4.3% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00627 | 49.9% | 0.3126% | 4.1% |  |
| 2022-10-13 | DWAC@2021-09-30 | DWAC | 0.01933 | 14.7% | 0.2834% | 3.7% |  |
| 2023-07-05 | APLD@2022-04-13 | APLD | -0.02827 | -9.5% | 0.2681% | 3.5% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | 0.00515 | 50.3% | 0.2589% | 3.4% |  |
| 2022-05-03 | HRMY@2020-08-19 | HRMY | -0.01352 | -17.6% | 0.2374% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: 32% of the gross P&L (11% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.76% against 3.57%).
- Against the market: long side 0.64% a year (Sharpe 0.16), short side 2.88% (Sharpe 0.77; positive = its names lagged the market); long share 18%. Raw: long 1.61%, short 1.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.56% | 0.67 | 0.16 |
| mid | 68% | 2.42% | 1.07 | 0.21 |
| high | -11% | -0.41% | -0.13 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CHRS@2014-11-06 | CHRS | -0.835% | -23.4% | 88 |
| NVAX@2004-01-02 | NVAX | 0.745% | 20.9% | 218 |
| MRNA@2018-12-07 | MRNA | 0.584% | 16.4% | 268 |
| FHC@2007-07-09 | VERU | -0.542% | -15.2% | 51 |
| KPTI@2013-11-06 | KPTI | -0.540% | -15.1% | 40 |
| SNAP@2017-03-02 | SNAP | -0.521% | -14.6% | 167 |
| FRC@2010-12-09 |  | -0.486% | -13.6% | 50 |
| CFVI@2021-04-14 | RUM | 0.440% | 12.3% | 90 |
| AMC@2013-12-18 | AMC | -0.401% | -11.2% | 133 |
| LNTH@2015-06-25 | LNTH | 0.396% | 11.1% | 38 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-04-28 | FRC@2010-12-09 | FRC | 0.02238 | -43.3% | -0.9689% | -13.6% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.01279 | 58.8% | -0.7521% | -10.6% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.01448 | 49.9% | 0.7223% | 10.2% |  |
| 2022-11-10 | FHC@2007-07-09 | VERU | 0.01209 | -53.6% | -0.6476% | -9.1% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.01343 | -42.0% | -0.5635% | -7.9% |  |
| 2023-01-04 | NVAX@2004-01-02 | NVAX | 0.03441 | 15.7% | 0.5412% | 7.6% |  |
| 2023-05-01 | FRC@2010-12-09 |  | 0.01749 | -30.0% | -0.5247% | -7.4% |  |
| 2023-05-03 | QTRX@2017-12-07 | QTRX | 0.01439 | 33.7% | 0.4843% | 6.8% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | -0.01189 | -40.4% | 0.4808% | 6.8% |  |
| 2023-12-18 | X@2004-01-02 | X | 0.01707 | 26.1% | 0.4454% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.30 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **5,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
