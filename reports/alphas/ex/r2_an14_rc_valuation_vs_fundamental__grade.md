# r2_an14_rc_valuation_vs_fundamental__grade

Graded: x = sF + 0.5 sN - sV (F full, N half, V reversed), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 17% / 50% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.98 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.36 |
| residual Sharpe after momentum and reversal | 0.29 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.49 |
| rank IC x 100 | 0.16 | 0.22 |
| IC t-stat | 2.98 | 3.92 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.18 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.29** | 0.31 | 0.02 | 0.47 |
| unsmoothed (h0) | 0.47 | 0.46 | 0.21 | -0.07 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.10 | 0.07 | 0.09 | -0.01 | -0.07 | 0.64 | -0.07 | 0.26 | 0.13 | -0.32 | -0.24 | -0.21 | -0.17 | 0.21 | 0.48 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.47 | -0.87% | 1.65% | 13.1% |
| 2 | -0.34 | 0.32 | -0.73% | 1.16% | 9.2% |
| 5 | -0.31 | 0.25 | -0.66% | 0.93% | 7.4% |
| 10 | -0.26 | 0.24 | -0.52% | 0.75% | 5.9% |
| 20 | -0.13 | 0.28 | -0.27% | 0.58% | 4.6% |
| 40 | 0.05 | 0.41 | 0.11% | 0.45% | 3.6% |
| 60 | 0.18 | 0.50 | 0.37% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 | 0.13 | 0.11 | 0.11 | 0.10 | 0.13 | 0.12 | 0.12 | 0.10 | 0.08 | 0.09 | 0.07 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.61 | 0.24 | 0.82 | -0.24 | 0.61 | 0.24 |
| 2013 | 0.45 | 1.41 | 1.01 | 2.76 | 1.73 | 1.41 | 1.01 |
| 2014 | 0.21 | 1.52 | 1.08 | 1.84 | 0.76 | 1.52 | 1.08 |
| 2015 | 0.27 | 1.08 | 0.72 | 1.94 | 0.93 | 1.08 | 0.72 |
| 2016 | 0.03 | -1.49 | -1.81 | -0.50 | -1.44 | -1.49 | -1.81 |
| 2017 | -0.04 | 0.39 | -0.01 | -0.39 | -1.48 | 0.39 | -0.01 |
| 2018 | -0.11 | 0.49 | 0.06 | -1.17 | -2.15 | 0.49 | 0.06 |
| 2019 | 0.16 | -0.22 | -0.52 | 0.03 | -0.77 | -0.22 | -0.52 |
| 2020 | 0.28 | 0.23 | 0.00 | -0.01 | -0.60 | 0.23 | 0.00 |
| 2021 | 0.26 | 1.86 | 1.58 | 0.31 | -0.40 | 1.86 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -90% of the gross P&L (17% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.10% against 1.02%).
- Against the market: long side 0.69% a year (Sharpe 0.52), short side 0.31% (Sharpe 0.21; positive = its names lagged the market); long share 69%. Raw: long 8.56%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.30% | 0.46 | 0.18 |
| mid | 26% | 0.26% | 0.27 | 0.32 |
| high | 44% | 0.45% | 0.30 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.107% | 10.5% | 464 |
| AVII@2004-01-02 | SRPT | -0.083% | -8.1% | 2328 |
| FB@2012-05-18 | FB | 0.077% | 7.5% | 2162 |
| AMD@2004-01-02 | AMD | 0.067% | 6.6% | 1532 |
| NFLX@2004-01-02 | NFLX | 0.062% | 6.1% | 2517 |
| SOLR@2008-07-24 |  | 0.062% | 6.1% | 506 |
| SQ@2015-11-19 | SQ | 0.060% | 5.9% | 1279 |
| XEC@2004-01-02 |  | 0.055% | 5.3% | 2475 |
| ARNA@2004-01-02 | ARNA | 0.052% | 5.1% | 1530 |
| TDSC@2004-01-02 | DDD | 0.049% | 4.8% | 2296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00339 | 199.7% | -0.6769% | -6.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00416 | 85.8% | -0.3574% | -3.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00384 | 62.5% | 0.2401% | 2.4% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00913 | 26.0% | -0.2376% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00250 | -92.8% | 0.2322% | 2.3% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00212 | 97.6% | -0.2067% | -2.0% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00696 | 29.6% | 0.2062% | 2.0% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.00609 | 28.7% | 0.1747% | 1.7% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.00871 | 19.7% | -0.1719% | -1.7% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | -0.00885 | -18.8% | 0.1668% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -85% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.16% against 1.03%).
- Against the market: long side 0.87% a year (Sharpe 0.54), short side 0.16% (Sharpe 0.09; positive = its names lagged the market); long share 84%. Raw: long 8.74%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.26% | 0.30 | 0.15 |
| mid | 38% | 0.39% | 0.34 | 0.31 |
| high | 37% | 0.38% | 0.23 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.101% | -9.8% | 1519 |
| VRX@2004-01-02 | BHC | 0.085% | 8.2% | 1101 |
| SOLR@2008-07-24 |  | 0.083% | 8.0% | 270 |
| NFLX@2004-01-02 | NFLX | 0.080% | 7.8% | 1954 |
| XEC@2004-01-02 |  | 0.077% | 7.5% | 1674 |
| URBN@2004-01-02 | URBN | -0.070% | -6.8% | 1693 |
| AVII@2004-01-02 | SRPT | -0.060% | -5.8% | 1111 |
| FSLR@2006-11-17 | FSLR | 0.060% | 5.8% | 1856 |
| LPI@2011-12-15 | LPI | 0.058% | 5.6% | 959 |
| SPR@2006-11-21 | SPR | 0.057% | 5.5% | 1457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00496 | -92.8% | 0.4605% | 4.5% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00224 | 199.7% | -0.4479% | -4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00261 | 130.4% | -0.3409% | -3.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00405 | 74.6% | -0.3022% | -2.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00305 | -87.3% | 0.2662% | 2.6% | yes |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00530 | 48.1% | 0.2550% | 2.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00284 | 87.0% | -0.2475% | -2.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00471 | -51.5% | 0.2423% | 2.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00280 | 85.8% | -0.2402% | -2.3% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00334 | 70.5% | -0.2355% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.16 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **89,567**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
