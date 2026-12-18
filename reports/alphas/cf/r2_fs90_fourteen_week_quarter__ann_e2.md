# r2_fs90_fourteen_week_quarter__ann_e2

Anniversary leg alone, entry 2 sessions before the expected release (the release reaction without the drift into it).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 64% / 185% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.3040 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 16.2% |
| cost-model cost a year | 22.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 1.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.02 |
| residual Sharpe after momentum and reversal | 0.29 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.02 |
| rank IC x 100 | 0.74 | 0.08 |
| IC t-stat | 0.60 | 0.14 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.02 |
| Sharpe, gross, best-net half-life | 0.29 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.29** | -0.09 | 0.12 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.29 | -0.09 | 0.12 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | 0.04 | 0.12 | -0.02 | -0.01 | -0.04 | -0.01 | -0.06 | -0.01 | -0.04 | -0.03 | -0.09 | -0.05 | 0.00 | 0.03 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.29 | 1.11% | 2.04% | 16.2% |
| 2 | -0.04 | 0.10 | -0.42% | 1.44% | 11.4% |
| 5 | -0.23 | -0.11 | -2.44% | 1.18% | 9.4% |
| 10 | -0.96 | -0.83 | -8.64% | 0.98% | 7.8% |
| 20 | -1.35 | -1.23 | -11.14% | 0.75% | 5.9% |
| 40 | -1.15 | -0.94 | -3.93% | 0.45% | 3.5% |
| 60 | -1.06 | -0.85 | -3.26% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 1.64 | 1.39 | 0.19 | -0.30 | 0.52 | 1.69 | 0.96 | -0.88 | -0.89 | -0.72 | -0.25 | 0.26 | 0.35 | -0.05 | -0.55 | -1.04 | -0.95 | -0.55 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.23 | 1.56 | 1.19 | 1.56 | 1.19 | 1.56 | 1.19 |
| 2023 | -0.31 | -0.35 | -0.46 | -0.35 | -0.46 | -0.35 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 88% of the gross P&L (64% of the absolute contributions); top 10 names: 185%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 3.27% against 3.23%).
- Against the market: long side 1.70% a year (Sharpe 0.79), short side 1.52% (Sharpe 0.13; positive = its names lagged the market); long share 53%. Raw: long -1.41%, short 4.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | -2.47% | -0.30 | 0.10 |
| mid | 101% | 3.25% | 0.64 | 0.11 |
| high | 76% | 2.45% | 0.36 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MLHR@2004-01-02 | MLKN | -5.927% | -183.4% | 150 |
| PSTG@2015-10-07 | PSTG | 3.162% | 97.8% | 150 |
| TTMI@2004-01-02 | TTMI | 2.693% | 83.3% | 150 |
| KORS@2011-12-15 | CPRI | 2.289% | 70.8% | 150 |
| EAT@2004-01-02 | EAT | 2.240% | 69.3% | 150 |
| MSM@2004-01-02 | MSM | 2.086% | 64.6% | 150 |
| SMTC@2004-01-02 | SMTC | -1.993% | -61.7% | 150 |
| PDCO@2004-01-02 | PDCO | 1.387% | 42.9% | 150 |
| SKY@2004-01-02 | SKY | 1.148% | 35.5% | 150 |
| LFUS@2004-01-02 | LFUS | -1.111% | -34.4% | 150 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-27 | MLHR@2004-01-02 | MLKN | -0.35357 | 28.0% | -9.8962% | -154.0% |  |
| 2023-03-02 | PSTG@2015-10-07 | PSTG | -0.44644 | -15.1% | 6.7609% | 105.2% |  |
| 2023-02-09 | TTMI@2004-01-02 | TTMI | -0.34628 | -14.0% | 4.8436% | 75.4% |  |
| 2023-05-31 | KORS@2011-12-15 | CPRI | -0.36972 | -11.3% | 4.1848% | 65.1% |  |
| 2022-03-23 | ADBE@2004-01-02 | ADBE | -0.26983 | -9.3% | 2.5193% | 39.2% |  |
| 2023-09-14 | MLHR@2004-01-02 | MLKN | -0.34703 | 6.7% | -2.3149% | -36.0% |  |
| 2022-03-16 | SMTC@2004-01-02 | SMTC | -0.41764 | 5.4% | -2.2586% | -35.2% |  |
| 2022-09-01 | PDCO@2004-01-02 | PDCO | -0.34941 | -6.5% | 2.2551% | 35.1% |  |
| 2023-08-31 | FLWS@2004-01-02 | FLWS | -0.28377 | 7.9% | -2.2360% | -34.8% |  |
| 2022-08-22 | EAT@2004-01-02 | EAT | -0.36128 | -6.1% | 2.2038% | 34.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 1.13 | 1.41 |

## Trials

Trials in this window, every evaluation counted: **4,474**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
