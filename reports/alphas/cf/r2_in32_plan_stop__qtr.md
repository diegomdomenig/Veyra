# r2_in32_plan_stop__qtr

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 60); quarterly cadence (variant c): calendar quarters in place of months, flagged sales in each of the 4 quarters before quarter m, none with a trade date in m known by the 8th session after it; the price test over the 2 quarters before m.

Family IN, catalogue idea IN32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -949% / 41% / 18% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0130 / -1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.21 |
| residual Sharpe after momentum and reversal | 0.23 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.27 |
| rank IC x 100 | -0.01 | 0.33 |
| IC t-stat | -0.02 | 0.54 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.31 |
| Sharpe, gross, best-net half-life | 0.27 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.23** | 0.11 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.27 | 0.23 | 0.11 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | 0.02 | 0.10 | -0.02 | -0.09 | 0.22 | -0.01 | -0.03 | 0.12 | -0.15 | -0.08 | -0.06 | -0.08 | 0.01 | 0.11 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.27 | 0.05% | 0.47% | 3.7% |
| 2 | -0.03 | 0.19 | -0.08% | 0.39% | 3.1% |
| 5 | -0.13 | 0.09 | -0.32% | 0.38% | 3.0% |
| 10 | -0.36 | -0.16 | -0.99% | 0.37% | 3.0% |
| 20 | -0.52 | -0.31 | -1.43% | 0.38% | 3.0% |
| 40 | -0.75 | -0.53 | -2.04% | 0.37% | 2.9% |
| 60 | -1.06 | -0.83 | -2.90% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.15 | 0.13 | 0.07 | -0.07 | 0.13 | 0.43 | 0.39 | 0.17 | 0.25 | 0.22 | 0.36 | 0.57 | 0.60 | 0.48 | 0.21 | 0.15 | 0.08 | 0.20 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.27 | -0.36 | -0.62 | -0.36 | -0.62 | -0.36 | -0.62 |
| 2023 | -0.20 | 0.76 | 0.51 | 0.76 | 0.51 | 0.76 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -949% of the gross P&L (41% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.82% against 0.67%).
- Against the market: long side -0.10% a year (Sharpe -0.03), short side 0.81% (Sharpe 0.57; positive = its names lagged the market); long share -14%. Raw: long -6.56%, short 7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.32% | -0.26 | 0.13 |
| mid | 145% | 0.97% | 0.65 | 0.18 |
| high | 3% | 0.02% | 0.01 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APP@2021-04-15 | APP | 0.459% | 68.2% | 245 |
| MRVL@2004-01-02 | MRVL | 0.423% | 62.8% | 304 |
| OM@2020-09-15 | OM | -0.391% | -58.1% | 125 |
| CHPT@2021-03-01 | CHPT | -0.360% | -53.5% | 264 |
| ROIV@2021-10-01 | ROIV | 0.359% | 53.2% | 180 |
| OSH@2020-08-06 |  | 0.358% | 53.2% | 218 |
| PUMP@2017-03-17 | PUMP | -0.349% | -51.9% | 206 |
| CIEN@2004-01-02 | CIEN | -0.332% | -49.3% | 304 |
| APLS@2017-11-09 | APLS | -0.327% | -48.6% | 304 |
| LSCC@2004-01-02 | LSCC | 0.280% | 41.5% | 304 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-07 | OSH@2020-08-06 | OSH | 0.02280 | 29.7% | 0.6780% | 50.6% |  |
| 2023-05-26 | MRVL@2004-01-02 | MRVL | 0.01583 | 32.4% | 0.5134% | 38.3% |  |
| 2023-07-17 | APLS@2017-11-09 | APLS | 0.01242 | -37.9% | -0.4710% | -35.2% |  |
| 2023-08-09 | PUBM@2020-12-09 | PUBM | 0.01170 | -33.7% | -0.3947% | -29.5% |  |
| 2023-05-11 | APP@2021-04-15 | APP | 0.01598 | 23.5% | 0.3760% | 28.1% |  |
| 2023-03-01 | HURN@2004-10-13 | HURN | 0.02259 | 16.2% | 0.3653% | 27.3% |  |
| 2023-03-01 | FSLR@2006-11-17 | FSLR | 0.02285 | 15.7% | 0.3586% | 26.8% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | 0.01175 | 30.2% | 0.3546% | 26.5% |  |
| 2022-04-08 | ZNTL@2020-04-03 | ZNTL | 0.01130 | -30.0% | -0.3391% | -25.3% |  |
| 2023-04-17 | ROIV@2021-10-01 | ROIV | 0.01659 | 19.8% | 0.3291% | 24.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.82 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **5,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
