# r2_ea4_rev_surp_z__o63vs_ed30

EA4 DIAGNOSTIC (decision 2, not tradable): __own63_vs on records last edited within 30 days of the release.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.10 |
| IC t-stat (Newey-West, 10 lags) | 5.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0062 / 5.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.58 |
| residual Sharpe after momentum and reversal | 0.68 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.63 |
| rank IC x 100 | 0.51 | 0.55 |
| IC t-stat | 5.74 | 5.74 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.78 |
| Sharpe, gross, best-net half-life | 0.62 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.68** | 0.23 | 0.00 | 0.44 |
| unsmoothed (h0) | 0.76 | 0.68 | 0.23 | 0.00 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.18 | 0.05 | -0.05 | 0.07 | 0.65 | -0.04 | 0.38 | 0.11 | -0.36 | -0.32 | -0.26 | -0.24 | 0.39 | 0.55 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.76 | 0.21% | 0.74% | 5.9% |
| 2 | 0.17 | 0.64 | 0.26% | 0.53% | 4.2% |
| 5 | 0.18 | 0.60 | 0.29% | 0.46% | 3.7% |
| 10 | 0.19 | 0.57 | 0.32% | 0.42% | 3.4% |
| 20 | 0.22 | 0.56 | 0.39% | 0.38% | 3.1% |
| 40 | 0.29 | 0.60 | 0.54% | 0.35% | 2.8% |
| 60 | 0.33 | 0.62 | 0.63% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.50 | 0.48 | 0.47 | 0.48 | 0.47 | 0.45 | 0.45 | 0.44 | 0.45 | 0.45 | 0.46 | 0.45 | 0.43 | 0.41 | 0.41 | 0.43 | 0.44 | 0.44 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.38 | 1.00 | 0.50 | 1.00 | 0.50 | 0.07 | -0.21 |
| 2014 | 0.17 | 0.97 | 0.04 | 0.97 | 0.04 | 2.38 | 1.95 |
| 2015 | 0.84 | 1.41 | 0.69 | 1.41 | 0.69 | 1.25 | 0.90 |
| 2016 | 0.10 | -2.18 | -2.96 | -2.18 | -2.96 | -2.38 | -2.73 |
| 2017 | 0.70 | 1.91 | 1.04 | 1.91 | 1.04 | 2.24 | 1.83 |
| 2018 | 0.53 | 1.56 | 0.78 | 1.56 | 0.78 | 1.46 | 1.08 |
| 2019 | 0.20 | -0.11 | -0.78 | -0.11 | -0.78 | -0.92 | -1.26 |
| 2020 | 0.69 | 0.85 | 0.42 | 0.85 | 0.42 | 0.65 | 0.45 |
| 2021 | 0.92 | 1.93 | 1.28 | 1.93 | 1.28 | 1.98 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -52% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.23% against 1.17%).
- Against the market: long side 1.03% a year (Sharpe 0.72), short side 0.13% (Sharpe 0.09; positive = its names lagged the market); long share 89%. Raw: long 7.38%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.45% | 0.61 | 0.28 |
| mid | 17% | 0.20% | 0.24 | 0.29 |
| high | 44% | 0.52% | 0.65 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.144% | 12.3% | 862 |
| ESL@2004-01-02 |  | -0.110% | -9.4% | 1098 |
| SONC@2004-01-02 |  | -0.093% | -8.0% | 1214 |
| IHS@2005-11-11 | INFO | -0.064% | -5.5% | 1133 |
| RHAT@2004-01-02 |  | 0.060% | 5.1% | 1389 |
| DBRN@2004-01-02 | ASNA | -0.058% | -4.9% | 721 |
| IGTE@2004-01-02 |  | 0.052% | 4.4% | 494 |
| TIBX@2004-01-02 |  | -0.044% | -3.8% | 247 |
| CYBX@2004-01-02 | LIVN | 0.043% | 3.7% | 1789 |
| ACO@2004-01-02 | ACO | 0.042% | 3.6% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.14514 | 4.0% | -0.5759% | -4.9% |  |
| 2013-07-08 | ALOG@2004-01-02 | ALOG | -0.07236 | -4.7% | 0.3400% | 2.9% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.07198 | 4.6% | 0.3336% | 2.9% |  |
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.00624 | -48.6% | -0.3038% | -2.6% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.15476 | 1.9% | 0.2899% | 2.5% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.15396 | 1.9% | 0.2895% | 2.5% |  |
| 2013-07-01 | ALOG@2004-01-02 | ALOG | -0.07558 | 3.8% | -0.2885% | -2.5% |  |
| 2013-07-01 | SONC@2004-01-02 | SONC | -0.15476 | 1.6% | -0.2553% | -2.2% |  |
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.06976 | 3.6% | 0.2505% | 2.1% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.15184 | 1.6% | 0.2449% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.53 | 0.78 |

## Trials

Trials in this window, every evaluation counted: **31,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
