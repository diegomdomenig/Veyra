# r2_an52_pt_batch_relative__u_noinit

As u without initiations: batches of one broker's non-initiation items with a valid target in one session and 2-digit SIC, at least 4 companies.

Family AN, catalogue idea AN52; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.25 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.48 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 30% / 107% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.89% / -0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.44 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.24 | 0.22 |
| residual Sharpe after momentum and reversal | 0.25 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.04 | 1.84 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.66 |
| Sharpe, gross, best-net half-life | 0.35 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.26 |
| best-net half-life | 10 | 20 |
| style R² | 0.04 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.35 | **0.25** | -0.01 | 0.12 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.13 | -0.01 | 0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.03 | -0.06 | 0.05 | 0.02 | -0.03 | -0.15 | 0.02 | -0.07 | 0.00 | 0.04 | 0.06 | -0.02 | 0.03 | 0.04 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.24 | -0.49% | 1.18% | 9.4% |
| 2 | -0.05 | 0.25 | -0.17% | 0.88% | 7.0% |
| 5 | 0.09 | 0.34 | 0.33% | 0.71% | 5.7% |
| 10 | 0.12 | 0.35 | 0.39% | 0.59% | 4.7% |
| 20 | 0.10 | 0.32 | 0.33% | 0.49% | 3.9% |
| 40 | -0.02 | 0.19 | -0.07% | 0.42% | 3.3% |
| 60 | -0.55 | -0.33 | -1.56% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.12 | 0.10 | 0.11 | 0.10 | 0.11 | 0.11 | 0.08 | 0.11 | 0.10 | 0.09 | 0.08 | 0.11 | 0.10 | 0.15 | 0.11 | 0.12 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.42 | 0.22 | 0.64 | 0.23 | 0.42 | 0.22 |
| 2013 | 0.09 | 1.82 | 1.38 | 0.70 | 0.06 | 1.82 | 1.38 |
| 2014 | 0.12 | 1.02 | 0.75 | 0.30 | -0.04 | 1.02 | 0.75 |
| 2015 | -0.05 | 1.02 | 0.86 | 0.27 | 0.05 | 1.02 | 0.86 |
| 2016 | 0.11 | -0.46 | -0.61 | -0.31 | -0.51 | -0.46 | -0.61 |
| 2017 | 1.77 | -0.45 | -0.51 | 0.96 | 0.88 | -0.45 | -0.51 |
| 2018 | -0.45 | -1.61 | -1.87 | -2.75 | -3.15 | -1.61 | -1.87 |
| 2019 | 0.08 | 0.94 | 0.58 | 1.63 | 1.05 | 0.94 | 0.58 |
| 2020 | 0.37 | 1.05 | 0.74 | 1.14 | 0.67 | 1.05 | 0.74 |
| 2021 | 0.20 | 1.28 | 0.86 | 1.48 | 0.87 | 1.28 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.35

- Top 1% of name-days: 22% of the gross P&L (30% of the absolute contributions); top 10 names: 107%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.47% against 1.17%).
- Against the market: long side 1.89% a year (Sharpe 0.51), short side -0.71% (Sharpe -0.17; positive = its names lagged the market); long share 160%. Raw: long 9.57%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.49% | 0.41 | 0.07 |
| mid | 51% | 0.60% | 0.26 | 0.19 |
| high | 7% | 0.08% | 0.03 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VVUS@2004-01-02 | VVUS | -0.406% | -34.6% | 573 |
| VRX@2004-01-02 | BHC | 0.383% | 32.7% | 1043 |
| CIE@2009-12-16 | CIE | 0.283% | 24.1% | 579 |
| AXL@2004-01-02 | AXL | 0.242% | 20.7% | 703 |
| PVA@2004-01-02 | PVA | 0.207% | 17.7% | 248 |
| TEX@2004-01-02 | TEX | 0.197% | 16.8% | 1090 |
| ATW@2004-01-02 | ATW | 0.195% | 16.6% | 776 |
| HP@2004-01-02 | HP | -0.170% | -14.5% | 1367 |
| OZRK@2004-01-02 | OZK | 0.165% | 14.0% | 970 |
| ADXS@2013-10-17 | ADXS | 0.164% | 14.0% | 100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04758 | 77.5% | -3.6894% | -31.5% |  |
| 2016-01-21 | WPXw@2011-12-12 | WPX | -0.12177 | 20.2% | -2.4628% | -21.0% |  |
| 2016-01-25 | WPXw@2011-12-12 | WPX | -0.12080 | -14.7% | 1.7717% | 15.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02172 | 81.6% | -1.7716% | -15.1% |  |
| 2016-01-19 | WPXw@2011-12-12 | WPX | -0.11549 | -13.8% | 1.5902% | 13.6% |  |
| 2016-01-26 | WPXw@2011-12-12 | WPX | -0.11255 | 13.3% | -1.4948% | -12.8% |  |
| 2016-02-12 | AXL@2004-01-02 | AXL | 0.05586 | 22.5% | 1.2550% | 10.7% |  |
| 2016-01-21 | MRO@2004-01-02 | MRO | 0.09704 | 11.8% | 1.1481% | 9.8% |  |
| 2016-01-25 | PKG@2004-01-02 | PKG | 0.08819 | -13.0% | -1.1425% | -9.8% |  |
| 2016-02-05 | PAYC@2014-04-15 | PAYC | 0.07893 | -14.4% | -1.1367% | -9.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 18% of the gross P&L (20% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.14% against 0.87%).
- Against the market: long side 1.37% a year (Sharpe 0.34), short side -0.49% (Sharpe -0.11; positive = its names lagged the market); long share 156%. Raw: long 8.26%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.45% | 0.29 | 0.06 |
| mid | 100% | 0.87% | 0.38 | 0.17 |
| high | -51% | -0.44% | -0.16 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRO@2004-01-02 | MRO | -0.374% | -43.0% | 781 |
| ADXS@2013-10-17 | ADXS | 0.332% | 38.2% | 42 |
| VVUS@2004-01-02 | VVUS | -0.285% | -32.8% | 190 |
| TEX@2004-01-02 | TEX | 0.242% | 27.9% | 662 |
| EIX@2004-01-02 | EIX | 0.228% | 26.3% | 917 |
| TWTR@2013-11-07 | TWTR | -0.217% | -25.0% | 496 |
| PKG@2004-01-02 | PKG | -0.191% | -21.9% | 542 |
| PXD@2004-01-02 | PXD | 0.182% | 21.0% | 1186 |
| BCEI@2011-12-15 |  | 0.178% | 20.4% | 494 |
| CLR@2007-05-15 | CLR | -0.167% | -19.3% | 1099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03720 | 77.5% | -2.8844% | -33.2% |  |
| 2016-01-21 | WPXw@2011-12-12 | WPX | -0.13305 | 20.2% | -2.6909% | -31.0% |  |
| 2016-06-16 | TTI@2004-01-02 | TTI | 0.14796 | -13.6% | -2.0177% | -23.2% |  |
| 2016-01-25 | WPXw@2011-12-12 | WPX | -0.12817 | -14.7% | 1.8798% | 21.7% |  |
| 2016-01-19 | WPXw@2011-12-12 | WPX | -0.12872 | -13.8% | 1.7725% | 20.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.02172 | 81.6% | -1.7718% | -20.4% |  |
| 2016-03-02 | ADXS@2013-10-17 | ADXS | 0.06581 | 26.6% | 1.7511% | 20.2% |  |
| 2015-10-05 | VRX@2004-01-02 | VRX | -0.12763 | -10.3% | 1.3203% | 15.2% |  |
| 2018-06-22 | PCG@2004-01-02 | PCG | 0.20504 | 5.9% | 1.2091% | 13.9% |  |
| 2016-01-21 | MRO@2004-01-02 | MRO | 0.10164 | 11.8% | 1.2026% | 13.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.15 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,361**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
