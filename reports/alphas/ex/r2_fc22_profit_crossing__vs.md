# r2_fc22_profit_crossing__vs

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events; sized by inverse volatility.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -192% / 27% / 3% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 1.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.33 |
| residual Sharpe after momentum and reversal | 0.32 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.32 |
| rank IC x 100 | 0.15 | 0.21 |
| IC t-stat | 0.95 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.17 |
| Sharpe, gross, best-net half-life | 0.43 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.43 | **0.32** | 0.25 | -0.03 | 0.30 |
| unsmoothed (h0) | 0.43 | 0.32 | 0.25 | -0.03 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | 0.18 | 0.00 | -0.02 | 0.03 | 0.48 | 0.05 | 0.19 | 0.08 | -0.27 | -0.32 | -0.31 | -0.22 | 0.28 | 0.34 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.43 | -0.02% | 0.70% | 5.5% |
| 2 | -0.13 | 0.24 | -0.28% | 0.55% | 4.3% |
| 5 | -0.20 | 0.15 | -0.43% | 0.49% | 3.9% |
| 10 | -0.25 | 0.09 | -0.52% | 0.46% | 3.6% |
| 20 | -0.28 | 0.04 | -0.58% | 0.42% | 3.3% |
| 40 | -0.34 | -0.01 | -0.65% | 0.39% | 3.1% |
| 60 | -0.36 | -0.03 | -0.68% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.16 | 0.17 | 0.17 | 0.14 | 0.13 | 0.14 | 0.16 | 0.17 | 0.18 | 0.18 | 0.18 | 0.16 | 0.20 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.18 | 0.64 | 1.18 | 0.64 | 1.18 | 0.64 |
| 2013 | -0.06 | 0.68 | 0.05 | 0.68 | 0.05 | 0.68 | 0.05 |
| 2014 | 0.19 | 0.82 | 0.24 | 0.82 | 0.24 | 0.82 | 0.24 |
| 2015 | -0.18 | 0.16 | -0.29 | 0.16 | -0.29 | 0.16 | -0.29 |
| 2016 | 0.48 | -0.22 | -0.68 | -0.22 | -0.68 | -0.22 | -0.68 |
| 2017 | 0.21 | 1.03 | 0.50 | 1.03 | 0.50 | 1.03 | 0.50 |
| 2018 | 0.43 | 0.13 | -0.37 | 0.13 | -0.37 | 0.13 | -0.37 |
| 2019 | -0.49 | 1.01 | 0.57 | 1.01 | 0.57 | 1.01 | 0.57 |
| 2020 | -0.35 | 0.16 | -0.12 | 0.16 | -0.12 | 0.16 | -0.12 |
| 2021 | 1.50 | 0.12 | -0.39 | 0.12 | -0.39 | 0.12 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.43

- Top 1% of name-days: -192% of the gross P&L (27% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.88% against 0.92%).
- Against the market: long side -0.35% a year (Sharpe -0.27), short side 1.26% (Sharpe 0.60; positive = its names lagged the market); long share -39%. Raw: long 7.52%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.23% | 0.19 | 0.32 |
| mid | 60% | 0.55% | 0.47 | 0.32 |
| high | 16% | 0.15% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LSCC@2004-01-02 | LSCC | 0.073% | 7.9% | 1933 |
| MSTR@2004-01-02 | MSTR | -0.070% | -7.6% | 2517 |
| PCG@2004-01-02 | PCG | 0.065% | 7.1% | 2517 |
| LGF@2004-01-02 | LGF.A | 0.064% | 7.0% | 2496 |
| CVI@2007-10-23 | CVI | -0.062% | -6.7% | 2517 |
| X@2004-01-02 | X | 0.057% | 6.2% | 2517 |
| ABC@2004-01-02 | ABC | -0.051% | -5.6% | 2517 |
| BMRN@2004-01-02 | BMRN | 0.049% | 5.3% | 2517 |
| VYGR@2015-11-11 | VYGR | -0.048% | -5.3% | 462 |
| LC@2014-12-11 | LC | -0.048% | -5.2% | 819 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00496 | 62.9% | -0.3119% | -3.4% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | 0.00733 | -42.4% | -0.3105% | -3.4% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00621 | 44.0% | -0.2733% | -3.0% |  |
| 2021-07-20 | SWI@2018-10-19 | SWI | -0.00687 | -39.7% | 0.2730% | 3.0% |  |
| 2018-10-31 | QSII@2004-01-02 | NXGN | -0.01067 | -24.7% | 0.2634% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00221 | 114.4% | -0.2528% | -2.7% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00450 | 55.3% | 0.2484% | 2.7% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00552 | -44.4% | 0.2448% | 2.7% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00353 | 66.0% | -0.2332% | -2.5% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | -0.00631 | 35.6% | -0.2246% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **68,210**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
