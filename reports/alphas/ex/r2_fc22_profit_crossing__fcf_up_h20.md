# r2_fc22_profit_crossing__fcf_up_h20

Up-crossings only: cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 20 sessions; down-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.47 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.65 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 183% / 39% / 15% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0095 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.69% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.52 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.21 |
| residual Sharpe after momentum and reversal | 0.47 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.54 |
| rank IC x 100 | 0.38 | -0.04 |
| IC t-stat | 0.98 | -0.13 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.76 |
| Sharpe, gross, best-net half-life | 0.60 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.61 | **0.47** | 0.09 | 0.07 | 0.04 |
| unsmoothed (h0) | 0.26 | 0.09 | 0.04 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.06 | 0.05 | -0.07 | 0.05 | -0.06 | 0.16 | -0.16 | 0.03 | -0.03 | -0.06 | -0.01 | 0.05 | 0.02 | 0.12 | 0.10 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.26 | -0.27% | 0.58% | 4.6% |
| 2 | -0.04 | 0.34 | -0.06% | 0.52% | 4.1% |
| 5 | -0.03 | 0.32 | -0.06% | 0.52% | 4.1% |
| 10 | 0.10 | 0.44 | 0.21% | 0.55% | 4.3% |
| 20 | 0.31 | 0.61 | 0.74% | 0.54% | 4.3% |
| 40 | 0.32 | 0.58 | 0.74% | 0.37% | 2.9% |
| 60 | 0.32 | 0.60 | 0.70% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.21 | 0.20 | 0.17 | 0.09 | -0.02 | 0.12 | -0.17 | -0.12 | -0.04 | 0.03 | 0.18 | 0.09 | -0.02 | -0.09 | -0.25 | -0.33 | -0.17 | -0.17 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | 2.21 | 1.87 | 1.24 | 0.45 | 2.04 | 1.77 |
| 2013 | -1.27 | 1.40 | 1.06 | -0.29 | -0.92 | 1.54 | 1.15 |
| 2014 | 1.54 | 0.57 | 0.23 | 1.54 | 0.84 | 0.82 | 0.47 |
| 2015 | 0.40 | -0.08 | -0.49 | 0.69 | 0.14 | 0.29 | -0.07 |
| 2016 | -1.70 | -0.31 | -0.65 | -0.13 | -0.60 | 0.48 | 0.16 |
| 2017 | 0.97 | 1.54 | 1.14 | 0.94 | 0.31 | 0.37 | 0.07 |
| 2018 | -0.32 | 2.35 | 2.04 | 1.29 | 0.64 | 1.87 | 1.57 |
| 2019 | 2.16 | 0.80 | 0.45 | 1.89 | 1.30 | 1.09 | 0.79 |
| 2020 | -0.05 | -0.74 | -0.92 | -0.55 | -0.73 | -0.54 | -0.74 |
| 2021 | 1.34 | 0.37 | 0.09 | -1.04 | -1.43 | -0.38 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.61

- Top 1% of name-days: 183% of the gross P&L (39% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.51% against 1.47%).
- Against the market: long side 1.54% a year (Sharpe 0.58), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 4.73%, short -3.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.19% | 0.71 | 0.30 |
| mid | 48% | 0.71% | 0.49 | 0.25 |
| high | -29% | -0.43% | -0.33 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.161% | 11.0% | 1904 |
| OII@2004-01-02 | OII | -0.148% | -10.1% | 1562 |
| IMPV@2011-11-09 |  | -0.125% | -8.5% | 1223 |
| TASR@2004-01-02 | AXON | 0.116% | 7.9% | 1686 |
| RUBI@2014-04-02 | MGNI | -0.112% | -7.6% | 753 |
| DXCM@2005-04-14 | DXCM | 0.110% | 7.5% | 1904 |
| MRNA@2018-12-07 | MRNA | 0.110% | 7.5% | 364 |
| NVTL@2004-01-02 | INSG | 0.109% | 7.4% | 364 |
| ATW@2004-01-02 |  | -0.105% | -7.2% | 1180 |
| MDCA@2004-01-02 | MDCA | 0.104% | 7.1% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01408 | 62.9% | 0.8865% | 6.0% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01559 | 55.4% | 0.8630% | 5.9% |  |
| 2014-04-10 | IMPV@2011-11-09 | IMPV | 0.01583 | -43.7% | -0.6918% | -4.7% |  |
| 2014-10-24 | DRIV@2004-01-02 | DRIV | 0.01419 | 47.6% | 0.6753% | 4.6% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | 0.01424 | 45.5% | 0.6481% | 4.4% |  |
| 2020-03-24 | OII@2004-01-02 | OII | 0.01478 | 41.7% | 0.6160% | 4.2% |  |
| 2020-03-09 | OII@2004-01-02 | OII | 0.01488 | -41.1% | -0.6119% | -4.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | 0.01532 | 38.8% | 0.5937% | 4.0% |  |
| 2020-03-19 | OII@2004-01-02 | OII | 0.01495 | 37.5% | 0.5605% | 3.8% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.01396 | -38.6% | -0.5393% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -84% of the gross P&L (42% of the absolute contributions); top 10 names: -193%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.36% against 0.37%).
- Against the market: long side 0.50% a year (Sharpe 0.30), short side -0.13% (Sharpe -0.16; positive = its names lagged the market); long share 137%. Raw: long -0.30%, short 0.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 0.59% | 0.53 | 0.09 |
| mid | -5% | -0.02% | -0.02 | 0.07 |
| high | -56% | -0.21% | -0.28 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | -0.148% | -40.3% | 459 |
| SAH@2004-01-02 | SAH | -0.143% | -38.8% | 547 |
| CMN@2004-01-02 |  | -0.125% | -33.9% | 518 |
| RUBI@2014-04-02 | MGNI | -0.111% | -30.3% | 233 |
| FTI@2004-01-02 | FTI | -0.099% | -26.8% | 547 |
| REGI@2012-01-19 | REGI | 0.092% | 25.0% | 450 |
| ELY@2004-01-02 | ELY | -0.090% | -24.5% | 547 |
| GE@2004-01-02 | GE | -0.086% | -23.3% | 547 |
| MRNA@2018-12-07 | MRNA | 0.081% | 22.1% | 103 |
| TDSC@2004-01-02 | DDD | -0.080% | -21.9% | 532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01510 | 62.9% | 0.9505% | 25.9% |  |
| 2020-03-09 | OII@2004-01-02 | OII | 0.01461 | -41.1% | -0.6008% | -16.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | 0.01533 | 38.8% | 0.5942% | 16.2% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | 0.01510 | -38.6% | -0.5832% | -15.9% |  |
| 2020-03-19 | OII@2004-01-02 | OII | 0.01494 | 37.5% | 0.5602% | 15.3% |  |
| 2020-03-12 | PRIM@2008-08-04 | PRIM | 0.01434 | -35.0% | -0.5023% | -13.7% |  |
| 2020-03-18 | CDLX@2018-02-09 | CDLX | 0.01532 | -32.7% | -0.5006% | -13.6% |  |
| 2020-03-19 | ELY@2004-01-02 | ELY | 0.01414 | 35.0% | 0.4951% | 13.5% |  |
| 2020-03-19 | AMC@2013-12-18 | AMC | 0.01315 | 36.4% | 0.4792% | 13.1% |  |
| 2020-03-18 | CWK@2018-08-02 | CWK | 0.01437 | -32.1% | -0.4616% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.19 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **69,092**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
