# r2_ps56_rev_gate_ac_lag__1530

z of close(t-1) -> 15:30(t) times clip(rho_1)/0.3, rho_1 on full bars to t-1: the 15:30 form, where the return earned is one day after the signal bar.

Family PS, catalogue idea PS56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.95 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 15% / -7% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -3.57 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 18.1% |
| cost-model cost a year | 6.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / 1.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.33 |
| residual Sharpe after momentum and reversal | 0.61 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.75 |
| rank IC x 100 | -0.06 | -0.10 |
| IC t-stat | -0.64 | -0.92 |
| P&L t-stat, gross, unsmoothed | -0.63 | -0.55 |
| Sharpe, gross, best-net half-life | 0.60 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.61** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.41 | -0.44 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | 0.02 | -0.09 | -0.04 | -0.08 | -0.01 | -0.07 | -0.02 | 0.08 | 0.07 | 0.18 | 0.18 | 0.11 | -0.02 | 0.08 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.20 | -0.41 | -16.51% | 15.79% | 125.3% |
| 2 | -9.49 | -1.32 | -12.25% | 10.30% | 81.7% |
| 5 | -6.43 | -0.90 | -8.48% | 7.05% | 55.9% |
| 10 | -4.22 | -0.29 | -5.75% | 5.10% | 40.5% |
| 20 | -2.39 | 0.31 | -3.47% | 3.67% | 29.1% |
| 40 | -1.26 | 0.57 | -2.02% | 2.68% | 21.3% |
| 60 | -0.92 | 0.60 | -1.53% | 2.27% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.16 | -0.12 | -0.11 | -0.09 | -0.06 | 0.05 | 0.03 | 0.07 | -0.01 | -0.10 | -0.03 | 0.08 | 0.11 | 0.14 | 0.24 | 0.02 | 0.07 | 0.30 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | 0.51 | -1.03 | 0.03 | -12.92 | 0.51 | -1.03 |
| 2023 | -0.08 | 0.69 | -0.80 | -0.91 | -15.70 | 0.69 | -0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -49% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.39% against 1.00%).
- Against the market: long side -0.83% a year (Sharpe -0.68), short side 1.82% (Sharpe 1.30; positive = its names lagged the market); long share -83%. Raw: long 0.07%, short 0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.17% | 0.14 | 0.34 |
| mid | 104% | 1.04% | 0.94 | 0.34 |
| high | -21% | -0.21% | -0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.482% | 48.2% | 20 |
| VKTX@2015-04-29 | VKTX | 0.323% | 32.3% | 192 |
| AFRM@2021-01-13 | AFRM | -0.284% | -28.4% | 500 |
| PRVB@2018-07-24 |  | -0.283% | -28.4% | 81 |
| SIGA@2004-01-02 | SIGA | -0.165% | -16.5% | 274 |
| FRC@2010-12-09 |  | -0.159% | -15.9% | 333 |
| COIN@2021-04-14 | COIN | 0.157% | 15.7% | 438 |
| MOTV@2021-02-01 | FRGE | -0.142% | -14.2% | 64 |
| APRN@2017-06-29 | APRN | -0.127% | -12.7% | 21 |
| NAKD@2015-12-18 | CENN | 0.126% | 12.6% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00220 | 259.7% | -0.5724% | -28.8% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00768 | 69.3% | 0.5323% | 26.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00478 | 82.0% | -0.3922% | -19.7% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.01115 | -23.7% | 0.2645% | 13.3% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00583 | -44.3% | 0.2584% | 13.0% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.00780 | 32.0% | -0.2492% | -12.5% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.00992 | -18.5% | 0.1839% | 9.3% |  |
| 2022-08-04 | MOTV@2021-02-01 | FRGE | 0.00457 | 33.0% | 0.1506% | 7.6% |  |
| 2022-05-12 | APP@2021-04-15 | APP | 0.00412 | 34.7% | 0.1428% | 7.2% |  |
| 2023-07-20 | GFAI@2021-09-29 | GFAI | 0.00247 | 57.5% | 0.1417% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: -51% of the gross P&L (10% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.42% against -0.47%).
- Against the market: long side -0.18% a year (Sharpe -0.25), short side -0.30% (Sharpe -0.42; positive = its names lagged the market); long share 38%. Raw: long 0.75%, short -1.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | 0.40% | 0.51 | 0.33 |
| mid | 2% | -0.01% | -0.01 | 0.33 |
| high | 183% | -0.87% | -1.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RSVA@2021-01-05 | ENVX | 0.141% | -29.8% | 500 |
| SI@2019-11-07 | SI | -0.123% | 25.9% | 314 |
| PRVB@2018-07-24 |  | -0.108% | 22.8% | 79 |
| ADPT@2019-06-27 | ADPT | 0.098% | -20.8% | 461 |
| CDNA@2014-07-17 | CDNA | -0.097% | 20.5% | 501 |
| BBBY@2004-01-02 | BBBY | 0.091% | -19.2% | 190 |
| RETA@2016-05-26 |  | 0.089% | -18.7% | 435 |
| IPOE@2020-11-30 | SOFI | 0.082% | -17.4% | 439 |
| CHGG@2013-11-13 | CHGG | 0.082% | -17.4% | 501 |
| PLTR@2020-09-30 | PLTR | 0.081% | -17.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00079 | 259.7% | -0.2053% | 21.8% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00089 | 198.9% | 0.1774% | -18.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00087 | 135.8% | 0.1182% | -12.6% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00127 | 82.0% | -0.1038% | 11.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00035 | 268.1% | 0.0940% | -10.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00106 | 81.7% | -0.0865% | 9.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00088 | 87.5% | -0.0768% | 8.2% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | 0.00120 | -61.8% | -0.0739% | 7.9% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00104 | 69.7% | 0.0722% | -7.7% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00106 | 67.7% | 0.0715% | -7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | -0.17 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **4,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
