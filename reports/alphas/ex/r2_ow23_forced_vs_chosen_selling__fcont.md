# r2_ow23_forced_vs_chosen_selling__fcont

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); flow-weighted pressure: sum tau- x outflow over filers cutting >= 50% of positions.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1235% / 16% / 361% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.03 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.04 | 0.02 |
| residual Sharpe after momentum and reversal | -0.04 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.01 |
| rank IC x 100 | 0.22 | -0.08 |
| IC t-stat | 2.84 | -0.85 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.07 |
| Sharpe, gross, best-net half-life | 0.03 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.25 |
| best-net half-life | 2 | 10 |
| style R² | 0.23 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **-0.04** | 0.06 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.04 | -0.04 | 0.06 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.05 | 0.07 | 0.14 | -0.15 | 0.39 | 0.13 | -0.06 | 0.07 | 0.03 | -0.17 | -0.01 | -0.08 | 0.09 | 0.11 | 0.23 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.04 | -0.97% | 0.79% | 6.3% |
| 2 | -0.44 | 0.03 | -0.77% | 0.57% | 4.5% |
| 5 | -0.44 | -0.02 | -0.78% | 0.50% | 3.9% |
| 10 | -0.48 | -0.09 | -0.85% | 0.45% | 3.5% |
| 20 | -0.51 | -0.16 | -0.95% | 0.40% | 3.2% |
| 40 | -0.55 | -0.23 | -1.05% | 0.35% | 2.8% |
| 60 | -0.57 | -0.27 | -1.11% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.19 | 0.17 | 0.18 | 0.18 | 0.20 | 0.19 | 0.19 | 0.20 | 0.19 | 0.18 | 0.18 | 0.18 | 0.19 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.10 | -0.77 | -0.10 | -0.77 | -0.12 | -0.66 |
| 2013 | -0.01 | 0.30 | -0.58 | 0.30 | -0.58 | 0.26 | -0.41 |
| 2014 | 0.31 | -0.65 | -1.27 | -0.65 | -1.27 | -0.69 | -1.17 |
| 2015 | 0.16 | -1.27 | -1.99 | -1.27 | -1.99 | -1.32 | -1.90 |
| 2016 | -0.08 | -0.17 | -0.74 | -0.17 | -0.74 | -0.32 | -0.77 |
| 2017 | 0.60 | 1.35 | 0.71 | 1.35 | 0.71 | 1.21 | 0.71 |
| 2018 | -0.08 | -0.45 | -1.15 | -0.45 | -1.15 | -0.47 | -1.04 |
| 2019 | 0.05 | -0.07 | -0.74 | -0.07 | -0.74 | 0.08 | -0.46 |
| 2020 | 0.39 | 0.58 | 0.19 | 0.58 | 0.19 | 0.67 | 0.35 |
| 2021 | 0.52 | 0.38 | -0.19 | 0.38 | -0.19 | 0.37 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 1235% of the gross P&L (16% of the absolute contributions); top 10 names: 361%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.16% against 0.07%).
- Against the market: long side -0.17% a year (Sharpe -0.10), short side 0.28% (Sharpe 0.26; positive = its names lagged the market); long share -164%. Raw: long 7.67%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1184% | -0.86% | -0.42 | 0.36 |
| mid | 674% | 0.49% | 0.34 | 0.36 |
| high | 610% | 0.44% | 0.41 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.056% | 76.8% | 2181 |
| RH@2012-11-02 | RH | 0.050% | 69.0% | 2055 |
| LCC@2005-09-27 | AAL | 0.048% | 65.4% | 2516 |
| CD@2004-01-02 | CAR | 0.042% | 57.8% | 2517 |
| SM@2004-01-02 | SM | -0.042% | -57.2% | 2307 |
| NAV@2004-01-02 |  | -0.039% | -54.1% | 2411 |
| PVG@2012-01-12 | PVG | 0.039% | 53.1% | 1407 |
| REGI@2012-01-19 | REGI | 0.037% | 50.3% | 2098 |
| GLUU@2007-03-22 |  | 0.037% | 50.2% | 880 |
| KBH@2004-01-02 | KBH | 0.036% | 49.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3112% | -42.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2672% | -36.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00277 | 85.8% | 0.2374% | 32.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00252 | 92.5% | 0.2328% | 32.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00210 | 103.9% | 0.2184% | 30.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00227 | 88.3% | 0.2004% | 27.5% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00264 | 72.7% | 0.1916% | 26.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00268 | 68.6% | 0.1836% | 25.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1821% | 25.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00219 | 83.0% | 0.1815% | 24.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **23,998**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
