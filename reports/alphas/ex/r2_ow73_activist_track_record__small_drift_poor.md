# r2_ow73_activist_track_record__small_drift_poor

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, drift record, poor records only.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.43 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 54% / -49% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 3.02% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 2.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.34 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.38 | 0.26 |
| residual Sharpe after momentum and reversal | 0.43 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.34 |
| rank IC x 100 | -0.23 | 0.37 |
| IC t-stat | -1.04 | 2.88 |
| P&L t-stat, gross, unsmoothed | 1.24 | 0.86 |
| Sharpe, gross, best-net half-life | 0.43 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.43 | **0.43** | 0.12 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.39 | 0.16 | -0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.00 | 0.05 | -0.03 | 0.00 | -0.03 | 0.07 | 0.01 | 0.00 | -0.01 | -0.02 | -0.04 | -0.04 | -0.01 | -0.01 | 0.01 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.38 | 2.61% | 0.63% | 5.0% |
| 2 | 0.28 | 0.36 | 2.53% | 0.56% | 4.4% |
| 5 | 0.33 | 0.42 | 3.03% | 0.52% | 4.1% |
| 10 | 0.29 | 0.37 | 2.60% | 0.49% | 3.9% |
| 20 | 0.35 | 0.43 | 3.02% | 0.47% | 3.7% |
| 40 | 0.28 | 0.36 | 2.28% | 0.44% | 3.5% |
| 60 | 0.23 | 0.32 | 1.77% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.15 | -0.13 | -0.20 | -0.25 | -0.22 | -0.26 | -0.27 | -0.29 | -0.34 | -0.34 | -0.38 | -0.38 | -0.37 | -0.38 | -0.41 | -0.39 | -0.36 | -0.39 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.39 | 0.34 | 0.17 | 0.12 | 0.39 | 0.34 |
| 2013 | -0.25 | -0.41 | -0.49 | 0.19 | 0.08 | -0.41 | -0.49 |
| 2014 | -0.75 | -0.19 | -0.29 | -0.56 | -0.68 | -0.19 | -0.29 |
| 2015 | -0.29 | 0.56 | 0.47 | 0.57 | 0.46 | 0.56 | 0.47 |
| 2016 | 0.23 | -0.04 | -0.13 | 0.09 | 0.00 | -0.04 | -0.13 |
| 2017 | -0.31 | -0.35 | -0.43 | 0.18 | 0.08 | -0.35 | -0.43 |
| 2018 | -0.22 | 0.17 | 0.07 | -0.17 | -0.29 | 0.17 | 0.07 |
| 2019 | -0.09 | 1.77 | 1.68 | 0.25 | 0.15 | 1.77 | 1.68 |
| 2020 | -0.40 | 1.40 | 1.31 | 1.74 | 1.65 | 1.40 | 1.31 |
| 2021 | 0.40 | 0.67 | 0.54 | 1.23 | 1.06 | 0.67 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.43

- Top 1% of name-days: 40% of the gross P&L (54% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.57% against 3.72%).
- Against the market: long side 1.48% a year (Sharpe 0.56), short side 2.12% (Sharpe 0.24; positive = its names lagged the market); long share 41%. Raw: long 8.46%, short -4.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.53% | 0.08 | 0.38 |
| mid | 57% | 2.10% | 0.36 | 0.33 |
| high | 29% | 1.09% | 0.62 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TEN@2004-01-02 | TEN | 1.108% | 29.8% | 2004 |
| REZI@2018-10-29 | REZI | 0.951% | 25.6% | 103 |
| FMI@2013-09-25 |  | -0.743% | -20.0% | 714 |
| CSU@2004-01-02 | CSU | 0.713% | 19.2% | 648 |
| GBX@2004-01-02 | GBX | -0.688% | -18.5% | 2340 |
| DGIT@2004-01-02 |  | -0.669% | -18.0% | 514 |
| STCK@2013-08-09 |  | -0.667% | -18.0% | 964 |
| ALSN@2012-03-15 | ALSN | -0.627% | -16.9% | 2053 |
| GMS@2016-05-26 | GMS | -0.623% | -16.8% | 1090 |
| ETH@2004-01-02 | ETD | -0.570% | -15.3% | 2340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.25487 | 26.5% | -6.7505% | -18.2% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.26219 | 22.8% | -5.9751% | -16.1% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.33236 | 14.4% | -4.7819% | -12.9% |  |
| 2012-08-10 | DGIT@2004-01-02 | DGIT | -0.26044 | -16.8% | 4.3716% | 11.8% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.11448 | -37.5% | 4.2914% | 11.6% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.21537 | -19.1% | 4.1155% | 11.1% |  |
| 2013-08-07 | DGIT@2004-01-02 | DGIT | -0.11698 | 26.3% | -3.0821% | -8.3% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.10880 | -28.2% | 3.0653% | 8.3% |  |
| 2016-04-26 | ETH@2004-01-02 | ETH | -0.27322 | 11.0% | -3.0142% | -8.1% |  |
| 2012-12-20 | GBX@2004-01-02 | GBX | -0.25343 | -11.9% | 3.0126% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 35% of the gross P&L (56% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 3.42% against 3.46%).
- Against the market: long side 2.12% a year (Sharpe 0.69), short side 1.20% (Sharpe 0.13; positive = its names lagged the market); long share 64%. Raw: long 8.25%, short -4.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.80% | 0.11 | 0.35 |
| mid | 48% | 1.67% | 0.27 | 0.31 |
| high | 29% | 0.99% | 0.63 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 1.028% | 29.7% | 103 |
| CSU@2004-01-02 | CSU | 0.755% | 21.8% | 608 |
| FMI@2013-09-25 |  | -0.755% | -21.8% | 674 |
| ELY@2004-01-02 | ELY | -0.742% | -21.5% | 2183 |
| GMS@2016-05-26 | GMS | -0.657% | -19.0% | 1073 |
| GBX@2004-01-02 | GBX | -0.562% | -16.2% | 2183 |
| ALSN@2012-03-15 | ALSN | -0.552% | -16.0% | 1956 |
| HIIQ@2013-02-08 |  | -0.552% | -15.9% | 737 |
| MX@2011-03-11 | MX | 0.462% | 13.3% | 1095 |
| SUP@2004-01-02 | SUP | 0.457% | 13.2% | 1444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.29059 | 26.5% | -7.6965% | -22.3% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.27249 | 22.8% | -6.2096% | -18.0% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.28094 | -19.1% | 5.3684% | 15.5% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | -0.33842 | 14.4% | -4.8691% | -14.1% |  |
| 2012-08-10 | DGIT@2004-01-02 | DGIT | -0.26789 | -16.8% | 4.4967% | 13.0% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | 0.06377 | -52.0% | -3.3138% | -9.6% |  |
| 2019-08-09 | ELY@2004-01-02 | ELY | -0.44521 | 7.4% | -3.2743% | -9.5% |  |
| 2018-02-22 | BLMN@2012-08-08 | BLMN | -0.40737 | 7.9% | -3.2005% | -9.3% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.18106 | 17.3% | -3.1286% | -9.1% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.11092 | -28.2% | 3.1249% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.12 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **66,187**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
