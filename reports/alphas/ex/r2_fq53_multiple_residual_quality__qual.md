# r2_fq53_multiple_residual_quality__qual

The fitted multiple alone (main fit's quality-implied ln(EV / revenue), industry intercepts included): quality as the market prices it.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 14% / 19% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.10% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | -0.00 |
| residual Sharpe after momentum and reversal | 0.03 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | -0.02 |
| rank IC x 100 | 0.26 | 0.15 |
| IC t-stat | 1.60 | 0.76 |
| P&L t-stat, gross, unsmoothed | 0.64 | -0.01 |
| Sharpe, gross, best-net half-life | 0.23 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.23 | **0.03** | 0.36 | 0.03 | 0.22 |
| unsmoothed (h0) | 0.21 | -0.02 | 0.41 | 0.05 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.38 | 0.04 | -0.04 | 0.21 | 0.41 | -0.03 | 0.48 | -0.10 | -0.43 | -0.48 | -0.51 | -0.47 | 0.48 | 0.67 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.21 | 0.09% | 0.43% | 3.4% |
| 2 | 0.04 | 0.20 | 0.16% | 0.34% | 2.7% |
| 5 | 0.06 | 0.21 | 0.20% | 0.31% | 2.5% |
| 10 | 0.07 | 0.22 | 0.24% | 0.30% | 2.4% |
| 20 | 0.07 | 0.22 | 0.25% | 0.29% | 2.3% |
| 40 | 0.07 | 0.22 | 0.24% | 0.28% | 2.3% |
| 60 | 0.07 | 0.23 | 0.26% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.23 | 0.24 | 0.25 | 0.26 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.29 | -1.58 | -1.27 | -1.63 | -1.29 | -1.58 |
| 2013 | -0.48 | -1.02 | -1.31 | -0.96 | -1.33 | -1.02 | -1.31 |
| 2014 | 0.50 | 1.70 | 1.47 | 1.31 | 1.03 | 1.70 | 1.47 |
| 2015 | 0.86 | 1.32 | 1.16 | 1.32 | 1.13 | 1.32 | 1.16 |
| 2016 | -0.82 | -1.71 | -1.86 | -1.72 | -1.89 | -1.71 | -1.86 |
| 2017 | 0.68 | 1.34 | 1.16 | 1.45 | 1.23 | 1.34 | 1.16 |
| 2018 | 0.92 | 1.78 | 1.60 | 1.48 | 1.25 | 1.78 | 1.60 |
| 2019 | 0.20 | -0.48 | -0.66 | -0.49 | -0.71 | -0.48 | -0.66 |
| 2020 | 1.27 | 1.23 | 1.12 | 1.33 | 1.20 | 1.23 | 1.12 |
| 2021 | -0.34 | -0.95 | -1.07 | -0.86 | -1.01 | -0.95 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.23

- Top 1% of name-days: 46% of the gross P&L (14% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.71% against 0.79%).
- Against the market: long side 0.90% a year (Sharpe 0.34), short side -0.10% (Sharpe -0.07; positive = its names lagged the market); long share 113%. Raw: long 8.76%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.30% | -0.19 | 0.33 |
| mid | 97% | 0.77% | 0.50 | 0.33 |
| high | 41% | 0.32% | 0.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDG@2006-03-15 | TDG | 0.090% | 11.4% | 2517 |
| ASF@2004-01-02 | NSP | -0.074% | -9.4% | 2517 |
| MED@2004-01-02 | MED | 0.064% | 8.1% | 2465 |
| IMMU@2004-01-02 |  | 0.064% | 8.1% | 906 |
| AMBA@2012-10-10 | AMBA | 0.061% | 7.7% | 2078 |
| GME@2004-01-02 | GME | -0.060% | -7.6% | 2285 |
| FLGT@2016-09-29 | FLGT | 0.058% | 7.4% | 442 |
| FTNT@2009-11-18 | FTNT | 0.057% | 7.3% | 2456 |
| SPWRA@2008-09-30 | SPWR | -0.056% | -7.0% | 2331 |
| FN@2010-06-25 | FN | -0.055% | -6.9% | 2350 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00300 | 146.0% | 0.4373% | 5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00233 | 168.1% | 0.3917% | 4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00141 | 230.9% | 0.3250% | 4.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00275 | 114.4% | 0.3143% | 4.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00422 | 68.6% | -0.2895% | -3.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00283 | -92.8% | 0.2621% | 3.3% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00137 | 170.8% | 0.2340% | 3.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00185 | 98.0% | 0.1813% | 2.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00287 | 59.9% | -0.1720% | -2.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00314 | -54.0% | 0.1695% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.66% against 0.77%).
- Against the market: long side 0.91% a year (Sharpe 0.33), short side -0.15% (Sharpe -0.09; positive = its names lagged the market); long share 120%. Raw: long 8.80%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -52% | -0.40% | -0.24 | 0.33 |
| mid | 99% | 0.77% | 0.47 | 0.33 |
| high | 53% | 0.41% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDG@2006-03-15 | TDG | 0.085% | 11.0% | 2517 |
| ASF@2004-01-02 | NSP | -0.074% | -9.6% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.066% | 8.5% | 442 |
| MED@2004-01-02 | MED | 0.061% | 8.0% | 2465 |
| IMMU@2004-01-02 |  | 0.057% | 7.4% | 781 |
| AMBA@2012-10-10 | AMBA | 0.056% | 7.2% | 2078 |
| FTNT@2009-11-18 | FTNT | 0.055% | 7.1% | 2456 |
| FN@2010-06-25 | FN | -0.054% | -7.0% | 2350 |
| PANW@2012-07-20 | PANW | 0.052% | 6.7% | 2081 |
| SPWRA@2008-09-30 | SPWR | -0.051% | -6.6% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00303 | 146.0% | 0.4431% | 5.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00259 | 168.1% | 0.4358% | 5.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00278 | 114.4% | 0.3174% | 4.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00297 | -92.8% | 0.2753% | 3.6% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2669% | 3.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00320 | 68.6% | -0.2194% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00126 | 170.8% | 0.2147% | 2.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00115 | 172.2% | -0.1989% | -2.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00362 | -54.0% | 0.1956% | 2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00184 | 98.0% | 0.1799% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.28 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **67,867**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
