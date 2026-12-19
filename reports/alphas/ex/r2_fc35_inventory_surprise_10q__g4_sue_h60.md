# r2_fc35_inventory_surprise_10q__g4_sue_h60

-(G4(inventory) - G4(revenue_q)) residualised each session (OLS) on eps_sue and revenue_sue (clipped +-6) over eligible names whose 10-Q became usable in the last 63 sessions; DECAY 60; other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.73 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.37 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 8.4% |
| cost-model cost a year | 3.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.82 |
| residual Sharpe after momentum and reversal | 0.76 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.79 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 2.37 | 2.56 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.64 |
| Sharpe, gross, best-net half-life | 0.77 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.76** | 0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.77 | 0.76 | 0.06 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | -0.08 | -0.02 | 0.02 | -0.08 | 0.12 | 0.07 | -0.22 | 0.14 | 0.02 | 0.02 | 0.05 | 0.10 | -0.04 | 0.13 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.77 | 0.15% | 1.06% | 8.4% |
| 2 | 0.03 | 0.54 | 0.05% | 0.72% | 5.7% |
| 5 | 0.00 | 0.42 | 0.00% | 0.55% | 4.4% |
| 10 | -0.03 | 0.33 | -0.06% | 0.45% | 3.5% |
| 20 | -0.10 | 0.21 | -0.20% | 0.37% | 2.9% |
| 40 | -0.18 | 0.11 | -0.36% | 0.32% | 2.5% |
| 60 | -0.21 | 0.07 | -0.42% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.10 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.10 | 0.10 | 0.09 | 0.08 | 0.07 | 0.07 | 0.09 | 0.08 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.73 | 0.94 | 1.73 | 0.94 | 1.73 | 0.94 |
| 2013 | 0.20 | 0.72 | -0.24 | 0.72 | -0.24 | 0.72 | -0.24 |
| 2014 | 0.36 | 1.84 | 1.04 | 1.84 | 1.04 | 1.84 | 1.04 |
| 2015 | 0.06 | 0.93 | 0.08 | 0.93 | 0.08 | 0.93 | 0.08 |
| 2016 | 0.24 | -0.05 | -0.76 | -0.05 | -0.76 | -0.05 | -0.76 |
| 2017 | 0.43 | 1.79 | 0.97 | 1.79 | 0.97 | 1.79 | 0.97 |
| 2018 | 0.21 | 1.96 | 1.24 | 1.96 | 1.24 | 1.96 | 1.24 |
| 2019 | -0.32 | -0.28 | -1.05 | -0.28 | -1.05 | -0.28 | -1.05 |
| 2020 | -0.23 | -1.48 | -2.01 | -1.48 | -2.01 | -1.48 | -2.01 |
| 2021 | 0.19 | 1.59 | 1.11 | 1.59 | 1.11 | 1.59 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 17% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.35% against 1.47%).
- Against the market: long side 1.30% a year (Sharpe 0.64), short side 0.16% (Sharpe 0.08; positive = its names lagged the market); long share 89%. Raw: long 9.17%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.12% | 0.10 | 0.36 |
| mid | 49% | 0.72% | 0.63 | 0.33 |
| high | 43% | 0.63% | 0.63 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.095% | 6.4% | 2049 |
| MTW@2004-01-02 | MTW | -0.088% | -6.0% | 2100 |
| UCTT@2004-03-25 | UCTT | 0.086% | 5.9% | 1066 |
| SOLR@2008-07-24 |  | 0.078% | 5.3% | 241 |
| BLNK@2018-02-14 | BLNK | -0.073% | -4.9% | 138 |
| NVCR@2015-10-02 | NVCR | 0.069% | 4.7% | 624 |
| GMCR@2004-01-02 |  | 0.069% | 4.7% | 980 |
| AA@2016-11-01 | AA | 0.066% | 4.5% | 844 |
| SWKS@2004-01-02 | SWKS | -0.065% | -4.4% | 2282 |
| REGI@2012-01-19 | REGI | 0.060% | 4.1% | 1497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00619 | 52.1% | 0.3230% | 2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00345 | -92.8% | 0.3201% | 2.2% | yes |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.00558 | 55.5% | -0.3096% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00227 | 134.8% | 0.3062% | 2.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00335 | 84.2% | -0.2821% | -1.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00435 | 54.5% | 0.2369% | 1.6% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00472 | -46.8% | 0.2211% | 1.5% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00376 | 58.7% | 0.2206% | 1.5% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | -0.00441 | -48.7% | 0.2148% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00231 | 92.7% | 0.2139% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.10 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,431**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
