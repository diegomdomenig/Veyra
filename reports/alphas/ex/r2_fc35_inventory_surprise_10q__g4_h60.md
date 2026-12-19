# r2_fc35_inventory_surprise_10q__g4_h60

__g4 (the G4 form) at DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.64 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 5.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.72 |
| residual Sharpe after momentum and reversal | 0.63 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.75 |
| rank IC x 100 | 0.30 | 0.33 |
| IC t-stat | 4.81 | 4.89 |
| P&L t-stat, gross, unsmoothed | 2.13 | 2.11 |
| Sharpe, gross, best-net half-life | 0.56 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.23 |
| best-net half-life | 5 | 0 |
| style R² | 0.36 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.63** | 0.29 | -0.01 | 0.33 |
| unsmoothed (h0) | 0.72 | 0.63 | 0.29 | -0.01 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.13 | 0.01 | -0.01 | 0.01 | -0.06 | 0.51 | 0.02 | 0.04 | 0.20 | -0.19 | -0.17 | -0.05 | -0.04 | 0.21 | 0.36 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.72 | 0.35% | 1.02% | 8.1% |
| 2 | 0.18 | 0.61 | 0.41% | 0.72% | 5.7% |
| 5 | 0.20 | 0.56 | 0.46% | 0.56% | 4.4% |
| 10 | 0.19 | 0.49 | 0.44% | 0.45% | 3.6% |
| 20 | 0.17 | 0.43 | 0.39% | 0.38% | 3.0% |
| 40 | 0.16 | 0.41 | 0.38% | 0.33% | 2.6% |
| 60 | 0.16 | 0.41 | 0.38% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.28 | 0.26 | 0.27 | 0.28 | 0.28 | 0.28 | 0.29 | 0.28 | 0.28 | 0.27 | 0.25 | 0.25 | 0.26 | 0.25 | 0.24 | 0.24 | 0.25 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 2.29 | 1.52 | 2.29 | 1.52 | 1.64 | 1.17 |
| 2013 | 0.11 | 0.11 | -0.81 | 0.11 | -0.81 | 0.02 | -0.58 |
| 2014 | 0.43 | 1.82 | 1.00 | 1.82 | 1.00 | 1.61 | 1.08 |
| 2015 | 0.61 | 1.45 | 0.73 | 1.45 | 0.73 | 1.28 | 0.82 |
| 2016 | 0.09 | -1.17 | -1.82 | -1.17 | -1.82 | -1.04 | -1.46 |
| 2017 | 0.56 | 2.18 | 1.40 | 2.18 | 1.40 | 1.53 | 1.02 |
| 2018 | 0.37 | 2.11 | 1.46 | 2.11 | 1.46 | 1.39 | 0.99 |
| 2019 | 0.01 | 0.11 | -0.51 | 0.11 | -0.51 | 0.13 | -0.23 |
| 2020 | -0.00 | -0.78 | -1.09 | -0.78 | -1.09 | -0.77 | -0.98 |
| 2021 | 0.50 | 2.02 | 1.49 | 2.02 | 1.49 | 2.05 | 1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: -44% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.71% against 1.63%).
- Against the market: long side 1.61% a year (Sharpe 0.77), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 9.49%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.44% | 0.34 | 0.37 |
| mid | 42% | 0.69% | 0.59 | 0.32 |
| high | 31% | 0.50% | 0.48 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | -0.095% | -5.9% | 2258 |
| SOLR@2008-07-24 |  | 0.089% | 5.5% | 270 |
| UCTT@2004-03-25 | UCTT | 0.087% | 5.3% | 1066 |
| GME@2004-01-02 | GME | -0.082% | -5.0% | 2087 |
| NVCR@2015-10-02 | NVCR | 0.081% | 5.0% | 624 |
| SPWRA@2008-09-30 | SPWR | 0.079% | 4.8% | 2049 |
| MTW@2004-01-02 | MTW | -0.072% | -4.4% | 2100 |
| CWH@2016-10-07 | CWH | 0.071% | 4.4% | 874 |
| AA@2016-11-01 | AA | 0.069% | 4.2% | 953 |
| BLNK@2018-02-14 | BLNK | -0.069% | -4.2% | 138 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00353 | 103.9% | -0.3667% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00376 | -92.8% | 0.3490% | 2.1% | yes |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00570 | 55.5% | -0.3158% | -1.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00212 | 114.4% | -0.2425% | -1.5% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00410 | 58.7% | 0.2406% | 1.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00284 | 84.2% | -0.2388% | -1.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00593 | 38.4% | 0.2281% | 1.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00401 | -55.0% | 0.2207% | 1.4% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00423 | 52.1% | 0.2206% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00160 | 134.8% | -0.2159% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.39 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **85,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
