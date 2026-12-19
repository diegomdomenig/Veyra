# r2_nw41_rumor_unconfirmed_fade__k5_band

Post-hoc: band 2-10% and start at row k+5, 15 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.38 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.31 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 41% / -102% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0064 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.51% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.34 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.34 |
| residual Sharpe after momentum and reversal | 0.38 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.28 |
| rank IC x 100 | -0.16 | -0.25 |
| IC t-stat | -0.32 | -0.56 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.47 |
| Sharpe, gross, best-net half-life | 0.38 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 5 | 2 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.38 | **0.38** | -0.08 | 0.14 | 0.03 |
| unsmoothed (h0) | 0.33 | 0.35 | -0.10 | 0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.03 | -0.01 | -0.06 | -0.03 | 0.02 | -0.07 | -0.12 | 0.06 | -0.14 | 0.05 | 0.01 | 0.12 | 0.06 | 0.04 | 0.10 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.33 | -1.04% | 2.45% | 19.4% |
| 2 | -0.02 | 0.36 | -0.10% | 1.56% | 12.4% |
| 5 | 0.05 | 0.38 | 0.21% | 1.14% | 9.0% |
| 10 | -0.04 | 0.25 | -0.15% | 0.84% | 6.6% |
| 20 | 0.01 | 0.27 | 0.04% | 0.60% | 4.8% |
| 40 | -0.03 | 0.21 | -0.08% | 0.46% | 3.6% |
| 60 | -0.06 | 0.17 | -0.17% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.08 | -0.11 | 0.09 | 0.14 | 0.14 | 0.06 | 0.25 | 0.30 | 0.43 | 0.49 | 0.47 | 0.66 | 0.38 | 0.45 | 0.59 | 0.74 | 0.89 | 0.76 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.03 | 0.44 | 0.12 | 0.57 | 0.05 | 0.44 | 0.12 |
| 2023 | 0.72 | 0.31 | -0.02 | 0.07 | -0.50 | 0.31 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.38

- Top 1% of name-days: 36% of the gross P&L (41% of the absolute contributions); top 10 names: -102%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.31% against 1.60%).
- Against the market: long side 1.08% a year (Sharpe 0.39), short side 0.51% (Sharpe 0.10; positive = its names lagged the market); long share 68%. Raw: long 1.99%, short -0.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.35% | 0.68 | 0.20 |
| mid | 50% | 0.80% | 0.31 | 0.28 |
| high | -34% | -0.54% | -0.15 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.811% | -50.8% | 501 |
| FOUR@2020-06-05 | FOUR | -0.734% | -46.0% | 501 |
| COIN@2021-04-14 | COIN | -0.687% | -43.0% | 438 |
| SNAP@2017-03-02 | SNAP | 0.595% | 37.2% | 501 |
| AUPH@2014-09-02 | AUPH | 0.561% | 35.1% | 462 |
| UAA@2016-12-07 | UAA | -0.557% | -34.9% | 501 |
| PTON@2019-09-26 | PTON | 0.526% | 32.9% | 479 |
| TGTX@2013-05-30 | TGTX | -0.513% | -32.1% | 416 |
| RIVN@2021-11-10 | RIVN | -0.505% | -31.6% | 291 |
| RAD@2004-01-02 | RAD | 0.494% | 30.9% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.04254 | -39.1% | 1.6627% | 52.4% |  |
| 2022-11-10 | WIX@2013-11-06 | WIX | -0.05736 | 20.4% | -1.1691% | -36.8% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.04293 | 24.0% | -1.0298% | -32.4% |  |
| 2022-08-11 | SIX@2010-06-21 | SIX | -0.04685 | -18.2% | 0.8513% | 26.8% |  |
| 2022-08-18 | RAD@2004-01-02 | RAD | -0.04378 | -18.5% | 0.8081% | 25.4% |  |
| 2023-05-03 | SMCI@2007-03-29 | SMCI | -0.02664 | 28.3% | -0.7530% | -23.7% |  |
| 2022-07-20 | NEWR@2014-12-12 | NEWR | -0.04071 | 17.5% | -0.7137% | -22.5% |  |
| 2023-01-27 | COIN@2021-04-14 | COIN | -0.04528 | 15.7% | -0.7132% | -22.5% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.01967 | -35.0% | 0.6889% | 21.7% |  |
| 2022-07-26 | AUPH@2014-09-02 | AUPH | -0.04155 | -16.0% | 0.6649% | 20.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 275% of the gross P&L (46% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.40% against 1.64%).
- Against the market: long side 0.15% a year (Sharpe 0.05), short side 1.49% (Sharpe 0.27; positive = its names lagged the market); long share 9%. Raw: long -0.56%, short 2.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.21 |
| mid | 98% | 1.61% | 0.52 | 0.26 |
| high | 3% | 0.05% | 0.01 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOUR@2020-06-05 | FOUR | -1.304% | -79.4% | 480 |
| AUPH@2014-09-02 | AUPH | 1.174% | 71.5% | 447 |
| RIVN@2021-11-10 | RIVN | -0.740% | -45.1% | 270 |
| ROKU@2017-09-28 | ROKU | 0.721% | 43.9% | 480 |
| VTIQ@2018-06-11 | NKLA | 0.685% | 41.7% | 169 |
| SG@2021-11-18 | SG | 0.674% | 41.1% | 257 |
| AMD@2004-01-02 | AMD | -0.671% | -40.9% | 480 |
| GS@2004-01-02 | GS | -0.658% | -40.1% | 480 |
| COIN@2021-04-14 | COIN | -0.658% | -40.1% | 417 |
| VIA.B@2004-01-02 | PARA | 0.599% | 36.5% | 480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.04957 | -39.1% | 1.9375% | 59.3% |  |
| 2022-11-10 | WIX@2013-11-06 | WIX | -0.08194 | 20.4% | -1.6702% | -51.2% |  |
| 2022-07-26 | AUPH@2014-09-02 | AUPH | -0.06237 | -16.0% | 0.9979% | 30.6% |  |
| 2022-07-20 | NEWR@2014-12-12 | NEWR | -0.05254 | 17.5% | -0.9210% | -28.2% |  |
| 2023-08-16 | IIVI@2004-01-02 | COHR | -0.03010 | -29.9% | 0.8988% | 27.5% |  |
| 2022-11-04 | WIX@2013-11-06 | WIX | -0.07177 | -12.4% | 0.8917% | 27.3% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.03711 | 24.0% | -0.8903% | -27.3% |  |
| 2022-08-11 | RAD@2004-01-02 | RAD | -0.07005 | 12.1% | -0.8459% | -25.9% |  |
| 2022-12-01 | VRX@2004-01-02 | BHC | -0.08851 | 9.5% | -0.8435% | -25.8% |  |
| 2022-08-18 | RAD@2004-01-02 | RAD | -0.04483 | -18.5% | 0.8276% | 25.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | -0.77 | -0.35 |

## Trials

Trials in this window, every evaluation counted: **5,902**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
