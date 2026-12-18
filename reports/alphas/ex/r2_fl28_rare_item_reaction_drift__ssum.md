# r2_fl28_rare_item_reaction_drift__ssum

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's summed item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; surprisal summed over the filing's items instead of the max; held t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 19% / 36% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.95 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.62 |
| residual Sharpe after momentum and reversal | 0.76 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.60 |
| rank IC x 100 | 0.18 | 0.08 |
| IC t-stat | 2.35 | 1.00 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.89 |
| Sharpe, gross, best-net half-life | -0.02 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.87 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.76** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.76 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.02 | -0.01 | -0.02 | -0.04 | 0.02 | -0.02 | 0.01 | 0.01 | -0.00 | 0.01 | -0.00 | 0.01 | 0.04 | 0.01 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.71 | -2.67% | 3.39% | 26.9% |
| 2 | -1.72 | 0.43 | -2.19% | 2.49% | 19.8% |
| 5 | -1.67 | 0.21 | -1.94% | 1.93% | 15.3% |
| 10 | -1.37 | 0.17 | -1.48% | 1.42% | 11.3% |
| 20 | -1.04 | 0.15 | -1.09% | 1.01% | 8.0% |
| 40 | -0.86 | 0.06 | -0.92% | 0.73% | 5.8% |
| 60 | -0.82 | -0.02 | -0.90% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.00 | 0.04 | -0.01 | 0.02 | -0.03 | -0.08 | -0.03 | -0.06 | -0.05 | -0.13 | -0.08 | -0.08 | -0.06 | -0.05 | 0.01 | 0.08 | 0.10 | 0.11 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.42 | -3.43 | -0.42 | -3.43 | -1.68 | -2.62 |
| 2013 | 0.13 | 0.40 | -2.84 | 0.40 | -2.84 | -0.42 | -1.38 |
| 2014 | 0.38 | 1.83 | -1.53 | 1.83 | -1.53 | 0.78 | -0.09 |
| 2015 | -0.24 | -1.64 | -4.49 | -1.64 | -4.49 | -0.13 | -1.00 |
| 2016 | 0.39 | 2.03 | -0.85 | 2.03 | -0.85 | -0.05 | -0.84 |
| 2017 | 0.03 | 0.41 | -2.65 | 0.41 | -2.65 | 0.73 | -0.18 |
| 2018 | 0.16 | 1.53 | -1.05 | 1.53 | -1.05 | 0.06 | -0.79 |
| 2019 | 0.48 | -0.06 | -2.89 | -0.06 | -2.89 | -1.82 | -2.63 |
| 2020 | 0.35 | 1.03 | -0.85 | 1.03 | -0.85 | 0.91 | 0.31 |
| 2021 | 0.19 | 1.64 | -0.61 | 1.64 | -0.61 | 0.72 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 88% of the gross P&L (19% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 0.90% against 0.97%).
- Against the market: long side 0.19% a year (Sharpe 0.17), short side 0.78% (Sharpe 0.66; positive = its names lagged the market); long share 19%. Raw: long 8.03%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.19% | 0.21 | 0.30 |
| mid | 54% | 0.53% | 0.57 | 0.32 |
| high | 26% | 0.26% | 0.31 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.112% | 11.5% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.072% | 7.4% | 1742 |
| ADS@2004-01-02 | ADS | -0.052% | -5.3% | 2517 |
| AMC@2013-12-18 | AMC | 0.048% | 5.0% | 1491 |
| AAOI@2013-09-26 | AAOI | 0.047% | 4.9% | 1553 |
| BPMC@2015-04-30 | BPMC | 0.044% | 4.6% | 1300 |
| ACAD@2004-05-27 | ACAD | -0.044% | -4.5% | 2245 |
| IHP@2004-01-02 | DIN | 0.042% | 4.3% | 2517 |
| CWEI@2004-01-02 |  | 0.041% | 4.2% | 1340 |
| PBYI@2012-10-19 | PBYI | 0.039% | 4.1% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3355% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00187 | 172.2% | -0.3222% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00211 | 134.8% | 0.2845% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00193 | 130.4% | 0.2523% | 2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00254 | 92.7% | 0.2357% | 2.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00205 | 103.9% | -0.2134% | -2.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00255 | 81.4% | -0.2077% | -2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00211 | 96.0% | 0.2022% | 2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00239 | -81.2% | 0.1942% | 2.0% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00206 | 87.7% | -0.1805% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.20 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **22,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
