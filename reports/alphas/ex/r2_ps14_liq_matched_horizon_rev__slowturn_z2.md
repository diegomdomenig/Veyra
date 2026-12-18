# r2_ps14_liq_matched_horizon_rev__slowturn_z2

-Z_2 to t-1 only in the third with the lowest turnover.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 12% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.34 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 11.5% |
| cost-model cost a year | 4.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.60 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.57 |
| residual Sharpe after momentum and reversal | 0.35 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.62 |
| rank IC x 100 | -0.03 | 0.03 |
| IC t-stat | -0.47 | 0.28 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.57 |
| Sharpe, gross, best-net half-life | 0.24 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.35** | -0.01 | 0.44 | 0.44 |
| unsmoothed (h0) | 0.78 | 0.35 | -0.01 | 0.44 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.23 | -0.12 | -0.13 | 0.11 | 0.03 | -0.67 | -0.27 | -0.32 | -0.24 | 0.32 | 0.38 | 0.30 | 0.30 | -0.22 | 0.63 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.34 | 0.78 | -10.61% | 12.26% | 97.3% |
| 2 | -2.03 | 0.68 | -5.55% | 7.15% | 56.7% |
| 5 | -1.29 | 0.58 | -3.48% | 4.82% | 38.2% |
| 10 | -0.81 | 0.58 | -2.15% | 3.45% | 27.4% |
| 20 | -0.48 | 0.52 | -1.30% | 2.44% | 19.3% |
| 40 | -0.36 | 0.35 | -1.01% | 1.74% | 13.8% |
| 60 | -0.35 | 0.24 | -1.00% | 1.45% | 11.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.00 | -0.05 | -0.19 | -0.04 | 0.01 | -0.04 | -0.08 | -0.14 | -0.00 | 0.11 | 0.07 | 0.00 | -0.09 | 0.00 | 0.07 | 0.01 | 0.03 | -0.02 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 2.04 | -5.76 | 2.04 | -5.76 | 0.08 | -0.64 |
| 2013 | -0.22 | 0.93 | -8.44 | 0.93 | -8.44 | 0.67 | -0.27 |
| 2014 | -0.01 | 0.56 | -6.61 | 0.56 | -6.61 | 0.52 | -0.34 |
| 2015 | 0.11 | 1.78 | -6.26 | 1.78 | -6.26 | -1.07 | -1.67 |
| 2016 | -0.22 | 0.05 | -7.01 | 0.05 | -7.01 | 1.91 | 1.04 |
| 2017 | 0.06 | 0.23 | -7.40 | 0.23 | -7.40 | 0.16 | -0.64 |
| 2018 | 0.03 | 0.18 | -6.74 | 0.18 | -6.74 | -0.85 | -1.52 |
| 2019 | -0.24 | -1.47 | -9.20 | -1.47 | -9.20 | 1.22 | 0.58 |
| 2020 | 0.44 | 2.53 | 0.23 | 2.53 | 0.23 | 0.13 | -0.17 |
| 2021 | -0.41 | -0.65 | -5.42 | -0.65 | -5.42 | 0.38 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.89% against 1.90%).
- Against the market: long side 0.41% a year (Sharpe 0.16), short side 1.49% (Sharpe 0.47; positive = its names lagged the market); long share 22%. Raw: long 8.29%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.66% | 0.99 | 0.58 |
| mid | -8% | -0.16% | -0.17 | 0.21 |
| high | 21% | 0.40% | 0.53 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.074% | 3.9% | 2390 |
| CSTM@2013-05-23 | CSTM | 0.057% | 3.0% | 1345 |
| VMW@2007-08-14 | VMW | 0.056% | 2.9% | 2365 |
| CVI@2007-10-23 | CVI | -0.053% | -2.8% | 1091 |
| GIL@2004-01-02 | GIL | 0.051% | 2.7% | 1300 |
| COKE@2004-01-02 | COKE | -0.049% | -2.6% | 1857 |
| KAMNA@2004-01-02 | KAMN | 0.048% | 2.5% | 2110 |
| HSTM@2004-01-02 | HSTM | 0.047% | 2.5% | 2074 |
| ABH@2010-12-20 | RFP | -0.045% | -2.4% | 1070 |
| ITEK@2015-02-18 | RCKT | 0.043% | 2.3% | 166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00387 | 83.4% | 0.3228% | 1.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00388 | 74.3% | 0.2880% | 1.5% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.00431 | 56.4% | 0.2431% | 1.3% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00389 | -62.3% | -0.2420% | -1.3% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00382 | 62.4% | 0.2386% | 1.3% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00518 | -41.3% | -0.2140% | -1.1% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00282 | 71.6% | -0.2018% | -1.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00269 | -73.9% | -0.1985% | -1.0% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | -0.00493 | -40.2% | 0.1983% | 1.0% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | -0.00565 | -30.0% | 0.1693% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.11 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **10,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
