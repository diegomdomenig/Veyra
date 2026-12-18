# r2_ea4_rev_surp_z__large_o63vs

EA4 __own63_vs on the more liquid half (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 11% / 13% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.40 |
| IC t-stat (Newey-West, 10 lags) | 6.86 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0085 / 6.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.79 |
| residual Sharpe after momentum and reversal | 0.95 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.84 |
| rank IC x 100 | 0.53 | 0.55 |
| IC t-stat | 6.86 | 6.86 |
| P&L t-stat, gross, unsmoothed | 2.94 | 2.56 |
| Sharpe, gross, best-net half-life | 0.82 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.95** | 0.24 | -0.01 | 0.46 |
| unsmoothed (h0) | 0.93 | 0.95 | 0.24 | -0.01 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | 0.20 | 0.08 | -0.07 | 0.05 | 0.67 | 0.02 | 0.43 | 0.09 | -0.40 | -0.34 | -0.32 | -0.29 | 0.41 | 0.60 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.93 | 0.57% | 0.73% | 5.8% |
| 2 | 0.37 | 0.81 | 0.60% | 0.51% | 4.1% |
| 5 | 0.36 | 0.75 | 0.60% | 0.45% | 3.5% |
| 10 | 0.36 | 0.71 | 0.62% | 0.41% | 3.2% |
| 20 | 0.40 | 0.72 | 0.73% | 0.37% | 2.9% |
| 40 | 0.49 | 0.77 | 0.94% | 0.33% | 2.6% |
| 60 | 0.55 | 0.82 | 1.09% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.51 | 0.49 | 0.49 | 0.48 | 0.48 | 0.47 | 0.46 | 0.46 | 0.45 | 0.44 | 0.45 | 0.45 | 0.44 | 0.42 | 0.42 | 0.42 | 0.41 | 0.42 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.40 | 0.42 | -0.36 | 0.42 | -0.36 | -0.30 | -0.71 |
| 2014 | 0.37 | 1.98 | 0.95 | 1.98 | 0.95 | 2.68 | 2.17 |
| 2015 | 0.92 | 3.10 | 2.40 | 3.10 | 2.40 | 2.23 | 1.90 |
| 2016 | 0.28 | -1.02 | -1.77 | -1.02 | -1.77 | -1.87 | -2.21 |
| 2017 | 0.66 | 2.11 | 1.24 | 2.11 | 1.24 | 2.61 | 2.23 |
| 2018 | 0.46 | 1.32 | 0.62 | 1.32 | 0.62 | 1.52 | 1.16 |
| 2019 | 0.31 | -0.23 | -0.79 | -0.23 | -0.79 | -0.58 | -0.87 |
| 2020 | 0.52 | 0.91 | 0.52 | 0.91 | 0.52 | 0.83 | 0.66 |
| 2021 | 0.80 | 1.29 | 0.75 | 1.29 | 0.75 | 1.84 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -30% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.59% against 1.51%).
- Against the market: long side 1.26% a year (Sharpe 0.50), short side 0.23% (Sharpe 0.10; positive = its names lagged the market); long share 85%. Raw: long 7.64%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.02 | 0.00 |
| mid | 29% | 0.43% | 0.60 | 0.25 |
| high | 71% | 1.08% | 0.84 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TIBX@2004-01-02 |  | -0.105% | -7.0% | 311 |
| GIS@2004-01-02 | GIS | 0.099% | 6.5% | 2085 |
| RHAT@2004-01-02 |  | 0.089% | 5.9% | 1452 |
| IHS@2005-11-11 | INFO | -0.083% | -5.5% | 1844 |
| ADBE@2004-01-02 | ADBE | 0.079% | 5.2% | 2117 |
| CAG@2004-01-02 | CAG | -0.059% | -3.9% | 2028 |
| MW@2004-01-02 | TLRD | 0.046% | 3.0% | 737 |
| VEEV@2013-10-16 | VEEV | 0.044% | 2.9% | 1627 |
| FTNT@2009-11-18 | FTNT | 0.044% | 2.9% | 2014 |
| FDS@2004-01-02 | FDS | 0.044% | 2.9% | 2048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-26 | ADBE@2004-01-02 | ADBE | 0.13309 | 3.0% | 0.3929% | 2.6% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.08187 | 4.6% | 0.3795% | 2.5% |  |
| 2013-07-11 | GIS@2004-01-02 | GIS | 0.15986 | 2.2% | 0.3587% | 2.4% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.09590 | 3.6% | 0.3443% | 2.3% |  |
| 2013-06-26 | TIBX@2004-01-02 | TIBX | -0.12678 | 2.5% | -0.3220% | -2.1% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | 0.05353 | 5.4% | 0.2915% | 1.9% |  |
| 2013-07-10 | BKS@2004-01-02 | BKS | 0.04477 | -6.3% | -0.2814% | -1.9% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.12541 | 2.0% | 0.2543% | 1.7% |  |
| 2013-07-09 | BKS@2004-01-02 | BKS | 0.04596 | 5.4% | 0.2472% | 1.6% |  |
| 2013-06-27 | MW@2004-01-02 | MW | 0.09116 | 2.6% | 0.2350% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.40 | 0.87 |

## Trials

Trials in this window, every evaluation counted: **31,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
