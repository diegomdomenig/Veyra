# r2_ps34_cvwap_run__k10

Minus 2^(-j/5) c over the 10 newest full days.

Family PS, catalogue idea PS34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 129% / 10% / -18% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -1.36 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0034 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.01 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.64% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.49 |
| residual Sharpe after momentum and reversal | 0.29 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.45 |
| rank IC x 100 | -0.34 | -0.31 |
| IC t-stat | -1.36 | -0.78 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.76 |
| Sharpe, gross, best-net half-life | 0.25 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.58 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.29** | 0.02 | 0.50 | 0.54 |
| unsmoothed (h0) | 0.34 | 0.29 | 0.02 | 0.50 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.37 | -0.07 | 0.02 | -0.04 | 0.46 | -0.59 | -0.23 | -0.07 | -0.41 | 0.11 | 0.11 | -0.08 | 0.11 | -0.03 | 0.58 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.34 | -5.58% | 6.26% | 49.7% |
| 2 | -1.25 | -0.07 | -3.48% | 3.02% | 24.0% |
| 5 | -0.94 | -0.07 | -2.58% | 2.14% | 17.0% |
| 10 | -0.59 | 0.10 | -1.61% | 1.62% | 12.9% |
| 20 | -0.32 | 0.22 | -0.88% | 1.23% | 9.8% |
| 40 | -0.19 | 0.24 | -0.53% | 0.94% | 7.5% |
| 60 | -0.14 | 0.25 | -0.38% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.42 | -0.57 | -0.52 | -0.52 | -0.25 | -0.25 | -0.27 | -0.15 | -0.17 | -0.19 | -0.13 | -0.03 | 0.02 | 0.08 | 0.02 | -0.01 | 0.05 | 0.09 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.62 | -0.04 | -1.98 | -0.04 | -1.98 | 0.09 | -0.23 |
| 2023 | -0.05 | 1.01 | -2.25 | 1.01 | -2.25 | 0.50 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 129% of the gross P&L (10% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.68% against 0.93%).
- Against the market: long side 0.91% a year (Sharpe 0.57), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 1.84%, short -0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -0.68% | -0.59 | 0.34 |
| mid | 191% | 1.78% | 1.47 | 0.34 |
| high | -18% | -0.17% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.106% | -11.4% | 190 |
| MARA@2014-07-28 | MARA | -0.104% | -11.1% | 481 |
| BBIO@2019-06-27 | BBIO | 0.102% | 10.9% | 501 |
| AEHR@2004-01-02 | AEHR | 0.099% | 10.6% | 501 |
| COIN@2021-04-14 | COIN | -0.091% | -9.8% | 438 |
| WTW@2004-01-02 | WW | 0.083% | 8.9% | 335 |
| XP@2019-12-11 | XP | 0.079% | 8.5% | 501 |
| TALO@2018-05-10 | TALO | -0.076% | -8.1% | 501 |
| IPOE@2020-11-30 | SOFI | -0.075% | -8.0% | 439 |
| RLAY@2020-07-16 | RLAY | -0.074% | -8.0% | 397 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00167 | 82.0% | 0.1372% | 7.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00040 | 259.7% | 0.1026% | 5.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00113 | 87.5% | -0.0986% | -5.3% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00121 | 75.9% | 0.0917% | 4.9% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00122 | 71.8% | 0.0880% | 4.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00120 | 68.5% | 0.0819% | 4.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00097 | 82.5% | -0.0804% | -4.3% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00115 | -62.6% | 0.0718% | 3.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00053 | 135.8% | -0.0715% | -3.9% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00122 | -57.7% | -0.0704% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.74 | 0.03 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **6,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
