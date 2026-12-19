# r2_fq86_fscore__cont_lvl_vs

__cont_lvl sized by inverse volatility.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.07 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 9% / 14% |
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 2.46 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.71 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.61% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 1.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.68 |
| residual Sharpe after momentum and reversal | 0.98 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 1.07 | 0.75 |
| rank IC x 100 | 0.91 | 1.59 |
| IC t-stat | 3.19 | 3.71 |
| P&L t-stat, gross, unsmoothed | 1.34 | 1.06 |
| Sharpe, gross, best-net half-life | 1.01 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.71 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.62 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.98** | 0.16 | 0.02 | 0.13 |
| unsmoothed (h0) | 1.01 | 0.98 | 0.16 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | -0.28 | 0.06 | -0.12 | -0.22 | 0.32 | 0.04 | 0.25 | 0.17 | 0.02 | -0.04 | 0.64 | 0.06 | 0.04 | 0.62 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.71 | 1.01 | 1.61% | 0.42% | 3.3% |
| 2 | 0.65 | 0.93 | 1.48% | 0.38% | 3.0% |
| 5 | 0.63 | 0.90 | 1.43% | 0.36% | 2.9% |
| 10 | 0.61 | 0.88 | 1.39% | 0.35% | 2.8% |
| 20 | 0.61 | 0.87 | 1.38% | 0.34% | 2.7% |
| 40 | 0.62 | 0.88 | 1.42% | 0.33% | 2.7% |
| 60 | 0.62 | 0.87 | 1.42% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.88 | 0.88 | 0.85 | 0.87 | 0.86 | 0.87 | 0.87 | 0.86 | 0.88 | 0.87 | 0.86 | 0.90 | 0.89 | 0.87 | 0.89 | 0.89 | 0.87 | 0.87 | 0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.62 | 0.42 | 0.14 | 0.42 | 0.14 | 0.42 | 0.14 |
| 2023 | 1.21 | 1.75 | 1.42 | 1.75 | 1.42 | 1.75 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: -34% of the gross P&L (9% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.41% against 2.29%).
- Against the market: long side 1.20% a year (Sharpe 0.55), short side 1.02% (Sharpe 0.62; positive = its names lagged the market); long share 54%. Raw: long 2.12%, short 0.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.15% | 1.11 | 0.31 |
| mid | 2% | 0.05% | 0.05 | 0.32 |
| high | 47% | 1.08% | 1.09 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRAA@2004-01-02 | PRAA | 0.093% | 4.1% | 482 |
| EVA@2015-04-29 | EVA | 0.090% | 3.9% | 378 |
| MRVI@2020-11-20 | MRVI | -0.087% | -3.8% | 460 |
| CVNA@2017-04-28 | CVNA | 0.076% | 3.3% | 481 |
| TRGP@2010-12-07 | TRGP | 0.076% | 3.3% | 501 |
| BCC@2013-02-06 | BCC | 0.074% | 3.3% | 501 |
| RXDX@2021-03-12 |  | -0.070% | -3.0% | 187 |
| SMTC@2004-01-02 | SMTC | -0.068% | -3.0% | 501 |
| FIC@2004-01-02 | FICO | 0.066% | 2.9% | 501 |
| PLAB@2004-01-02 | PLAB | 0.064% | 2.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00123 | 67.7% | 0.0831% | 1.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00049 | 165.7% | -0.0804% | -1.8% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00119 | -67.2% | 0.0802% | 1.8% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00156 | 49.9% | 0.0780% | 1.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00110 | 68.4% | -0.0755% | -1.7% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | -0.00105 | 69.7% | -0.0734% | -1.6% |  |
| 2023-08-02 | DRVN@2021-01-15 | DRVN | -0.00177 | -41.2% | 0.0730% | 1.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00051 | 135.8% | -0.0693% | -1.5% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | 0.00128 | 54.1% | 0.0693% | 1.5% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | -0.00225 | -30.4% | 0.0683% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.87 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **6,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
