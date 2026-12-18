# r2_ea24_surp_carry_next_window__pre_sue

EA24 with Bernard & Thomas's measure: the SEC seasonal surprise eps_sue known at t, held from X - 10 to X - 2 only (X as in W(3)), ended by any release.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1313% / 15% / 265% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.16 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | 0.16 |
| residual Sharpe after momentum and reversal | -0.18 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.19 |
| rank IC x 100 | 0.10 | 0.16 |
| IC t-stat | 1.94 | 2.97 |
| P&L t-stat, gross, unsmoothed | -0.20 | 0.50 |
| Sharpe, gross, best-net half-life | 0.03 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.03 | **-0.18** | 0.19 | -0.01 | 0.27 |
| unsmoothed (h0) | -0.07 | -0.18 | 0.14 | 0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | -0.01 | 0.03 | -0.00 | -0.02 | 0.44 | -0.00 | 0.18 | 0.14 | -0.19 | -0.23 | 0.04 | -0.13 | 0.28 | 0.31 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.07 | -6.02% | 5.48% | 43.5% |
| 2 | -0.63 | -0.04 | -3.36% | 2.91% | 23.1% |
| 5 | -0.81 | -0.17 | -2.19% | 1.51% | 12.0% |
| 10 | -0.82 | -0.16 | -1.44% | 0.93% | 7.4% |
| 20 | -0.59 | -0.05 | -0.95% | 0.64% | 5.1% |
| 40 | -0.45 | -0.01 | -0.73% | 0.49% | 3.9% |
| 60 | -0.37 | 0.03 | -0.61% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.06 | 0.03 | 0.01 | 0.06 | 0.01 | 0.01 | 0.03 | 0.05 | 0.02 | 0.06 | 0.10 | 0.04 | 0.04 | 0.09 | 0.07 | 0.14 | 0.13 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.28 | 0.47 | 0.01 | 1.52 | -0.09 | 0.47 | 0.01 |
| 2014 | 0.28 | 1.05 | 0.37 | -0.84 | -2.14 | 1.05 | 0.37 |
| 2015 | 0.44 | 1.09 | 0.66 | 2.12 | 1.00 | 1.09 | 0.66 |
| 2016 | 0.01 | -1.77 | -2.16 | 0.20 | -1.41 | -1.77 | -2.16 |
| 2017 | 0.24 | -0.67 | -1.17 | 0.45 | -0.93 | -0.67 | -1.17 |
| 2018 | 0.15 | -0.34 | -0.81 | -0.09 | -1.27 | -0.34 | -0.81 |
| 2019 | -0.24 | -0.48 | -0.97 | -0.76 | -2.13 | -0.48 | -0.97 |
| 2020 | -0.23 | -0.50 | -0.81 | -1.30 | -2.06 | -0.50 | -0.81 |
| 2021 | -0.08 | 1.76 | 1.38 | -1.03 | -2.11 | 1.76 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.03

- Top 1% of name-days: -1313% of the gross P&L (15% of the absolute contributions); top 10 names: 265%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.05%).
- Against the market: long side 0.29% a year (Sharpe 0.26), short side -0.25% (Sharpe -0.24; positive = its names lagged the market); long share 623%. Raw: long 7.17%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -328% | -0.15% | -0.15 | 0.28 |
| mid | 481% | 0.22% | 0.25 | 0.30 |
| high | -53% | -0.02% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABMD@2004-01-02 | ABMD | 0.068% | 147.4% | 2255 |
| MOXC@2016-11-15 | MOXC | 0.063% | 135.9% | 85 |
| QNST@2010-02-11 | QNST | -0.050% | -107.1% | 1011 |
| PAYC@2014-04-15 | PAYC | 0.042% | 90.7% | 1625 |
| PLUG@2004-01-02 | PLUG | 0.042% | 89.8% | 410 |
| ANGI@2011-11-17 | ANGI | -0.041% | -88.0% | 1884 |
| NVAX@2004-01-02 | NVAX | -0.040% | -87.2% | 956 |
| KLIC@2004-01-02 | KLIC | -0.039% | -84.6% | 2258 |
| TTWO@2004-01-02 | TTWO | 0.039% | 84.6% | 2256 |
| WDC@2004-01-02 | WDC | 0.039% | 83.4% | 2261 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-25 | SCSC@2004-01-02 | SCSC | -0.02224 | -14.5% | 0.3226% | 69.6% |  |
| 2013-02-08 | NUAN@2004-01-02 | NUAN | 0.01590 | -18.5% | -0.2946% | -63.5% |  |
| 2013-01-29 | KLIC@2004-01-02 | KLIC | 0.03511 | -8.3% | -0.2924% | -63.0% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00740 | -35.6% | 0.2638% | 56.9% |  |
| 2013-02-07 | OYOG@2004-01-02 | GEOS | -0.01450 | 17.5% | -0.2531% | -54.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00259 | 95.9% | 0.2486% | 53.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00134 | 171.6% | -0.2303% | -49.7% |  |
| 2014-02-26 | ANIK@2004-01-02 | ANIK | 0.00683 | 33.2% | 0.2264% | 48.8% |  |
| 2013-01-31 | RDEN@2004-01-02 | RDEN | -0.01334 | -16.3% | 0.2169% | 46.8% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00626 | -34.6% | -0.2167% | -46.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 467% of the gross P&L (30% of the absolute contributions); top 10 names: 294%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.18% against -0.33%).
- Against the market: long side 0.42% a year (Sharpe 0.09), short side -0.76% (Sharpe -0.17; positive = its names lagged the market); long share -122%. Raw: long 5.70%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 348% | -1.16% | -0.31 | 0.25 |
| mid | 186% | -0.62% | -0.19 | 0.25 |
| high | -434% | 1.45% | 0.47 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | 0.371% | -110.9% | 295 |
| HPEw@2015-10-19 | HPE | 0.329% | -98.4% | 156 |
| CONN@2004-01-02 | CONN | -0.324% | 97.0% | 226 |
| CMTL@2004-01-02 | CMTL | 0.323% | -96.7% | 292 |
| SGH@2017-05-24 | SGH | -0.306% | 91.6% | 91 |
| KBH@2004-01-02 | KBH | -0.303% | 90.7% | 154 |
| GIII@2004-01-02 | GIII | -0.281% | 84.1% | 298 |
| PRGS@2004-01-02 | PRGS | -0.272% | 81.3% | 241 |
| NCNO@2020-07-14 | NCNO | -0.267% | 79.9% | 13 |
| STML@2013-01-29 | STML | -0.251% | 75.0% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-29 | CMTL@2004-01-02 | CMTL | -0.18879 | -18.8% | 3.5424% | -106.1% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.07944 | 37.8% | -3.0058% | 90.0% |  |
| 2020-03-24 | RH@2012-11-02 | RH | 0.09135 | 29.4% | 2.6837% | -80.4% |  |
| 2017-09-01 | HPEw@2015-10-19 | HPE | -0.12818 | -20.8% | 2.6616% | -79.7% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | -0.07243 | -34.8% | 2.5205% | -75.5% |  |
| 2014-09-02 | CONN@2004-01-02 | CONN | 0.07885 | -30.8% | -2.4324% | 72.9% |  |
| 2020-03-24 | HOME@2016-08-04 | HOME | -0.09135 | 22.4% | -2.0432% | 61.2% |  |
| 2018-05-31 | CMN@2004-01-02 | CMD | 0.11779 | -15.9% | -1.8779% | 56.2% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.03455 | 50.8% | -1.7540% | 52.5% |  |
| 2020-09-23 | SFIX@2017-11-17 | SFIX | -0.10907 | -15.5% | 1.6927% | -50.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.08 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **62,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
