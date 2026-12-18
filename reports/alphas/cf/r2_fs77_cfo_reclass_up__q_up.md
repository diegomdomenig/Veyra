# r2_fs77_cfo_reclass_up__q_up

Interim periods, upward leg only (-rc), other names 0.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.44 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 50% / -67% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0131 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / -0.44% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.39 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.25 | 0.26 |
| residual Sharpe after momentum and reversal | 0.44 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.36 |
| rank IC x 100 | 0.19 | 0.56 |
| IC t-stat | 0.28 | 1.13 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.40 |
| Sharpe, gross, best-net half-life | 0.43 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.44** | -0.04 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.25 | 0.27 | -0.03 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | 0.03 | 0.05 | -0.12 | 0.01 | -0.04 | 0.00 | 0.14 | -0.06 | 0.00 | -0.10 | -0.04 | -0.13 | -0.03 | 0.08 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.25 | 0.38% | 0.44% | 3.5% |
| 2 | 0.13 | 0.28 | 0.53% | 0.38% | 3.1% |
| 5 | 0.16 | 0.30 | 0.65% | 0.37% | 2.9% |
| 10 | 0.24 | 0.38 | 0.97% | 0.36% | 2.9% |
| 20 | 0.29 | 0.43 | 1.16% | 0.37% | 2.9% |
| 40 | -0.16 | -0.01 | -0.65% | 0.38% | 3.0% |
| 60 | -0.09 | 0.06 | -0.41% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.35 | 0.29 | 0.22 | 0.13 | 0.04 | 0.07 | -0.05 | -0.22 | -0.14 | -0.02 | -0.14 | -0.19 | -0.21 | -0.16 | -0.25 | -0.19 | -0.37 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.15 | 0.40 | 0.24 | -0.24 | -0.42 | 0.40 | 0.24 |
| 2023 | 1.98 | 0.46 | 0.34 | 0.73 | 0.61 | 0.46 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 58% of the gross P&L (50% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.64% against 1.73%).
- Against the market: long side 2.18% a year (Sharpe 0.89), short side -0.44% (Sharpe -0.10; positive = its names lagged the market); long share 125%. Raw: long 2.91%, short -1.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 306% | 5.30% | 1.93 | 0.29 |
| mid | -38% | -0.67% | -0.30 | 0.23 |
| high | -167% | -2.90% | -1.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | -2.244% | -129.4% | 353 |
| WAL@2005-06-30 | WAL | -1.810% | -104.4% | 416 |
| EB@2018-09-20 | EB | 1.714% | 98.8% | 416 |
| CATS@2017-04-26 | OTRK | 0.888% | 51.2% | 21 |
| VVI@2004-01-02 | VVI | 0.859% | 49.5% | 416 |
| FN@2010-06-25 | FN | -0.767% | -44.2% | 416 |
| PVH@2004-01-02 | PVH | 0.757% | 43.7% | 416 |
| FNC@2004-01-02 | SSB | -0.726% | -41.8% | 416 |
| VTNR@2013-02-13 | VTNR | 0.617% | 35.6% | 251 |
| CLSK@2020-01-24 | CLSK | -0.446% | -25.7% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.04019 | 24.5% | -0.9844% | -28.6% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.04034 | -24.1% | 0.9733% | 28.2% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.03299 | -24.5% | 0.8095% | 23.5% |  |
| 2022-02-18 | DKNG@2020-04-24 | DKNG | -0.03232 | -21.6% | 0.6988% | 20.3% |  |
| 2023-05-31 | PLMR@2019-04-17 | PLMR | -0.04319 | 15.6% | -0.6741% | -19.6% |  |
| 2022-11-10 | SQ@2015-11-19 | SQ | -0.03707 | 17.8% | -0.6602% | -19.2% |  |
| 2022-01-31 | CATS@2017-04-26 | OTRK | -0.03358 | 17.7% | -0.5939% | -17.2% |  |
| 2023-08-03 | DGII@2004-01-02 | DGII | -0.03966 | -14.6% | 0.5776% | 16.8% |  |
| 2022-11-15 | AQUA@2017-11-02 | AQUA | -0.03815 | 14.9% | -0.5675% | -16.5% |  |
| 2022-09-15 | ARNC@2020-04-01 | ARNC | -0.03373 | -16.6% | 0.5614% | 16.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 79% of the gross P&L (51% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.01% against 1.01%).
- Against the market: long side 2.12% a year (Sharpe 0.89), short side -1.10% (Sharpe -0.25; positive = its names lagged the market); long share 208%. Raw: long 2.00%, short -0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 421% | 4.23% | 1.53 | 0.26 |
| mid | 15% | 0.16% | 0.07 | 0.21 |
| high | -336% | -3.38% | -1.26 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | -2.371% | -235.8% | 313 |
| WAL@2005-06-30 | WAL | -2.055% | -204.4% | 376 |
| EB@2018-09-20 | EB | 1.841% | 183.1% | 376 |
| CATS@2017-04-26 | OTRK | 0.900% | 89.5% | 21 |
| ARNC@2020-04-01 |  | 0.820% | 81.6% | 294 |
| FNC@2004-01-02 | SSB | -0.793% | -78.9% | 376 |
| CRK@2004-01-02 | CRK | 0.743% | 73.9% | 376 |
| VVI@2004-01-02 | VVI | 0.692% | 68.8% | 376 |
| PVH@2004-01-02 | PVH | 0.669% | 66.5% | 376 |
| FN@2010-06-25 | FN | -0.588% | -58.4% | 376 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.04358 | -24.5% | 1.0691% | 53.5% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | -0.04018 | 24.5% | -0.9842% | -49.2% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.04035 | -24.1% | 0.9735% | 48.7% |  |
| 2022-02-18 | DKNG@2020-04-24 | DKNG | -0.03254 | -21.6% | 0.7037% | 35.2% |  |
| 2023-05-31 | PLMR@2019-04-17 | PLMR | -0.04319 | 15.6% | -0.6741% | -33.7% |  |
| 2022-01-31 | CATS@2017-04-26 | OTRK | -0.03381 | 17.7% | -0.5979% | -29.9% |  |
| 2023-12-13 | CLSK@2020-01-24 | CLSK | -0.03546 | 16.8% | -0.5961% | -29.8% |  |
| 2022-11-02 | ABNB@2020-12-10 | ABNB | -0.04386 | -13.4% | 0.5889% | 29.5% |  |
| 2022-09-15 | ARNC@2020-04-01 | ARNC | -0.03523 | -16.6% | 0.5863% | 29.3% |  |
| 2023-12-04 | CLSK@2020-01-24 | CLSK | -0.03591 | 16.1% | -0.5782% | -28.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.22 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **2,234**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
