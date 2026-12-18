# r2_fs78_opinc_reclass_shift__mrise

The main score only for event firms whose operating margin rose.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.36 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.39 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 54% / -136% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.94% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.37 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.28 | 0.37 |
| residual Sharpe after momentum and reversal | 0.36 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.34 |
| rank IC x 100 | 0.34 | 0.37 |
| IC t-stat | 1.47 | 1.75 |
| P&L t-stat, gross, unsmoothed | 0.94 | 1.22 |
| Sharpe, gross, best-net half-life | 0.42 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.42 | **0.36** | 0.11 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.22 | 0.11 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | 0.09 | -0.05 | -0.05 | 0.03 | 0.13 | -0.00 | 0.08 | -0.00 | -0.06 | -0.12 | -0.10 | -0.07 | 0.18 | 0.06 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.28 | 0.32% | 0.48% | 3.8% |
| 2 | 0.10 | 0.26 | 0.34% | 0.38% | 3.0% |
| 5 | 0.12 | 0.28 | 0.43% | 0.35% | 2.8% |
| 10 | 0.15 | 0.30 | 0.53% | 0.34% | 2.7% |
| 20 | 0.27 | 0.42 | 0.94% | 0.32% | 2.6% |
| 40 | 0.19 | 0.34 | 0.63% | 0.31% | 2.4% |
| 60 | 0.22 | 0.37 | 0.74% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.37 | 0.33 | 0.31 | 0.29 | 0.32 | 0.32 | 0.32 | 0.28 | 0.32 | 0.32 | 0.35 | 0.33 | 0.33 | 0.38 | 0.40 | 0.40 | 0.45 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.79 | 0.18 | -0.08 | -0.04 | -0.34 | 0.18 | -0.08 |
| 2014 | 0.79 | 0.94 | 0.76 | 1.02 | 0.78 | 0.94 | 0.76 |
| 2015 | 1.40 | 0.64 | 0.46 | 0.47 | 0.23 | 0.64 | 0.46 |
| 2016 | -0.33 | 1.06 | 0.91 | 0.91 | 0.72 | 1.06 | 0.91 |
| 2017 | -0.20 | 2.44 | 2.25 | 1.80 | 1.54 | 2.44 | 2.25 |
| 2018 | -0.15 | -0.39 | -0.60 | -1.20 | -1.48 | -0.39 | -0.60 |
| 2019 | 2.27 | 0.72 | 0.54 | -0.10 | -0.38 | 0.72 | 0.54 |
| 2020 | 0.17 | 0.24 | 0.11 | -0.20 | -0.33 | 0.24 | 0.11 |
| 2021 | -1.16 | -1.08 | -1.20 | -0.10 | -0.26 | -1.08 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.42

- Top 1% of name-days: -80% of the gross P&L (54% of the absolute contributions); top 10 names: -136%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.34% against 1.46%).
- Against the market: long side 0.76% a year (Sharpe 0.32), short side 0.72% (Sharpe 0.24; positive = its names lagged the market); long share 51%. Raw: long 7.92%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 1.42% | 0.57 | 0.25 |
| mid | 27% | 0.40% | 0.13 | 0.27 |
| high | -24% | -0.36% | -0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.617% | -42.2% | 2020 |
| PANL@2004-01-02 | OLED | 0.378% | 25.8% | 2020 |
| REGI@2012-01-19 | REGI | -0.361% | -24.7% | 1891 |
| LEN@2004-01-02 | LEN | -0.314% | -21.4% | 2020 |
| AVLR@2018-06-15 | AVLR | -0.311% | -21.2% | 467 |
| TLRY@2018-07-19 | TLRY | -0.294% | -20.1% | 445 |
| DGI@2009-05-14 |  | 0.292% | 20.0% | 1179 |
| BCEI@2011-12-15 |  | -0.263% | -18.0% | 1324 |
| MU@2004-01-02 | MU | -0.260% | -17.8% | 2020 |
| LMT@2004-01-02 | LMT | -0.242% | -16.6% | 2020 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03455 | 37.0% | 1.2793% | 8.8% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.03839 | 27.5% | 1.0562% | 7.2% |  |
| 2015-07-01 | WPO@2004-01-02 | GHC | -0.02486 | -35.5% | 0.8821% | 6.0% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.04463 | 19.7% | -0.8812% | -6.0% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.02360 | -35.6% | 0.8406% | 5.8% |  |
| 2020-11-09 | BCEI@2011-12-15 | BCEI | -0.03509 | 22.6% | -0.7921% | -5.4% |  |
| 2020-03-09 | NGVT@2016-05-16 | NGVT | -0.03937 | -19.6% | 0.7725% | 5.3% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01645 | 46.8% | -0.7702% | -5.3% |  |
| 2017-05-05 | PANL@2004-01-02 | OLED | 0.03214 | 23.9% | 0.7672% | 5.3% |  |
| 2016-02-12 | ELLI@2011-04-15 | ELLI | 0.04094 | 18.5% | 0.7588% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -92% of the gross P&L (55% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.90% against 0.98%).
- Against the market: long side 0.75% a year (Sharpe 0.31), short side 0.24% (Sharpe 0.08; positive = its names lagged the market); long share 76%. Raw: long 7.76%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | 1.45% | 0.56 | 0.24 |
| mid | -31% | -0.31% | -0.10 | 0.25 |
| high | -16% | -0.16% | -0.08 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DAR@2004-01-02 | DAR | -0.584% | -59.4% | 1863 |
| DGI@2009-05-14 |  | 0.364% | 37.0% | 1179 |
| PANL@2004-01-02 | OLED | 0.305% | 31.0% | 1863 |
| AVLR@2018-06-15 | AVLR | -0.298% | -30.3% | 350 |
| MU@2004-01-02 | MU | -0.280% | -28.5% | 1863 |
| REGI@2012-01-19 | REGI | -0.254% | -25.8% | 1734 |
| BCEI@2011-12-15 |  | -0.253% | -25.8% | 1188 |
| NGVT@2016-05-16 | NGVT | -0.252% | -25.6% | 813 |
| AQUA@2017-11-02 | AQUA | 0.244% | 24.8% | 432 |
| LMT@2004-01-02 | LMT | -0.230% | -23.4% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03594 | 46.8% | -1.6829% | -17.1% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03386 | 37.0% | 1.2537% | 12.8% |  |
| 2020-11-09 | BCEI@2011-12-15 | BCEI | -0.04570 | 22.6% | -1.0316% | -10.5% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.03626 | 27.5% | 0.9976% | 10.2% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.03639 | -26.6% | 0.9677% | 9.9% |  |
| 2017-11-02 | KEM@2010-06-22 | KEM | -0.02619 | -35.6% | 0.9328% | 9.5% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.04463 | 19.7% | -0.8812% | -9.0% |  |
| 2015-07-01 | WPO@2004-01-02 | GHC | -0.02473 | -35.5% | 0.8775% | 8.9% |  |
| 2020-11-09 | DRQ@2004-01-02 | DRQ | -0.04737 | 18.0% | -0.8511% | -8.7% |  |
| 2016-02-12 | ELLI@2011-04-15 | ELLI | 0.04518 | 18.5% | 0.8375% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.37 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **39,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
