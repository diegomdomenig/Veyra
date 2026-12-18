# r2_fc22_profit_crossing__ctrl_sue

Control on the main's book: the latest EPS SUE (from the release) for the names with a live event, held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.27 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 737% / 31% / 38% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -1.05% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.74% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | -0.04 |
| residual Sharpe after momentum and reversal | -0.27 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.04 |
| rank IC x 100 | -0.02 | 0.11 |
| IC t-stat | -0.14 | 0.97 |
| P&L t-stat, gross, unsmoothed | -0.23 | -0.14 |
| Sharpe, gross, best-net half-life | -0.14 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.35 |
| best-net half-life | 20 | 0 |
| style R² | 0.31 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.07 | **-0.27** | 0.29 | -0.02 | 0.25 |
| unsmoothed (h0) | -0.07 | -0.27 | 0.29 | -0.02 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.17 | 0.12 | -0.00 | -0.01 | -0.01 | 0.48 | 0.03 | 0.14 | 0.10 | -0.23 | -0.28 | -0.23 | -0.18 | 0.25 | 0.31 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.07 | -1.20% | 0.77% | 6.1% |
| 2 | -0.52 | -0.19 | -1.36% | 0.60% | 4.8% |
| 5 | -0.49 | -0.20 | -1.31% | 0.53% | 4.2% |
| 10 | -0.44 | -0.16 | -1.17% | 0.48% | 3.8% |
| 20 | -0.41 | -0.14 | -1.05% | 0.43% | 3.4% |
| 40 | -0.42 | -0.16 | -1.03% | 0.38% | 3.1% |
| 60 | -0.42 | -0.16 | -1.00% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.00 | -0.00 | -0.03 | -0.00 | 0.02 | 0.01 | -0.00 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.05 | -0.03 | -0.05 | -0.02 | -0.00 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 0.91 | 0.45 | 0.91 | 0.45 | 0.77 | 0.46 |
| 2013 | 0.01 | -0.17 | -0.71 | -0.17 | -0.71 | 0.01 | -0.37 |
| 2014 | 0.12 | 0.10 | -0.34 | 0.10 | -0.34 | 0.80 | 0.50 |
| 2015 | -0.64 | 0.61 | 0.23 | 0.61 | 0.23 | -0.01 | -0.26 |
| 2016 | 0.32 | -0.46 | -0.88 | -0.46 | -0.88 | -1.55 | -1.83 |
| 2017 | 0.06 | 0.50 | 0.08 | 0.50 | 0.08 | 0.14 | -0.15 |
| 2018 | 0.44 | -0.01 | -0.46 | -0.01 | -0.46 | -0.53 | -0.83 |
| 2019 | -0.75 | -1.07 | -1.44 | -1.07 | -1.44 | -0.83 | -1.08 |
| 2020 | -0.21 | -0.73 | -1.01 | -0.73 | -1.01 | -0.22 | -0.41 |
| 2021 | 0.86 | 0.27 | -0.12 | 0.27 | -0.12 | 0.34 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.07

- Top 1% of name-days: 737% of the gross P&L (31% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.17% against -0.18%).
- Against the market: long side -1.10% a year (Sharpe -0.54), short side 0.91% (Sharpe 0.33; positive = its names lagged the market); long share 592%. Raw: long 6.77%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | -0.26% | -0.16 | 0.34 |
| mid | -129% | 0.24% | 0.16 | 0.33 |
| high | 88% | -0.16% | -0.11 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCG@2004-01-02 | PCG | -0.144% | 78.0% | 2517 |
| X@2004-01-02 | X | 0.117% | -63.6% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.111% | 60.1% | 2517 |
| BAS@2005-12-09 | BAS | -0.088% | 47.7% | 1383 |
| EXXI@2007-08-01 | EXXI | 0.085% | -45.9% | 733 |
| VOLC@2006-06-15 |  | -0.077% | 41.6% | 794 |
| LSCC@2004-01-02 | LSCC | 0.077% | -41.4% | 1933 |
| IPOA@2017-09-29 | SPCE | -0.072% | 39.1% | 545 |
| OMI@2004-01-02 | OMI | 0.072% | -38.9% | 2367 |
| DPII@2004-01-02 | INFI | 0.072% | -38.8% | 962 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01031 | -44.4% | 0.4576% | -24.8% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00621 | 72.9% | 0.4526% | -24.6% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00860 | -52.4% | -0.4502% | 24.4% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | 0.00939 | -42.4% | -0.3979% | 21.6% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00686 | 55.3% | -0.3789% | 20.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00306 | 114.4% | -0.3499% | 19.0% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | 0.00914 | 37.5% | 0.3432% | -18.6% |  |
| 2018-12-20 | SPPI@2004-01-02 | SPPI | -0.00832 | -38.8% | 0.3229% | -17.5% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.00703 | -45.4% | -0.3196% | 17.3% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.00897 | -30.7% | -0.2752% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.01 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **68,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
