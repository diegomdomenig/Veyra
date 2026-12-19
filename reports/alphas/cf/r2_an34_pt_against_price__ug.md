# r2_an34_pt_against_price__ug

As main, ungated: both legs against every other universe name at 0 (a thin event book keeps its weights under industry neutralisation).

Family AN, catalogue idea AN34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 29% / -26% |
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0121 / 2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 10.1% |
| cost-model cost a year | 3.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.66 |
| residual Sharpe after momentum and reversal | 0.76 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.79 |
| rank IC x 100 | -0.50 | -0.23 |
| IC t-stat | -1.15 | -0.82 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.95 |
| Sharpe, gross, best-net half-life | 0.79 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.76** | 0.14 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.79 | 0.76 | 0.14 | -0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.01 | -0.01 | 0.00 | -0.15 | 0.29 | -0.01 | 0.00 | 0.12 | -0.08 | 0.07 | 0.06 | 0.08 | 0.05 | 0.12 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.79 | 0.52% | 1.27% | 10.1% |
| 2 | -0.01 | 0.49 | -0.02% | 1.00% | 8.0% |
| 5 | -0.22 | 0.25 | -0.51% | 0.86% | 6.8% |
| 10 | -0.28 | 0.16 | -0.63% | 0.73% | 5.8% |
| 20 | -0.25 | 0.15 | -0.53% | 0.60% | 4.7% |
| 40 | -0.32 | 0.04 | -0.67% | 0.50% | 4.0% |
| 60 | -0.48 | -0.13 | -0.98% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.42 | -0.34 | -0.26 | -0.22 | -0.13 | -0.07 | -0.07 | -0.03 | -0.06 | -0.09 | -0.04 | 0.01 | 0.01 | 0.10 | 0.18 | 0.25 | 0.18 | 0.07 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.83 | 2.64 | 2.07 | 2.64 | 2.07 | 2.64 | 2.07 |
| 2023 | -0.17 | -1.22 | -1.84 | -1.22 | -1.84 | -1.22 | -1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: -43% of the gross P&L (29% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.42% against 2.05%).
- Against the market: long side 2.01% a year (Sharpe 0.68), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 2.94%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.62% | -0.43 | 0.21 |
| mid | 35% | 0.72% | 0.41 | 0.33 |
| high | 95% | 1.94% | 0.92 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNAP@2017-03-02 | SNAP | 0.518% | 25.3% | 501 |
| PRVB@2018-07-24 |  | -0.432% | -21.1% | 81 |
| AFRM@2021-01-13 | AFRM | -0.390% | -19.1% | 500 |
| MARA@2014-07-28 | MARA | -0.318% | -15.6% | 481 |
| BBBY@2004-01-02 | BBBY | 0.310% | 15.1% | 190 |
| CVNA@2017-04-28 | CVNA | 0.291% | 14.2% | 481 |
| VTYX@2021-10-21 | VTYX | -0.282% | -13.8% | 230 |
| USM@2004-01-02 | USM | 0.241% | 11.8% | 501 |
| ARRY@2020-10-15 | ARRY | -0.239% | -11.7% | 501 |
| TSLA@2010-06-29 | TSLA | -0.236% | -11.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00384 | 259.7% | -0.9981% | -24.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00423 | 92.9% | 0.3934% | 9.7% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | 0.00354 | -80.6% | -0.2850% | -7.0% | yes |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | -0.00643 | -43.1% | 0.2770% | 6.8% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00545 | -43.3% | 0.2358% | 5.8% |  |
| 2023-10-05 | MRTX@2013-07-15 | MRTX | -0.00517 | 45.4% | -0.2348% | -5.8% |  |
| 2023-07-19 | CVNA@2017-04-28 | CVNA | -0.00579 | 40.2% | -0.2329% | -5.7% |  |
| 2022-07-22 | SNAP@2017-03-02 | SNAP | -0.00562 | -39.1% | 0.2198% | 5.4% |  |
| 2023-09-21 | RTRX@2014-01-10 | TVTX | 0.00527 | -40.7% | -0.2145% | -5.3% |  |
| 2022-10-21 | SNAP@2017-03-02 | SNAP | 0.00696 | -28.1% | -0.1954% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.41 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **7,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
