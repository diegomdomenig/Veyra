# r2_fq90_profit_threshold_cross__n4_dn

Down-events only, streak 4.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.18 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3271% / 32% / 639% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0082 / -2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.02 | -0.02 |
| residual Sharpe after momentum and reversal | -0.18 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.01 |
| rank IC x 100 | -0.49 | -0.00 |
| IC t-stat | -2.57 | -0.02 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.05 |
| Sharpe, gross, best-net half-life | 0.03 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.20 |
| best-net half-life | 5 | 2 |
| style R² | 0.24 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.03 | **-0.18** | 0.30 | 0.01 | 0.23 |
| unsmoothed (h0) | 0.02 | -0.19 | 0.30 | 0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.10 | -0.03 | 0.01 | 0.00 | 0.42 | -0.03 | 0.20 | 0.09 | -0.19 | -0.29 | -0.08 | -0.20 | 0.20 | 0.24 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.02 | -0.78% | 0.60% | 4.8% |
| 2 | -0.22 | 0.03 | -0.62% | 0.47% | 3.7% |
| 5 | -0.21 | 0.03 | -0.60% | 0.43% | 3.4% |
| 10 | -0.26 | -0.03 | -0.75% | 0.40% | 3.2% |
| 20 | -0.26 | -0.04 | -0.73% | 0.38% | 3.0% |
| 40 | -0.31 | -0.09 | -0.81% | 0.34% | 2.7% |
| 60 | -0.30 | -0.07 | -0.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.49 | -0.52 | -0.52 | -0.53 | -0.54 | -0.55 | -0.56 | -0.56 | -0.58 | -0.56 | -0.57 | -0.54 | -0.57 | -0.54 | -0.57 | -0.57 | -0.59 | -0.60 | -0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.21 | 1.24 | 0.99 | 1.12 | 0.82 | 1.27 | 1.03 |
| 2013 | -0.23 | -1.21 | -1.54 | -0.92 | -1.31 | -1.15 | -1.47 |
| 2014 | -1.25 | -1.08 | -1.38 | -0.98 | -1.33 | -1.09 | -1.37 |
| 2015 | -1.17 | 0.07 | -0.15 | 0.14 | -0.12 | 0.14 | -0.07 |
| 2016 | -0.21 | -1.85 | -2.08 | -1.95 | -2.22 | -1.76 | -1.97 |
| 2017 | -0.26 | 0.25 | -0.02 | 0.22 | -0.10 | 0.09 | -0.17 |
| 2018 | 0.41 | 0.23 | -0.07 | 0.47 | 0.10 | -0.01 | -0.28 |
| 2019 | -0.54 | 0.65 | 0.38 | 0.41 | 0.07 | 0.57 | 0.31 |
| 2020 | -0.33 | 0.09 | -0.11 | 0.14 | -0.09 | 0.07 | -0.12 |
| 2021 | 0.04 | 1.95 | 1.66 | 1.70 | 1.32 | 2.08 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.03

- Top 1% of name-days: -3271% of the gross P&L (32% of the absolute contributions); top 10 names: 639%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.10%).
- Against the market: long side -0.52% a year (Sharpe -0.23), short side 0.61% (Sharpe 0.16; positive = its names lagged the market); long share -531%. Raw: long 7.12%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.03% | 0.01 | 0.38 |
| mid | 68% | 0.07% | 0.04 | 0.32 |
| high | 5% | 0.01% | 0.00 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | 0.153% | 153.8% | 26 |
| UNT@2004-01-02 | UNT | 0.122% | 122.4% | 1929 |
| DVN@2004-01-02 | DVN | 0.094% | 93.9% | 2467 |
| ANR@2005-02-15 | ANR | 0.093% | 93.5% | 564 |
| CRC@2014-12-01 | CRC | 0.093% | 93.1% | 943 |
| EDMC@2009-10-02 | EDMC | 0.091% | 91.1% | 147 |
| VIRT@2015-04-16 | VIRT | -0.087% | -86.8% | 1169 |
| CVI@2007-10-23 | CVI | -0.084% | -84.4% | 2467 |
| NVCR@2015-10-02 | NVCR | 0.082% | 82.5% | 1063 |
| WFR@2004-01-02 | SUNE | 0.080% | 79.8% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00818 | -87.3% | 0.7148% | 71.7% | yes |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | -0.02257 | -31.5% | 0.7104% | 71.2% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.02502 | -27.5% | 0.6874% | 68.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00558 | 114.4% | -0.6386% | -64.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01157 | -44.4% | 0.5131% | 51.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00581 | 83.0% | -0.4823% | -48.4% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00925 | 50.8% | -0.4698% | -47.1% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00920 | -49.7% | 0.4567% | 45.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00529 | 84.2% | -0.4451% | -44.6% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00718 | 61.5% | -0.4414% | -44.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -4947% of the gross P&L (32% of the absolute contributions); top 10 names: 792%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.07%).
- Against the market: long side -0.51% a year (Sharpe -0.23), short side 0.58% (Sharpe 0.15; positive = its names lagged the market); long share -823%. Raw: long 6.95%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 0.07% | 0.04 | 0.38 |
| mid | 114% | 0.07% | 0.04 | 0.32 |
| high | -124% | -0.08% | -0.06 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | 0.182% | 279.7% | 22 |
| UNT@2004-01-02 | UNT | 0.119% | 183.4% | 1929 |
| DVN@2004-01-02 | DVN | 0.104% | 160.0% | 2459 |
| ANR@2005-02-15 | ANR | 0.097% | 148.9% | 564 |
| EDMC@2009-10-02 | EDMC | 0.092% | 141.7% | 147 |
| CRC@2014-12-01 | CRC | 0.090% | 139.0% | 943 |
| VIRT@2015-04-16 | VIRT | -0.087% | -133.5% | 1161 |
| CVI@2007-10-23 | CVI | -0.084% | -128.4% | 2459 |
| BCEI@2011-12-15 |  | 0.080% | 123.4% | 1536 |
| MRVL@2004-01-02 | MRVL | -0.080% | -122.4% | 2459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-16 | DFNS@2020-03-23 | IRNT | -0.02247 | -31.5% | 0.7072% | 108.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00808 | -87.3% | 0.7060% | 108.6% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00535 | 114.4% | -0.6115% | -94.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01194 | -44.4% | 0.5297% | 81.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00572 | 83.0% | -0.4742% | -73.0% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.00922 | 50.8% | -0.4682% | -72.0% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.00940 | -49.7% | 0.4665% | 71.8% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00744 | 61.5% | -0.4572% | -70.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00526 | 84.2% | -0.4430% | -68.2% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00731 | 55.9% | -0.4087% | -62.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.41 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **91,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
