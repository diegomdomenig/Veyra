# r2_fc22_profit_crossing__z

Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -110% / 32% / 41% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 1.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.28 |
| residual Sharpe after momentum and reversal | 0.21 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.28 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 1.34 | 1.73 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.99 |
| Sharpe, gross, best-net half-life | 0.34 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.21** | 0.32 | -0.03 | 0.26 |
| unsmoothed (h0) | 0.34 | 0.21 | 0.32 | -0.03 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | 0.17 | -0.01 | 0.01 | 0.02 | 0.47 | 0.03 | 0.20 | 0.04 | -0.26 | -0.30 | -0.30 | -0.19 | 0.27 | 0.31 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.34 | 0.06% | 0.65% | 5.2% |
| 2 | -0.11 | 0.16 | -0.31% | 0.51% | 4.1% |
| 5 | -0.22 | 0.04 | -0.61% | 0.46% | 3.6% |
| 10 | -0.30 | -0.06 | -0.84% | 0.42% | 3.3% |
| 20 | -0.39 | -0.15 | -1.05% | 0.38% | 3.0% |
| 40 | -0.47 | -0.23 | -1.19% | 0.35% | 2.7% |
| 60 | -0.49 | -0.26 | -1.22% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.20 | 0.20 | 0.19 | 0.22 | 0.23 | 0.23 | 0.20 | 0.20 | 0.19 | 0.19 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.23 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 1.25 | 0.85 | 1.25 | 0.85 | 1.25 | 0.85 |
| 2013 | -0.16 | -0.29 | -0.74 | -0.29 | -0.74 | -0.29 | -0.74 |
| 2014 | 0.17 | 0.80 | 0.44 | 0.80 | 0.44 | 0.80 | 0.44 |
| 2015 | -0.22 | 0.30 | -0.00 | 0.30 | -0.00 | 0.30 | -0.00 |
| 2016 | 0.67 | -0.53 | -0.86 | -0.53 | -0.86 | -0.53 | -0.86 |
| 2017 | 0.40 | 0.88 | 0.55 | 0.88 | 0.55 | 0.88 | 0.55 |
| 2018 | 0.51 | 0.17 | -0.18 | 0.17 | -0.18 | 0.17 | -0.18 |
| 2019 | -0.27 | 1.50 | 1.19 | 1.50 | 1.19 | 1.50 | 1.19 |
| 2020 | -0.10 | 0.28 | 0.06 | 0.28 | 0.06 | 0.28 | 0.06 |
| 2021 | 1.45 | -0.85 | -1.22 | -0.85 | -1.22 | -0.85 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -110% of the gross P&L (32% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.98% against 0.96%).
- Against the market: long side -0.65% a year (Sharpe -0.31), short side 1.60% (Sharpe 0.55; positive = its names lagged the market); long share -68%. Raw: long 7.23%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.68% | 0.42 | 0.34 |
| mid | 3% | 0.03% | 0.02 | 0.33 |
| high | 25% | 0.24% | 0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | 0.136% | 14.2% | 2517 |
| GME@2004-01-02 | GME | -0.127% | -13.2% | 2285 |
| X@2004-01-02 | X | 0.126% | 13.1% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.119% | -12.4% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.112% | 11.7% | 1933 |
| SN@2011-12-14 | SN | 0.095% | 10.0% | 1116 |
| VYGR@2015-11-11 | VYGR | -0.087% | -9.1% | 462 |
| MARA@2014-07-28 | MARA | 0.087% | 9.0% | 251 |
| UNT@2004-01-02 | UNT | 0.086% | 8.9% | 1929 |
| ARIA@2004-01-02 |  | 0.081% | 8.5% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00766 | 72.9% | 0.5579% | 5.8% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01152 | -44.4% | 0.5112% | 5.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00428 | 114.4% | -0.4890% | -5.1% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.01001 | -48.1% | -0.4817% | -5.0% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00860 | -52.4% | 0.4504% | 4.7% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | 0.00976 | -42.4% | -0.4133% | -4.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00665 | -57.4% | 0.3816% | 4.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.01001 | 37.5% | -0.3760% | -3.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00762 | -45.4% | -0.3463% | -3.6% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | 0.00882 | -38.8% | -0.3420% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.22 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **67,685**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
