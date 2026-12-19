# r2_fc33_accruals_at_filing__ctrl_c_h10

Control on the hold-10 book: SUR(cfo_q / assets[1]) (FC31's cash-flow surprise), held 10 sessions from the 10-Q.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.66** |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.61 / 1.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 23% / 2% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 3.25 |
| IC t-stat (Newey-West, 10 lags) | 7.85 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0158 / 7.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.66 | 1.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.66 | 1.35 |
| residual Sharpe after momentum and reversal | 1.61 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.45 |
| rank IC x 100 | 0.47 | 0.44 |
| IC t-stat | 7.85 | 7.28 |
| P&L t-stat, gross, unsmoothed | 4.99 | 4.20 |
| Sharpe, gross, best-net half-life | 0.52 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.66 | **1.61** | 0.10 | 0.01 | 0.03 |
| unsmoothed (h0) | 1.66 | 1.61 | 0.10 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.01 | 0.01 | -0.03 | -0.11 | 0.48 | -0.01 | 0.15 | 0.10 | -0.17 | -0.19 | -0.02 | -0.12 | 0.29 | 0.32 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 1.66 | 0.24% | 4.18% | 33.2% |
| 2 | -0.24 | 0.88 | -0.54% | 2.35% | 18.7% |
| 5 | -0.38 | 0.73 | -0.61% | 1.57% | 12.4% |
| 10 | -0.45 | 0.54 | -0.66% | 1.22% | 9.7% |
| 20 | -0.10 | 0.51 | -0.14% | 0.62% | 4.9% |
| 40 | 0.06 | 0.54 | 0.10% | 0.47% | 3.7% |
| 60 | 0.09 | 0.52 | 0.15% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.33 | 0.25 | 0.23 | 0.19 | 0.16 | 0.16 | 0.20 | 0.17 | 0.17 | 0.14 | 0.08 | 0.13 | 0.11 | 0.11 | 0.15 | 0.15 | 0.19 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.55 | -0.64 | 1.55 | -0.64 | 1.76 | 1.32 |
| 2013 | 0.36 | 1.03 | -1.61 | 1.03 | -1.61 | 1.13 | 0.48 |
| 2014 | 0.50 | 2.11 | -0.10 | 2.11 | -0.10 | 0.99 | 0.42 |
| 2015 | 0.76 | 3.43 | 1.39 | 3.43 | 1.39 | 2.38 | 1.89 |
| 2016 | 0.77 | 2.74 | 1.24 | 2.74 | 1.24 | -0.66 | -1.12 |
| 2017 | 0.75 | 2.14 | -0.10 | 2.14 | -0.10 | 0.30 | -0.12 |
| 2018 | 0.41 | 2.63 | 0.77 | 2.63 | 0.77 | 2.10 | 1.62 |
| 2019 | 0.32 | 0.14 | -1.46 | 0.14 | -1.46 | -1.14 | -1.63 |
| 2020 | 0.13 | 0.96 | 0.10 | 0.96 | 0.10 | -1.45 | -1.76 |
| 2021 | 0.31 | 1.98 | 0.37 | 1.98 | 0.37 | 1.75 | 1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.66

- Top 1% of name-days: 35% of the gross P&L (23% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 4.64% against 4.59%).
- Against the market: long side 2.85% a year (Sharpe 1.02), short side 1.71% (Sharpe 0.63; positive = its names lagged the market); long share 62%. Raw: long 7.83%, short -3.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 2.54% | 1.32 | 0.19 |
| mid | 6% | 0.29% | 0.17 | 0.21 |
| high | 38% | 1.76% | 0.98 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.198% | -4.3% | 197 |
| JWN@2004-01-02 | JWN | 0.183% | 4.0% | 365 |
| GIII@2004-01-02 | GIII | 0.182% | 4.0% | 325 |
| PLCE@2004-01-02 | PLCE | -0.179% | -3.9% | 359 |
| BBY@2004-01-02 | BBY | 0.162% | 3.5% | 255 |
| CONN@2004-01-02 | CONN | 0.156% | 3.4% | 218 |
| CTRN@2005-05-18 | CTRN | 0.156% | 3.4% | 219 |
| WDC@2004-01-02 | WDC | -0.137% | -3.0% | 370 |
| FLXN@2014-02-12 |  | -0.129% | -2.8% | 200 |
| FRED@2004-01-02 | FRED | -0.126% | -2.8% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02443 | 81.1% | -1.9808% | -4.3% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04860 | 27.9% | 1.3551% | 3.0% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.06169 | 16.9% | 1.0444% | 2.3% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02720 | 38.4% | 1.0438% | 2.3% |  |
| 2020-06-01 | MYOV@2016-10-27 | MYOV | 0.02669 | 38.2% | 1.0195% | 2.2% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01552 | 58.4% | -0.9061% | -2.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01219 | 71.9% | 0.8767% | 1.9% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.01597 | 51.8% | 0.8265% | 1.8% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02609 | 30.9% | -0.8066% | -1.8% |  |
| 2014-12-02 | DGLY@2008-01-02 | DGLY | -0.01689 | 45.2% | -0.7636% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.28 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **81,629**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
