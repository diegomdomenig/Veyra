# r2_fc31_cfo_resid_10q__large_h5

__h5 in the larger half by market cap (previous session).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.80 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 29% / 13% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 5.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0134 / 4.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.72 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.72 |
| residual Sharpe after momentum and reversal | 0.80 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.72 |
| rank IC x 100 | 0.25 | 0.24 |
| IC t-stat | 5.00 | 4.43 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.80 |
| Sharpe, gross, best-net half-life | 0.64 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.80** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.70 | 0.65 | 0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.03 | -0.00 | 0.02 | -0.12 | 0.16 | -0.00 | 0.01 | 0.05 | -0.02 | -0.08 | 0.04 | -0.09 | 0.10 | 0.07 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.70 | -2.72% | 4.50% | 35.7% |
| 2 | -0.22 | 0.87 | -0.56% | 2.63% | 20.8% |
| 5 | -0.34 | 0.75 | -0.59% | 1.72% | 13.6% |
| 10 | -0.67 | 0.40 | -0.98% | 1.35% | 10.7% |
| 20 | -0.05 | 0.63 | -0.06% | 0.61% | 4.8% |
| 40 | 0.10 | 0.62 | 0.14% | 0.42% | 3.4% |
| 60 | 0.17 | 0.64 | 0.23% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.12 | 0.05 | 0.11 | 0.15 | 0.12 | 0.07 | 0.07 | 0.13 | 0.15 | 0.15 | 0.02 | 0.09 | 0.01 | 0.00 | 0.02 | 0.06 | 0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.80 | 0.26 | 1.63 | -0.51 | 1.55 | 1.16 |
| 2013 | 0.20 | 1.89 | 0.35 | 1.99 | -0.72 | -0.13 | -0.67 |
| 2014 | 0.24 | 1.49 | -0.21 | 1.57 | -1.15 | 2.36 | 1.79 |
| 2015 | 0.17 | 0.29 | -0.76 | 0.03 | -1.88 | 1.01 | 0.50 |
| 2016 | 0.13 | -0.14 | -1.54 | 0.00 | -2.15 | -0.30 | -0.90 |
| 2017 | 0.44 | 1.97 | 0.67 | 1.40 | -0.38 | 0.25 | -0.30 |
| 2018 | 0.32 | 1.58 | 0.46 | 1.63 | -0.19 | 2.46 | 1.93 |
| 2019 | 0.35 | 0.83 | -0.25 | 0.54 | -1.15 | -1.14 | -1.72 |
| 2020 | 0.17 | 1.08 | 0.32 | 1.29 | 0.06 | -0.93 | -1.29 |
| 2021 | 0.04 | -0.28 | -1.06 | -0.88 | -2.10 | 1.90 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 53% of the gross P&L (29% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.12% against 2.21%).
- Against the market: long side 0.91% a year (Sharpe 0.31), short side 1.30% (Sharpe 0.46; positive = its names lagged the market); long share 41%. Raw: long 4.07%, short -1.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.13 | 0.01 |
| mid | 3% | 0.06% | 0.04 | 0.16 |
| high | 96% | 2.11% | 0.87 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | 0.274% | 12.4% | 220 |
| GPS@2004-01-02 | GPS | -0.272% | -12.3% | 249 |
| MDB@2017-10-19 | MDB | 0.228% | 10.3% | 66 |
| WDC@2004-01-02 | WDC | -0.216% | -9.8% | 610 |
| PSTG@2015-10-07 | PSTG | -0.177% | -8.0% | 116 |
| LTD@2004-01-02 | LB | 0.168% | 7.6% | 254 |
| LULU@2007-07-30 | LULU | -0.168% | -7.6% | 234 |
| CRM@2004-06-23 | CRM | 0.152% | 6.9% | 395 |
| NTAP@2004-01-02 | NTAP | 0.152% | 6.9% | 349 |
| URBN@2004-01-02 | URBN | 0.149% | 6.7% | 154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.02567 | 71.9% | 1.8465% | 8.4% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.04900 | 28.1% | 1.3789% | 6.2% |  |
| 2020-04-08 | HQY@2014-07-31 | HQY | -0.12378 | 10.5% | -1.3050% | -5.9% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | -0.08056 | 15.9% | -1.2825% | -5.8% |  |
| 2020-04-06 | HQY@2014-07-31 | HQY | -0.12577 | 9.5% | -1.1968% | -5.4% |  |
| 2020-04-06 | PSTG@2015-10-07 | PSTG | -0.08366 | 12.4% | -1.0398% | -4.7% |  |
| 2020-04-06 | VRNT@2004-01-02 | VRNT | 0.09068 | 11.2% | 1.0149% | 4.6% |  |
| 2020-04-07 | PVH@2004-01-02 | PVH | 0.05132 | 17.7% | 0.9072% | 4.1% |  |
| 2020-04-06 | MDB@2017-10-19 | MDB | 0.08984 | 9.9% | 0.8934% | 4.0% |  |
| 2014-06-09 | DG@2009-11-13 | DG | 0.11670 | 7.3% | 0.8573% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 10% of the gross P&L (22% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.90% against 1.88%).
- Against the market: long side 0.93% a year (Sharpe 0.35), short side 0.95% (Sharpe 0.35; positive = its names lagged the market); long share 49%. Raw: long 1.63%, short 0.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.12% | 0.38 | 0.01 |
| mid | 32% | 0.60% | 0.37 | 0.12 |
| high | 62% | 1.17% | 0.49 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTC@2004-01-02 | TTC | 0.363% | 19.3% | 114 |
| NDSN@2004-01-02 | NDSN | -0.310% | -16.5% | 109 |
| CRM@2004-06-23 | CRM | 0.238% | 12.6% | 94 |
| MRVL@2004-01-02 | MRVL | -0.221% | -11.7% | 58 |
| GPS@2004-01-02 | GPS | -0.195% | -10.4% | 91 |
| JWN@2004-01-02 | JWN | 0.176% | 9.3% | 86 |
| VSAT@2004-01-02 | VSAT | -0.165% | -8.8% | 95 |
| KEYSw@2014-10-20 | KEYS | 0.164% | 8.7% | 59 |
| FLEX@2004-01-02 | FLEX | 0.152% | 8.0% | 148 |
| ZM@2019-04-18 | ZM | -0.151% | -8.0% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-12 | NDSN@2004-01-02 | NDSN | 0.16216 | -12.8% | -2.0798% | -11.0% |  |
| 2015-06-10 | KMRT@2004-01-02 | SHLD | -0.06339 | -19.4% | 1.2277% | 6.5% |  |
| 2018-06-05 | GPS@2004-01-02 | GPS | -0.15485 | 6.8% | -1.0557% | -5.6% |  |
| 2020-03-11 | TTC@2004-01-02 | TTC | -0.17858 | -5.8% | 1.0350% | 5.5% |  |
| 2020-03-12 | TTC@2004-01-02 | TTC | -0.23147 | -4.4% | 1.0148% | 5.4% |  |
| 2021-03-18 | FCEL@2004-01-02 | FCEL | -0.10971 | -9.1% | 0.9961% | 5.3% |  |
| 2018-12-17 | NTNX@2016-09-30 | NTNX | 0.07977 | -11.8% | -0.9438% | -5.0% |  |
| 2019-08-19 | PCG@2004-01-02 | PCG | -0.03513 | -25.3% | 0.8880% | 4.7% |  |
| 2020-04-03 | HQY@2014-07-31 | HQY | -0.13648 | -6.4% | 0.8707% | 4.6% |  |
| 2020-12-16 | COUP@2016-10-06 | COUP | -0.18355 | 4.7% | -0.8548% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.31 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **75,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
