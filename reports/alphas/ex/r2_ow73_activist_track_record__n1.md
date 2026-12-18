# r2_ow73_activist_track_record__n1

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 1 (shrunk by n + 3; more events).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.17 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 497% / 53% / 260% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.10 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.22 | -0.20 |
| residual Sharpe after momentum and reversal | 0.10 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.16 |
| rank IC x 100 | -0.17 | -0.18 |
| IC t-stat | -0.88 | -1.06 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.64 |
| Sharpe, gross, best-net half-life | 0.11 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.02 |
| best-net half-life | 60 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **0.10** | 0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.22 | -0.23 | 0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | -0.05 | 0.03 | 0.00 | -0.02 | 0.03 | 0.01 | -0.05 | 0.05 | -0.03 | 0.06 | 0.02 | 0.08 | -0.06 | 0.02 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.22 | -2.11% | 0.77% | 6.1% |
| 2 | -0.31 | -0.15 | -1.60% | 0.60% | 4.8% |
| 5 | -0.28 | -0.13 | -1.43% | 0.54% | 4.3% |
| 10 | -0.23 | -0.08 | -1.16% | 0.50% | 4.0% |
| 20 | -0.15 | -0.00 | -0.71% | 0.46% | 3.6% |
| 40 | -0.07 | 0.09 | -0.29% | 0.42% | 3.3% |
| 60 | -0.05 | 0.11 | -0.19% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.19 | -0.14 | -0.19 | -0.21 | -0.18 | -0.19 | -0.13 | -0.10 | -0.08 | -0.08 | -0.12 | -0.08 | -0.14 | -0.18 | -0.20 | -0.23 | -0.22 | -0.21 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.68 | 0.50 | 0.60 | 0.38 | 0.68 | 0.50 |
| 2013 | -0.01 | -1.78 | -1.95 | -1.61 | -1.83 | -1.78 | -1.95 |
| 2014 | 0.83 | 1.54 | 1.34 | 0.48 | 0.23 | 1.54 | 1.34 |
| 2015 | -0.76 | -1.61 | -1.82 | -0.59 | -0.85 | -1.61 | -1.82 |
| 2016 | -0.30 | -0.20 | -0.37 | -0.19 | -0.37 | -0.20 | -0.37 |
| 2017 | 0.22 | -0.64 | -0.79 | 0.22 | 0.04 | -0.64 | -0.79 |
| 2018 | -0.76 | 0.25 | 0.06 | -0.37 | -0.62 | 0.25 | 0.06 |
| 2019 | 0.28 | 1.91 | 1.78 | -0.37 | -0.56 | 1.91 | 1.78 |
| 2020 | -2.00 | 0.76 | 0.63 | -0.04 | -0.19 | 0.76 | 0.63 |
| 2021 | 1.02 | -0.77 | -0.94 | -0.57 | -0.78 | -0.77 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: 497% of the gross P&L (53% of the absolute contributions); top 10 names: 260%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.68% against 0.46%).
- Against the market: long side -0.49% a year (Sharpe -0.14), short side 0.92% (Sharpe 0.26; positive = its names lagged the market); long share -115%. Raw: long 7.35%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -135% | -0.62% | -0.20 | 0.30 |
| mid | 572% | 2.65% | 0.87 | 0.36 |
| high | -338% | -1.56% | -0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.330% | 71.4% | 1913 |
| REZI@2018-10-29 | REZI | 0.323% | 69.8% | 103 |
| NFLX@2004-01-02 | NFLX | -0.306% | -66.3% | 2517 |
| OLN@2004-01-02 | OLN | 0.305% | 66.1% | 2517 |
| TEN@2004-01-02 | TEN | 0.260% | 56.2% | 2181 |
| RCAP@2013-06-05 | RCAP | 0.258% | 55.8% | 252 |
| EVH@2015-06-05 | EVH | 0.256% | 55.3% | 1300 |
| SWIR@2004-01-02 | SWIR | 0.245% | 53.0% | 1887 |
| GLNG@2004-01-02 | GLNG | -0.243% | -52.6% | 2517 |
| DVN@2004-01-02 | DVN | -0.226% | -48.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.02253 | 76.6% | -1.7252% | -37.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.02352 | 71.6% | 1.6832% | 36.5% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | -0.03884 | -42.4% | 1.6452% | 35.6% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.02319 | 57.1% | -1.3250% | -28.7% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01822 | -71.0% | -1.2940% | -28.0% |  |
| 2020-03-16 | RRGB@2004-01-02 | RRGB | -0.03396 | -34.4% | 1.1667% | 25.3% |  |
| 2020-09-24 | GLNG@2004-01-02 | GLNG | -0.03545 | -32.3% | 1.1466% | 24.8% |  |
| 2020-03-23 | RRGB@2004-01-02 | RRGB | -0.03482 | 32.8% | -1.1429% | -24.8% |  |
| 2020-03-26 | ACHC@2011-11-01 | ACHC | 0.03357 | 31.0% | 1.0394% | 22.5% |  |
| 2020-03-12 | RRGB@2004-01-02 | RRGB | -0.03266 | -30.4% | 0.9937% | 21.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -72% of the gross P&L (58% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.70% against -1.10%).
- Against the market: long side -0.96% a year (Sharpe -0.21), short side -0.19% (Sharpe -0.05; positive = its names lagged the market); long share 84%. Raw: long 6.91%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | -0.49% | -0.13 | 0.29 |
| mid | -67% | 0.74% | 0.18 | 0.37 |
| high | 123% | -1.35% | -0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.428% | 38.9% | 2517 |
| CSOD@2011-03-17 |  | 0.367% | -33.4% | 2392 |
| EHTH@2006-10-13 | EHTH | -0.341% | 31.1% | 1824 |
| GLNG@2004-01-02 | GLNG | -0.326% | 29.7% | 2517 |
| CSTR@2004-01-02 |  | -0.316% | 28.8% | 1196 |
| REZI@2018-10-29 | REZI | 0.314% | -28.6% | 103 |
| ACHC@2011-11-01 | ACHC | -0.299% | 27.3% | 2266 |
| BCRX@2004-01-02 | BCRX | -0.282% | 25.7% | 987 |
| EVH@2015-06-05 | EVH | 0.280% | -25.4% | 1300 |
| CLDR@2017-04-28 |  | -0.277% | 25.2% | 883 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.03418 | 76.6% | -2.6175% | 23.9% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.03378 | -71.0% | -2.3984% | 21.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.03210 | 71.6% | 2.2974% | -20.9% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.03435 | 57.1% | -1.9625% | 17.9% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.03977 | 42.2% | -1.6791% | 15.3% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | -0.03373 | -45.7% | 1.5427% | -14.1% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03271 | -45.5% | -1.4880% | 13.6% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.03050 | 43.3% | 1.3212% | -12.0% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.07431 | 17.3% | -1.2840% | 11.7% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.05260 | 24.4% | 1.2816% | -11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.29 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **64,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
