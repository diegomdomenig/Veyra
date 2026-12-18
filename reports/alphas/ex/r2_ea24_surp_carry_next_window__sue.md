# r2_ea24_surp_carry_next_window__sue

EA24 with Bernard & Thomas's measure: the SEC seasonal surprise eps_sue known at t, held in W(3) of the next release (X: the next fiscal quarter's release date a year earlier + 364 days).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.03 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -818% / 17% / 503% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.29 |
| residual Sharpe after momentum and reversal | -0.11 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.15 |
| rank IC x 100 | 0.04 | -0.04 |
| IC t-stat | 0.59 | -0.62 |
| P&L t-stat, gross, unsmoothed | -0.12 | -1.00 |
| Sharpe, gross, best-net half-life | 0.06 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.11** | 0.19 | -0.01 | 0.23 |
| unsmoothed (h0) | -0.04 | -0.28 | 0.18 | 0.78 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.01 | 0.03 | -0.01 | -0.01 | 0.41 | -0.01 | 0.18 | 0.13 | -0.19 | -0.22 | 0.00 | -0.15 | 0.26 | 0.25 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.04 | -6.84% | 6.25% | 49.6% |
| 2 | -0.46 | 0.03 | -3.08% | 3.10% | 24.6% |
| 5 | -0.56 | 0.01 | -1.95% | 1.79% | 14.2% |
| 10 | -0.73 | -0.09 | -1.49% | 1.08% | 8.6% |
| 20 | -0.52 | -0.03 | -0.93% | 0.66% | 5.2% |
| 40 | -0.40 | 0.01 | -0.70% | 0.50% | 3.9% |
| 60 | -0.31 | 0.06 | -0.55% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.03 | 0.01 | 0.02 | -0.02 | 0.08 | 0.02 | 0.02 | 0.09 | 0.04 | 0.07 | 0.06 | 0.09 | 0.09 | 0.05 | 0.05 | 0.08 | 0.12 | 0.11 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.15 | 0.65 | 0.23 | 1.21 | 0.41 | 0.65 | 0.23 |
| 2014 | 0.13 | 0.93 | 0.30 | 0.58 | -0.39 | 0.93 | 0.30 |
| 2015 | 0.33 | -0.16 | -0.58 | -1.57 | -2.28 | -0.16 | -0.58 |
| 2016 | -0.13 | -1.30 | -1.70 | -0.09 | -0.99 | -1.30 | -1.70 |
| 2017 | -0.37 | 0.04 | -0.40 | -1.58 | -2.29 | 0.04 | -0.40 |
| 2018 | -0.30 | 0.00 | -0.39 | -0.21 | -0.95 | 0.00 | -0.39 |
| 2019 | 0.01 | 0.17 | -0.27 | 1.40 | 0.82 | 0.17 | -0.27 |
| 2020 | 0.11 | -0.49 | -0.78 | 0.16 | -0.14 | -0.49 | -0.78 |
| 2021 | 0.41 | 1.35 | 0.95 | -0.58 | -1.33 | 1.35 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -818% of the gross P&L (17% of the absolute contributions); top 10 names: 503%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.12%).
- Against the market: long side 0.51% a year (Sharpe 0.39), short side -0.39% (Sharpe -0.34; positive = its names lagged the market); long share 408%. Raw: long 7.29%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.05% | 0.05 | 0.29 |
| mid | 15% | 0.02% | 0.02 | 0.30 |
| high | 41% | 0.05% | 0.05 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RMD@2004-01-02 | RMD | 0.074% | 64.6% | 2254 |
| ABMD@2004-01-02 | ABMD | 0.067% | 58.2% | 2248 |
| SCSC@2004-01-02 | SCSC | 0.058% | 50.1% | 2041 |
| RDEN@2004-01-02 | RDEN | 0.057% | 49.8% | 823 |
| RVLV@2019-06-07 | RVLV | 0.057% | 49.4% | 293 |
| WDC@2004-01-02 | WDC | 0.055% | 47.7% | 2254 |
| CELH@2017-05-24 | CELH | 0.055% | 47.7% | 293 |
| OSUR@2004-01-02 | OSUR | 0.052% | 45.5% | 1180 |
| JKHY@2004-01-02 | JKHY | 0.052% | 45.2% | 2251 |
| KEM@2010-06-22 |  | 0.052% | 45.0% | 798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-25 | SCSC@2004-01-02 | SCSC | -0.05080 | -14.5% | 0.7368% | 64.1% |  |
| 2013-01-25 | RMD@2004-01-02 | RMD | 0.10412 | 6.2% | 0.6503% | 56.6% |  |
| 2013-02-07 | OYOG@2004-01-02 | GEOS | -0.03197 | 17.5% | -0.5581% | -48.6% |  |
| 2013-01-31 | RDEN@2004-01-02 | RDEN | -0.02754 | -16.3% | 0.4478% | 39.0% |  |
| 2013-01-25 | KLAC@2004-01-02 | KLAC | -0.04944 | 8.4% | -0.4157% | -36.2% |  |
| 2015-11-04 | MXL@2010-03-24 | MXL | -0.01390 | 27.9% | -0.3875% | -33.7% |  |
| 2013-01-29 | KLIC@2004-01-02 | KLIC | 0.04399 | -8.3% | -0.3663% | -31.9% |  |
| 2013-01-22 | WDC@2004-01-02 | WDC | 0.05822 | 5.7% | 0.3313% | 28.8% |  |
| 2018-11-14 | SSTI@2017-06-07 | SSTI | 0.02112 | -15.4% | -0.3243% | -28.2% |  |
| 2021-02-05 | GPRO@2014-06-26 | GPRO | 0.01646 | -19.1% | -0.3150% | -27.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -138% of the gross P&L (32% of the absolute contributions); top 10 names: -623%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -1.99% against -0.43%).
- Against the market: long side 1.72% a year (Sharpe 0.16), short side -2.19% (Sharpe -0.29; positive = its names lagged the market); long share -365%. Raw: long 8.04%, short -8.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -324% | 1.38% | 0.20 | 0.19 |
| mid | 155% | -0.66% | -0.08 | 0.19 |
| high | 269% | -1.15% | -0.21 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 1.202% | -281.2% | 123 |
| GIII@2004-01-02 | GIII | 1.041% | -243.6% | 99 |
| AIR@2004-01-02 | AIR | 0.777% | -181.9% | 78 |
| BGG@2004-01-02 | BGG | 0.563% | -131.7% | 110 |
| RH@2012-11-02 | RH | 0.557% | -130.3% | 79 |
| PVH@2004-01-02 | PVH | -0.530% | 123.9% | 144 |
| WGO@2004-01-02 | WGO | -0.517% | 120.9% | 71 |
| FDS@2004-01-02 | FDS | 0.511% | -119.6% | 53 |
| MOV@2004-01-02 | MOV | -0.493% | 115.3% | 88 |
| VNCE@2013-11-22 | VNCE | -0.450% | 105.2% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.15973 | 124.5% | 19.8847% | -465.8% |  |
| 2020-03-18 | GES@2004-01-02 | GES | 0.23153 | -38.1% | -8.8150% | 206.5% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | -0.13874 | -38.5% | 5.3450% | -125.2% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | -0.10738 | -44.5% | 4.7782% | -111.9% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.10660 | -43.5% | -4.6341% | 108.6% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.11917 | 36.4% | 4.3427% | -101.7% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.12880 | -33.4% | -4.3037% | 100.8% |  |
| 2018-06-07 | CONN@2004-01-02 | CONN | 0.17105 | 24.6% | 4.2013% | -98.4% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.06322 | 60.2% | -3.8068% | 89.2% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.08561 | -36.5% | -3.1250% | 73.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.00 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **62,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
