# r2_fs29_cover_vs_bs_gap__accel

-(change per 91 days after the quarter end - change per 91 days inside the quarter, from the previous cover date): buybacks stepped up after the blackout, held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.05 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.31 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 13% / -51% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.99 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.53 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.23 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.16 | 0.15 |
| residual Sharpe after momentum and reversal | 0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.20 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.99 | 1.05 |
| P&L t-stat, gross, unsmoothed | 0.53 | 0.52 |
| Sharpe, gross, best-net half-life | 0.27 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **0.05** | 0.17 | 0.05 | 0.18 |
| unsmoothed (h0) | 0.16 | -0.05 | 0.16 | 0.07 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.22 | 0.05 | -0.04 | 0.14 | 0.38 | -0.09 | 0.30 | 0.03 | -0.27 | -0.22 | -0.29 | -0.18 | 0.28 | 0.28 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.16 | -1.83% | 1.95% | 15.4% |
| 2 | -0.56 | 0.14 | -1.19% | 1.24% | 9.8% |
| 5 | -0.39 | 0.19 | -0.72% | 0.83% | 6.6% |
| 10 | -0.20 | 0.27 | -0.37% | 0.59% | 4.7% |
| 20 | -0.11 | 0.29 | -0.20% | 0.47% | 3.7% |
| 40 | -0.07 | 0.27 | -0.13% | 0.40% | 3.2% |
| 60 | -0.07 | 0.24 | -0.14% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.07 | 0.09 | 0.08 | 0.11 | 0.10 | 0.11 | 0.12 | 0.10 | 0.11 | 0.12 | 0.11 | 0.12 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.32 | -0.13 | -0.24 | -1.39 | 0.64 | 0.24 |
| 2013 | -0.28 | 0.00 | -0.55 | -1.01 | -2.21 | -0.18 | -0.66 |
| 2014 | 0.20 | 0.27 | -0.20 | 0.11 | -1.05 | 0.24 | -0.15 |
| 2015 | 0.14 | 0.92 | 0.44 | 1.21 | 0.18 | 1.01 | 0.59 |
| 2016 | -0.19 | -0.89 | -1.37 | -0.95 | -2.08 | -0.94 | -1.36 |
| 2017 | 0.03 | 0.03 | -0.42 | -0.95 | -2.12 | -0.26 | -0.64 |
| 2018 | 0.07 | 1.23 | 0.80 | -0.13 | -1.18 | 1.66 | 1.28 |
| 2019 | 0.09 | 0.18 | -0.20 | 1.90 | 0.87 | 0.01 | -0.32 |
| 2020 | 0.43 | 1.19 | 0.92 | 0.94 | 0.26 | 1.20 | 0.96 |
| 2021 | 0.13 | -0.68 | -1.00 | -0.10 | -0.72 | -0.93 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: 9% of the gross P&L (13% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.54% against 0.52%).
- Against the market: long side 1.12% a year (Sharpe 0.61), short side -0.58% (Sharpe -0.40; positive = its names lagged the market); long share 209%. Raw: long 8.97%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | -0.36% | -0.36 | 0.34 |
| mid | 60% | 0.32% | 0.28 | 0.36 |
| high | 109% | 0.57% | 0.66 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.101% | -19.3% | 2200 |
| PAYC@2014-04-15 | PAYC | -0.077% | -14.6% | 1701 |
| DXCM@2005-04-14 | DXCM | 0.076% | 14.5% | 2517 |
| MANH@2004-01-02 | MANH | -0.061% | -11.6% | 2517 |
| AVII@2004-01-02 | SRPT | 0.054% | 10.4% | 2328 |
| HUN@2005-02-11 | HUN | -0.053% | -10.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.053% | 10.1% | 2014 |
| PBYI@2012-10-19 | PBYI | -0.053% | -10.1% | 1951 |
| AVAN@2008-04-07 | CLDX | -0.052% | -10.0% | 914 |
| SWKS@2004-01-02 | SWKS | -0.051% | -9.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00235 | 295.4% | -0.6937% | -13.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00219 | 140.1% | 0.3066% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00206 | 145.0% | 0.2988% | 5.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00271 | 108.0% | 0.2932% | 5.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00280 | 101.1% | -0.2826% | -5.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00250 | 112.2% | -0.2806% | -5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00096 | 281.1% | 0.2703% | 5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00233 | 114.4% | -0.2670% | -5.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00233 | 103.9% | -0.2421% | -4.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00259 | 88.3% | -0.2286% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: 253% of the gross P&L (15% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.46% against 0.37%).
- Against the market: long side 1.17% a year (Sharpe 0.53), short side -0.78% (Sharpe -0.35; positive = its names lagged the market); long share 297%. Raw: long 9.01%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.08% | 0.06 | 0.32 |
| mid | 14% | 0.05% | 0.04 | 0.36 |
| high | 64% | 0.24% | 0.16 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.288% | -78.6% | 1403 |
| BLI@2004-01-02 | BIG | -0.139% | -38.0% | 1680 |
| RAD@2004-01-02 | RAD | 0.113% | 30.8% | 966 |
| WDC@2004-01-02 | WDC | 0.104% | 28.3% | 1592 |
| PMTC@2004-01-02 | PTC | -0.101% | -27.5% | 1682 |
| AVGO@2009-08-06 | AVGO | 0.093% | 25.3% | 1092 |
| UNFI@2004-01-02 | UNFI | 0.092% | 25.0% | 1520 |
| LOW@2004-01-02 | LOW | 0.079% | 21.6% | 1636 |
| COHR@2004-01-02 | COHR | -0.079% | -21.5% | 1575 |
| AVAV@2007-01-23 | AVAV | 0.077% | 20.9% | 1654 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01240 | 134.8% | -1.6718% | -45.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01507 | 67.9% | -1.0230% | -27.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01103 | 92.7% | -1.0227% | -27.9% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01356 | -60.0% | 0.8136% | 22.2% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01469 | 45.4% | -0.6666% | -18.2% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.01535 | -42.1% | 0.6464% | 17.6% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01355 | -44.3% | 0.5999% | 16.4% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01026 | 51.1% | -0.5240% | -14.3% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | -0.02175 | 23.6% | -0.5124% | -14.0% |  |
| 2018-01-17 | ICHR@2016-12-09 | ICHR | 0.02457 | 19.8% | 0.4857% | 13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **11,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
