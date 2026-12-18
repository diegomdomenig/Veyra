# r2_fs77_cfo_reclass_up__res

The main score residualised among event names on accruals and on cfo_ttm / assets (each session; other names 0).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.76 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.79 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 51% / 123% |
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0040 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 2.49% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.69% / -1.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.82 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.61 | 0.53 |
| residual Sharpe after momentum and reversal | 0.76 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.82 |
| rank IC x 100 | 0.68 | 0.27 |
| IC t-stat | 1.55 | 0.60 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.81 |
| Sharpe, gross, best-net half-life | 0.78 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.68 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.76** | 0.06 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.61 | 0.58 | 0.11 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | 0.13 | 0.06 | -0.05 | 0.01 | 0.08 | 0.03 | 0.21 | -0.05 | 0.06 | -0.02 | 0.05 | -0.01 | -0.03 | 0.11 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.61 | 1.65% | 0.72% | 5.7% |
| 2 | 0.36 | 0.55 | 1.54% | 0.56% | 4.5% |
| 5 | 0.47 | 0.64 | 2.00% | 0.49% | 3.9% |
| 10 | 0.59 | 0.76 | 2.47% | 0.45% | 3.6% |
| 20 | 0.62 | 0.78 | 2.49% | 0.41% | 3.3% |
| 40 | 0.38 | 0.55 | 1.48% | 0.38% | 3.0% |
| 60 | 0.17 | 0.33 | 0.62% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.66 | 0.98 | 0.89 | 0.88 | 0.70 | 0.58 | 0.73 | 0.65 | 0.51 | 0.49 | 0.42 | 0.38 | 0.47 | 0.38 | 0.55 | 0.63 | 0.63 | 0.68 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.31 | -0.04 | -0.24 | -0.10 | -0.38 | -0.04 | -0.24 |
| 2023 | 1.06 | 1.43 | 1.29 | 1.15 | 0.96 | 1.43 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: 86% of the gross P&L (51% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 3.15% against 3.15%).
- Against the market: long side 4.69% a year (Sharpe 1.62), short side -1.50% (Sharpe -0.50; positive = its names lagged the market); long share 147%. Raw: long 5.58%, short -2.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.77% | 0.65 | 0.38 |
| mid | 12% | 0.39% | 0.19 | 0.28 |
| high | 31% | 0.99% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | 1.496% | 47.4% | 438 |
| PVH@2004-01-02 | PVH | 0.892% | 28.3% | 501 |
| VTNR@2013-02-13 | VTNR | 0.757% | 24.0% | 336 |
| SZI@2004-05-12 | XPO | 0.647% | 20.5% | 501 |
| DKNG@2020-04-24 | DKNG | -0.619% | -19.6% | 501 |
| FOUR@2020-06-05 | FOUR | 0.599% | 19.0% | 501 |
| APPY@2007-08-28 | RIOT | 0.588% | 18.7% | 421 |
| SWBI@2020-06-01 | SWBI | 0.537% | 17.0% | 501 |
| ABNB@2020-12-10 | ABNB | -0.508% | -16.1% | 462 |
| EB@2018-09-20 | EB | -0.506% | -16.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-26 | WRLD@2004-01-02 | WRLD | -0.02346 | 33.9% | -0.7963% | -12.7% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.01449 | 49.2% | 0.7132% | 11.4% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | 0.02357 | 24.5% | 0.5771% | 9.2% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.01403 | -38.5% | -0.5394% | -8.6% |  |
| 2022-11-04 | DKNG@2020-04-24 | DKNG | -0.01912 | -27.8% | 0.5320% | 8.5% |  |
| 2022-10-27 | WRLD@2004-01-02 | WRLD | -0.01897 | -27.0% | 0.5122% | 8.2% |  |
| 2023-07-25 | VTNR@2013-02-13 | VTNR | -0.02104 | -24.1% | 0.5076% | 8.1% |  |
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.02390 | 21.0% | 0.5026% | 8.0% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.01995 | -24.5% | 0.4894% | 7.8% |  |
| 2023-06-23 | SWBI@2020-06-01 | SWBI | 0.02319 | 20.2% | 0.4683% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 37% of the gross P&L (53% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.81% against 2.61%).
- Against the market: long side 4.19% a year (Sharpe 1.29), short side -1.55% (Sharpe -0.49; positive = its names lagged the market); long share 159%. Raw: long 5.09%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 2.28% | 0.83 | 0.39 |
| mid | 14% | 0.36% | 0.17 | 0.28 |
| high | -1% | -0.03% | -0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WAL@2005-06-30 | WAL | -1.703% | -65.1% | 501 |
| COIN@2021-04-14 | COIN | 1.424% | 54.5% | 438 |
| VTNR@2013-02-13 | VTNR | 1.061% | 40.6% | 336 |
| FOUR@2020-06-05 | FOUR | 0.857% | 32.8% | 501 |
| PVH@2004-01-02 | PVH | 0.818% | 31.3% | 501 |
| WRLD@2004-01-02 | WRLD | 0.638% | 24.4% | 501 |
| ABNB@2020-12-10 | ABNB | -0.504% | -19.3% | 462 |
| SZI@2004-05-12 | XPO | 0.496% | 19.0% | 501 |
| NBIX@2004-01-02 | NBIX | 0.466% | 17.8% | 501 |
| AJG@2004-01-02 | AJG | -0.457% | -17.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.02079 | -47.1% | -0.9783% | -18.8% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.01932 | 49.2% | 0.9512% | 18.3% |  |
| 2023-01-26 | WRLD@2004-01-02 | WRLD | -0.02354 | 33.9% | -0.7990% | -15.4% |  |
| 2023-05-04 | WAL@2005-06-30 | WAL | 0.01965 | -38.5% | -0.7557% | -14.5% |  |
| 2022-11-04 | DKNG@2020-04-24 | DKNG | -0.02083 | -27.8% | 0.5796% | 11.2% |  |
| 2022-02-15 | IPOA@2017-09-29 | SPCE | -0.01710 | 31.9% | -0.5461% | -10.5% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.02082 | -24.5% | 0.5109% | 9.8% |  |
| 2023-11-09 | VERX@2020-07-29 | VERX | 0.02379 | 21.0% | 0.5003% | 9.6% |  |
| 2023-07-13 | COIN@2021-04-14 | COIN | 0.02028 | 24.5% | 0.4968% | 9.6% |  |
| 2022-10-27 | WRLD@2004-01-02 | WRLD | -0.01833 | -27.0% | 0.4947% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.77 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **2,290**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
