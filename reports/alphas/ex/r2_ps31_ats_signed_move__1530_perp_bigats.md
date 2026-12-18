# r2_ps31_ats_signed_move__1530_perp_bigats

__1530_perp within names usually traded in large lots (above-median ats).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.07 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.27 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 15% / 53% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.42 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 10.4% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.17 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.14 | 0.11 |
| residual Sharpe after momentum and reversal | 0.07 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.14 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.41 | 1.41 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.37 |
| Sharpe, gross, best-net half-life | 0.26 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.29 | **0.07** | 0.07 | 0.07 | 0.08 |
| unsmoothed (h0) | 0.14 | 0.06 | 0.03 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.06 | 0.27 | 0.04 | -0.09 | 0.30 | 0.17 | -0.12 | 0.21 | -0.00 | -0.13 | -0.07 | -0.18 | -0.09 | 0.25 | 0.22 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.74 | 0.14 | -10.90% | 10.85% | 86.1% |
| 2 | -4.46 | 0.06 | -6.38% | 6.22% | 49.4% |
| 5 | -3.03 | 0.12 | -4.37% | 4.30% | 34.1% |
| 10 | -2.09 | 0.23 | -3.04% | 3.13% | 24.8% |
| 20 | -1.42 | 0.29 | -2.07% | 2.24% | 17.8% |
| 40 | -0.97 | 0.28 | -1.43% | 1.59% | 12.6% |
| 60 | -0.79 | 0.26 | -1.17% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.01 | -0.02 | 0.02 | -0.01 | -0.00 | 0.01 | 0.00 | -0.01 | 0.03 | 0.02 | 0.09 | 0.09 | 0.04 | 0.01 | -0.01 | 0.05 | 0.08 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.56 | -1.70 | 0.68 | -9.02 | 0.45 | -0.95 |
| 2013 | 0.02 | 0.72 | -1.64 | -0.68 | -11.54 | 0.79 | -0.67 |
| 2014 | 0.16 | -1.22 | -2.92 | 0.41 | -8.33 | -1.40 | -2.46 |
| 2015 | 0.08 | -0.32 | -2.10 | 0.76 | -7.52 | -0.28 | -1.39 |
| 2016 | -0.08 | -0.62 | -2.68 | 0.31 | -8.76 | 0.07 | -1.17 |
| 2017 | 0.09 | 1.22 | -1.23 | 0.02 | -11.87 | 1.19 | -0.29 |
| 2018 | 0.33 | 0.15 | -1.97 | 1.54 | -7.24 | -0.50 | -1.78 |
| 2019 | -0.09 | -0.81 | -2.79 | -1.64 | -11.25 | -0.51 | -1.61 |
| 2020 | 0.12 | 1.15 | 0.15 | -0.06 | -4.62 | 1.28 | 0.65 |
| 2021 | -0.05 | 1.40 | 0.04 | 0.05 | -6.62 | 0.98 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.29

- Top 1% of name-days: 35% of the gross P&L (15% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.40% against 0.42%).
- Against the market: long side 0.65% a year (Sharpe 0.29), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 159%. Raw: long 8.51%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.10% | -0.18 | 0.14 |
| mid | -13% | -0.05% | -0.07 | 0.33 |
| high | 137% | 0.57% | 0.49 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.079% | 18.9% | 1371 |
| WIX@2013-11-06 | WIX | 0.055% | 13.2% | 1306 |
| TTD@2016-09-21 | TTD | 0.049% | 11.9% | 1034 |
| ENPH@2012-03-30 | ENPH | 0.045% | 10.8% | 591 |
| OAS@2010-06-17 | OAS | -0.041% | -9.8% | 1907 |
| SYNA@2004-01-02 | SYNA | -0.040% | -9.5% | 2517 |
| UBNT@2011-10-14 | UI | -0.038% | -9.2% | 2033 |
| PANW@2012-07-20 | PANW | 0.038% | 9.1% | 2084 |
| RETA@2016-05-26 | RETA | 0.037% | 8.9% | 802 |
| ERI@2014-09-22 | CZR | 0.037% | 8.9% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00297 | 108.3% | 0.3215% | 7.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00197 | 108.0% | -0.2131% | -5.1% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.00472 | -33.6% | -0.1588% | -3.8% |  |
| 2020-03-24 | ERI@2014-09-22 | ERI | 0.00350 | 44.2% | 0.1546% | 3.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00362 | 42.4% | 0.1534% | 3.7% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.00434 | 33.1% | 0.1439% | 3.5% |  |
| 2021-07-21 | PTIE@2004-01-02 | SAVA | 0.00456 | 29.5% | 0.1345% | 3.2% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | 0.00485 | -27.2% | -0.1318% | -3.2% |  |
| 2020-04-06 | ERI@2014-09-22 | ERI | 0.00343 | 38.1% | 0.1305% | 3.1% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.00466 | 28.0% | 0.1304% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -127% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.14% against 0.20%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 59%. Raw: long 8.00%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.17% | 0.34 | 0.14 |
| mid | 207% | 0.41% | 0.46 | 0.34 |
| high | -192% | -0.38% | -0.35 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARE@2014-01-31 | RARE | -0.050% | -25.4% | 1503 |
| SNTA@2007-02-06 | MDGL | 0.045% | 22.8% | 919 |
| DOOR@2013-09-09 | DOOR | 0.043% | 21.6% | 1616 |
| ERI@2014-09-22 | CZR | -0.042% | -21.2% | 765 |
| OPHT@2013-09-25 | OPHT | 0.041% | 21.0% | 418 |
| JBX@2004-01-02 | JACK | -0.041% | -20.6% | 2063 |
| COHR@2004-01-02 | COHR | 0.041% | 20.5% | 2517 |
| UBNT@2011-10-14 | UI | -0.039% | -19.8% | 1650 |
| HUBS@2014-10-09 | HUBS | -0.037% | -18.9% | 1538 |
| SAM@2004-01-02 | SAM | 0.036% | 18.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00166 | 145.0% | 0.2402% | 12.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00071 | 295.4% | 0.2085% | 10.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00232 | -86.4% | 0.2001% | 10.1% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00174 | 108.0% | 0.1877% | 9.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00248 | -68.0% | -0.1684% | -8.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00253 | 65.5% | 0.1660% | 8.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00184 | -89.9% | 0.1654% | 8.4% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00199 | 71.9% | 0.1428% | 7.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00184 | 74.6% | -0.1371% | -6.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00228 | 57.0% | -0.1298% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.06 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **29,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
