# r2_fc32_cash_confirmation__rev_fade_h10

__rev_fade (|r| c) held 10 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.26** |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.23 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 23% / 7% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.86 |
| IC t-stat (Newey-West, 10 lags) | 6.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0136 / 6.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.26 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.26 | 1.12 |
| residual Sharpe after momentum and reversal | 1.23 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 1.11 |
| rank IC x 100 | 0.40 | 0.38 |
| IC t-stat | 6.74 | 6.22 |
| P&L t-stat, gross, unsmoothed | 3.80 | 3.35 |
| Sharpe, gross, best-net half-life | 0.59 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.26 | **1.23** | 0.11 | -0.02 | 0.03 |
| unsmoothed (h0) | 1.26 | 1.23 | 0.11 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.03 | 0.02 | -0.03 | -0.09 | 0.51 | -0.03 | 0.20 | 0.10 | -0.20 | -0.21 | -0.07 | -0.16 | 0.34 | 0.36 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 1.26 | -0.79% | 4.15% | 32.9% |
| 2 | -0.41 | 0.68 | -0.96% | 2.35% | 18.6% |
| 5 | -0.44 | 0.59 | -0.76% | 1.57% | 12.5% |
| 10 | -0.63 | 0.32 | -0.99% | 1.26% | 10.0% |
| 20 | -0.06 | 0.51 | -0.09% | 0.62% | 4.9% |
| 40 | 0.16 | 0.60 | 0.26% | 0.47% | 3.7% |
| 60 | 0.19 | 0.59 | 0.32% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.31 | 0.23 | 0.17 | 0.13 | 0.16 | 0.14 | 0.16 | 0.19 | 0.13 | 0.11 | 0.13 | 0.17 | 0.10 | 0.14 | 0.18 | 0.15 | 0.20 | 0.16 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.00 | -0.01 | 2.00 | -0.01 | 2.32 | 1.94 |
| 2013 | 0.40 | 0.10 | -2.41 | 0.10 | -2.41 | 0.16 | -0.43 |
| 2014 | 0.43 | 1.24 | -0.93 | 1.24 | -0.93 | 0.76 | 0.20 |
| 2015 | 0.64 | 2.45 | 0.57 | 2.45 | 0.57 | 2.31 | 1.84 |
| 2016 | 0.61 | 3.43 | 1.61 | 3.43 | 1.61 | -0.34 | -0.80 |
| 2017 | 0.87 | 3.35 | 1.25 | 3.35 | 1.25 | 0.96 | 0.57 |
| 2018 | 0.45 | 2.74 | 1.09 | 2.74 | 1.09 | 2.09 | 1.66 |
| 2019 | 0.11 | -0.43 | -1.98 | -0.43 | -1.98 | -1.35 | -1.81 |
| 2020 | 0.05 | 0.05 | -0.82 | 0.05 | -0.82 | -1.18 | -1.48 |
| 2021 | 0.11 | 0.52 | -0.78 | 0.52 | -0.78 | 1.20 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.26

- Top 1% of name-days: 37% of the gross P&L (23% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 3.50% against 3.53%).
- Against the market: long side 1.85% a year (Sharpe 0.67), short side 1.67% (Sharpe 0.61; positive = its names lagged the market); long share 53%. Raw: long 7.36%, short -3.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 2.01% | 1.16 | 0.18 |
| mid | 6% | 0.21% | 0.12 | 0.21 |
| high | 37% | 1.31% | 0.67 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.261% | -7.4% | 194 |
| JWN@2004-01-02 | JWN | 0.168% | 4.8% | 366 |
| KMRT@2004-01-02 | SHLD | 0.163% | 4.6% | 193 |
| DDS@2004-01-02 | DDS | 0.156% | 4.4% | 367 |
| GIII@2004-01-02 | GIII | 0.156% | 4.4% | 325 |
| SPLK@2012-04-19 | SPLK | -0.148% | -4.2% | 298 |
| GMCR@2004-01-02 | GMCR | 0.142% | 4.0% | 140 |
| CMN@2004-01-02 |  | -0.139% | -3.9% | 199 |
| WDC@2004-01-02 | WDC | -0.138% | -3.9% | 368 |
| CTRN@2005-05-18 | CTRN | 0.138% | 3.9% | 238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02015 | 58.4% | -1.1769% | -3.3% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.03561 | 30.9% | -1.1013% | -3.1% |  |
| 2020-03-19 | BNFT@2013-09-18 | BNFT | -0.02755 | 34.6% | -0.9539% | -2.7% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02467 | 38.4% | 0.9466% | 2.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01764 | 52.7% | 0.9294% | 2.6% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.03522 | 25.3% | -0.8911% | -2.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.01144 | 71.9% | 0.8233% | 2.3% |  |
| 2020-04-15 | PVH@2004-01-02 | PVH | -0.06207 | -11.7% | 0.7286% | 2.1% |  |
| 2020-03-23 | CUTR@2004-03-31 | CUTR | -0.03420 | 20.0% | -0.6848% | -1.9% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.02595 | 25.8% | 0.6698% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.27 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **79,669**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
