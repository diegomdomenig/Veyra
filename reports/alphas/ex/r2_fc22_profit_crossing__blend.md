# r2_fc22_profit_crossing__blend

The main's events plus the FCF crossing's (FC22 d), scores added where a name has both; each held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 23% / 22% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | 0.0046 / 3.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 1.23% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.66 |
| residual Sharpe after momentum and reversal | 0.76 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.62 |
| rank IC x 100 | 0.25 | 0.16 |
| IC t-stat | 2.14 | 1.58 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.19 |
| Sharpe, gross, best-net half-life | 0.85 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.34 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.76** | 0.26 | 0.01 | 0.30 |
| unsmoothed (h0) | 0.85 | 0.76 | 0.26 | 0.01 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.14 | -0.02 | 0.00 | -0.01 | 0.49 | -0.03 | 0.14 | 0.12 | -0.25 | -0.28 | -0.20 | -0.21 | 0.29 | 0.34 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.85 | 0.96% | 0.64% | 5.1% |
| 2 | 0.25 | 0.60 | 0.54% | 0.52% | 4.1% |
| 5 | 0.12 | 0.45 | 0.26% | 0.47% | 3.7% |
| 10 | 0.02 | 0.33 | 0.04% | 0.43% | 3.4% |
| 20 | -0.11 | 0.20 | -0.23% | 0.40% | 3.1% |
| 40 | -0.29 | 0.01 | -0.60% | 0.36% | 2.9% |
| 60 | -0.39 | -0.10 | -0.79% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.21 | 0.22 | 0.21 | 0.24 | 0.23 | 0.22 | 0.20 | 0.16 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.14 | 0.15 | 0.15 | 0.13 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.60 | 1.06 | 1.60 | 1.06 | 1.60 | 1.06 |
| 2013 | -0.11 | 1.15 | 0.60 | 1.15 | 0.60 | 1.15 | 0.60 |
| 2014 | 0.18 | 2.04 | 1.51 | 2.04 | 1.51 | 2.04 | 1.51 |
| 2015 | 0.18 | 1.28 | 0.86 | 1.28 | 0.86 | 1.28 | 0.86 |
| 2016 | 0.58 | 0.01 | -0.47 | 0.01 | -0.47 | 0.01 | -0.47 |
| 2017 | 0.51 | 2.55 | 2.08 | 2.55 | 2.08 | 2.55 | 2.08 |
| 2018 | 0.28 | 0.55 | 0.04 | 0.55 | 0.04 | 0.55 | 0.04 |
| 2019 | -0.21 | 1.36 | 0.94 | 1.36 | 0.94 | 1.36 | 0.94 |
| 2020 | -0.07 | -0.25 | -0.51 | -0.25 | -0.51 | -0.25 | -0.51 |
| 2021 | 1.31 | 0.40 | -0.02 | 0.40 | -0.02 | 0.40 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: -30% of the gross P&L (23% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.73% against 1.85%).
- Against the market: long side 0.63% a year (Sharpe 0.39), short side 1.23% (Sharpe 0.57; positive = its names lagged the market); long share 34%. Raw: long 8.49%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.97% | 0.74 | 0.37 |
| mid | 20% | 0.38% | 0.30 | 0.33 |
| high | 27% | 0.51% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.082% | -4.4% | 943 |
| ADPT@2014-06-25 | ADPT | 0.075% | 4.1% | 442 |
| MDCA@2004-01-02 | MDCA | 0.075% | 4.0% | 692 |
| CDE@2004-01-02 | CDE | 0.072% | 3.9% | 1968 |
| X@2004-01-02 | X | 0.068% | 3.7% | 2517 |
| UCO@2004-01-02 | AROC | 0.066% | 3.6% | 2011 |
| RUBI@2014-04-02 | MGNI | -0.065% | -3.5% | 944 |
| DXCM@2005-04-14 | DXCM | 0.064% | 3.4% | 2517 |
| MRO@2004-01-02 | MRO | 0.063% | 3.4% | 2454 |
| LSCC@2004-01-02 | LSCC | 0.063% | 3.4% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00262 | 124.5% | 0.3266% | 1.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00314 | 81.1% | -0.2547% | -1.4% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00373 | -68.0% | 0.2534% | 1.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00273 | -87.3% | 0.2386% | 1.3% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00316 | 72.9% | 0.2301% | 1.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00342 | 64.9% | 0.2215% | 1.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00274 | 78.7% | 0.2160% | 1.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00362 | -59.5% | 0.2153% | 1.2% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.00441 | -48.1% | -0.2120% | -1.1% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | -0.00359 | -57.4% | 0.2061% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.16 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **68,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
