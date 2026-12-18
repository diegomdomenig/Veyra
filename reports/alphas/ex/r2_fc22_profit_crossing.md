# r2_fc22_profit_crossing

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events (FC22 a).

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 29% / 20% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0045 / -1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.05 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / 1.46% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.27 |
| residual Sharpe after momentum and reversal | 0.16 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.25 |
| rank IC x 100 | 0.15 | 0.21 |
| IC t-stat | 0.95 | 1.69 |
| P&L t-stat, gross, unsmoothed | 1.05 | 0.95 |
| Sharpe, gross, best-net half-life | 0.31 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.16** | 0.30 | -0.02 | 0.29 |
| unsmoothed (h0) | 0.31 | 0.16 | 0.30 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.18 | -0.01 | -0.00 | 0.03 | 0.48 | 0.03 | 0.18 | 0.05 | -0.26 | -0.31 | -0.32 | -0.21 | 0.28 | 0.34 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.31 | -0.09% | 0.64% | 5.1% |
| 2 | -0.15 | 0.14 | -0.39% | 0.50% | 4.0% |
| 5 | -0.23 | 0.04 | -0.60% | 0.45% | 3.5% |
| 10 | -0.29 | -0.03 | -0.74% | 0.41% | 3.2% |
| 20 | -0.35 | -0.10 | -0.87% | 0.37% | 3.0% |
| 40 | -0.43 | -0.18 | -1.00% | 0.34% | 2.7% |
| 60 | -0.45 | -0.20 | -1.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.16 | 0.17 | 0.17 | 0.14 | 0.13 | 0.14 | 0.16 | 0.17 | 0.18 | 0.18 | 0.18 | 0.16 | 0.20 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.34 | 0.91 | 1.34 | 0.91 | 1.34 | 0.91 |
| 2013 | -0.06 | 0.34 | -0.13 | 0.34 | -0.13 | 0.34 | -0.13 |
| 2014 | 0.19 | 0.94 | 0.52 | 0.94 | 0.52 | 0.94 | 0.52 |
| 2015 | -0.18 | 0.31 | -0.01 | 0.31 | -0.01 | 0.31 | -0.01 |
| 2016 | 0.48 | -0.35 | -0.69 | -0.35 | -0.69 | -0.35 | -0.69 |
| 2017 | 0.21 | 0.76 | 0.39 | 0.76 | 0.39 | 0.76 | 0.39 |
| 2018 | 0.43 | -0.41 | -0.81 | -0.41 | -0.81 | -0.41 | -0.81 |
| 2019 | -0.49 | 1.07 | 0.73 | 1.07 | 0.73 | 1.07 | 0.73 |
| 2020 | -0.35 | 0.11 | -0.13 | 0.11 | -0.13 | 0.11 | -0.13 |
| 2021 | 1.50 | -0.54 | -0.94 | -0.54 | -0.94 | -0.54 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -88% of the gross P&L (29% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.77% against 0.80%).
- Against the market: long side -0.66% a year (Sharpe -0.35), short side 1.46% (Sharpe 0.54; positive = its names lagged the market); long share -83%. Raw: long 7.21%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.34% | 0.23 | 0.34 |
| mid | 28% | 0.23% | 0.16 | 0.33 |
| high | 29% | 0.23% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.108% | 13.4% | 2517 |
| GME@2004-01-02 | GME | -0.102% | -12.7% | 2285 |
| MSTR@2004-01-02 | MSTR | -0.101% | -12.6% | 2517 |
| X@2004-01-02 | X | 0.100% | 12.5% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.090% | 11.2% | 1933 |
| BAS@2005-12-09 | BAS | -0.081% | -10.1% | 1383 |
| TSLA@2010-06-29 | TSLA | 0.078% | 9.7% | 2517 |
| UCO@2004-01-02 | AROC | 0.072% | 8.9% | 2011 |
| VYGR@2015-11-11 | VYGR | -0.071% | -8.9% | 462 |
| SN@2011-12-14 | SN | 0.071% | 8.8% | 1116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00596 | 72.9% | 0.4339% | 5.4% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00943 | -44.4% | 0.4185% | 5.2% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.00821 | -48.1% | -0.3950% | -4.9% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | 0.00848 | -42.4% | -0.3593% | -4.5% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00674 | -52.4% | 0.3531% | 4.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00302 | 114.4% | -0.3451% | -4.3% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00593 | 55.3% | 0.3278% | 4.1% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00519 | -57.4% | 0.2981% | 3.7% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.00777 | 37.5% | -0.2916% | -3.6% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00637 | -45.4% | -0.2893% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **67,629**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
