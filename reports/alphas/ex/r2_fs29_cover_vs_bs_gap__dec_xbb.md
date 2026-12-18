# r2_fs29_cover_vs_bs_gap__dec_xbb

Decrease leg among filers whose same quarter shows no cash buyback (untagged or under 0.05% of market cap): falling counts no flow statement has shown; 1 / 0 for those filers.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.10 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.02 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 916% / 33% / 577% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.16 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0050 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.21 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.58 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 9.4% |
| cost-model cost a year | 6.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.12 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.06 | -0.02 |
| residual Sharpe after momentum and reversal | 0.10 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.11 |
| rank IC x 100 | -0.40 | -0.25 |
| IC t-stat | -2.16 | -1.44 |
| P&L t-stat, gross, unsmoothed | 0.21 | -0.05 |
| Sharpe, gross, best-net half-life | 0.11 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.18 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.11 | **0.10** | -0.07 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.04 | -0.07 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.06 | 0.05 | -0.04 | 0.07 | -0.09 | -0.00 | -0.09 | 0.02 | 0.03 | 0.04 | 0.11 | 0.07 | -0.03 | 0.03 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.06 | -2.42% | 2.50% | 19.9% |
| 2 | -0.40 | 0.08 | -1.96% | 2.12% | 16.8% |
| 5 | -0.43 | 0.02 | -1.96% | 1.80% | 14.3% |
| 10 | -0.25 | 0.11 | -1.01% | 1.19% | 9.4% |
| 20 | -0.27 | -0.02 | -0.99% | 0.66% | 5.2% |
| 40 | -0.34 | -0.10 | -1.09% | 0.52% | 4.1% |
| 60 | -0.55 | -0.31 | -1.62% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.50 | -0.49 | -0.47 | -0.47 | -0.54 | -0.41 | -0.34 | -0.15 | -0.12 | -0.26 | -0.29 | -0.32 | -0.40 | -0.42 | -0.48 | -0.51 | -0.50 | -0.40 | -0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.00 | -0.22 | -0.62 | -0.16 | -0.65 | -0.22 | -0.62 |
| 2013 | -0.52 | -0.33 | -0.79 | -0.49 | -1.17 | -0.33 | -0.79 |
| 2014 | -0.84 | -2.06 | -2.55 | -1.93 | -2.65 | -2.06 | -2.55 |
| 2015 | 0.25 | -0.20 | -0.55 | 0.40 | -0.06 | -0.20 | -0.55 |
| 2016 | 0.23 | 1.27 | 0.87 | 1.19 | 0.48 | 1.27 | 0.87 |
| 2017 | -0.60 | -0.20 | -0.56 | -0.71 | -1.26 | -0.20 | -0.56 |
| 2018 | 0.01 | 0.62 | 0.33 | 1.30 | 0.81 | 0.62 | 0.33 |
| 2019 | -0.40 | -0.28 | -0.70 | -0.88 | -1.53 | -0.28 | -0.70 |
| 2020 | -0.07 | 0.27 | 0.02 | 0.12 | -0.25 | 0.27 | 0.02 |
| 2021 | -1.03 | 1.30 | 0.92 | 0.74 | 0.27 | 1.30 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.11

- Top 1% of name-days: 916% of the gross P&L (33% of the absolute contributions); top 10 names: 577%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.07% against 0.43%).
- Against the market: long side 0.79% a year (Sharpe 0.19), short side -0.38% (Sharpe -0.17; positive = its names lagged the market); long share 193%. Raw: long 8.65%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -311% | -1.35% | -0.46 | 0.41 |
| mid | 315% | 1.37% | 0.48 | 0.35 |
| high | 96% | 0.42% | 0.20 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PANL@2004-01-02 | OLED | 0.418% | 96.3% | 1624 |
| TRGP@2010-12-07 | TRGP | 0.402% | 92.7% | 2229 |
| SGMS@2004-01-02 | SGMS | 0.400% | 92.1% | 1262 |
| MOH@2004-01-02 | MOH | 0.354% | 81.5% | 1812 |
| TTWO@2004-01-02 | TTWO | 0.296% | 68.2% | 1912 |
| GTT@2013-06-17 | GTT | -0.283% | -65.2% | 746 |
| USNA@2004-01-02 | USNA | 0.282% | 65.0% | 955 |
| URBN@2004-01-02 | URBN | 0.228% | 52.6% | 1143 |
| ESIO@2004-01-02 |  | 0.220% | 50.7% | 757 |
| AGYS@2004-01-02 | AGYS | 0.186% | 42.8% | 385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.03231 | 91.1% | 2.9430% | 67.9% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.06616 | 39.3% | 2.6019% | 60.1% |  |
| 2015-10-30 | FLDM@2011-02-10 | FLDM | 0.04096 | 46.5% | 1.9039% | 43.9% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | 0.02744 | -46.3% | -1.2718% | -29.4% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.06057 | 20.4% | 1.2364% | 28.5% |  |
| 2017-11-08 | SYNA@2004-01-02 | SYNA | 0.06346 | 18.6% | 1.1792% | 27.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.01962 | 58.3% | 1.1431% | 26.4% |  |
| 2020-02-06 | GLUU@2007-03-22 | GLUU | 0.04426 | 25.6% | 1.1321% | 26.1% |  |
| 2020-11-09 | TRGP@2010-12-07 | TRGP | 0.07212 | 15.5% | 1.1148% | 25.7% |  |
| 2018-02-20 | UBNT@2011-10-14 | UBNT | 0.04314 | -25.3% | -1.0931% | -25.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 887% of the gross P&L (36% of the absolute contributions); top 10 names: 748%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.02% against 0.33%).
- Against the market: long side 1.55% a year (Sharpe 0.30), short side -1.23% (Sharpe -0.38; positive = its names lagged the market); long share 490%. Raw: long 9.30%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -728% | -2.39% | -0.65 | 0.41 |
| mid | 601% | 1.97% | 0.52 | 0.34 |
| high | 227% | 0.74% | 0.27 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.685% | 208.6% | 917 |
| GME@2004-01-02 | GME | 0.420% | 127.8% | 506 |
| MOH@2004-01-02 | MOH | 0.408% | 124.2% | 1301 |
| CEVA@2004-01-02 | CEVA | -0.404% | -123.2% | 658 |
| OVTI@2004-01-02 |  | 0.379% | 115.5% | 690 |
| BZH@2004-01-02 | BZH | -0.370% | -112.6% | 1307 |
| TRGP@2010-12-07 | TRGP | 0.361% | 109.9% | 1572 |
| ZUMZ@2005-05-06 | ZUMZ | 0.341% | 104.0% | 1219 |
| TOL@2004-01-02 | TOL | 0.324% | 98.7% | 39 |
| SAIC@2013-09-30 | SAIC | 0.311% | 94.8% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.16713 | -22.3% | -3.7230% | -113.6% |  |
| 2018-08-02 | ESIO@2004-01-02 | ESIO | 0.14497 | 20.4% | 2.9563% | 90.2% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.07289 | 39.3% | 2.8665% | 87.4% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.04837 | 57.2% | 2.7668% | 84.4% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.08796 | -30.2% | 2.6554% | 81.0% |  |
| 2015-10-15 | BOFI@2005-03-15 | BOFI | -0.12634 | 19.4% | -2.4508% | -74.8% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.26085 | 7.5% | 1.9518% | 59.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01415 | 134.8% | 1.9084% | 58.2% |  |
| 2018-10-15 | PLAB@2004-01-02 | PLAB | 0.28609 | 6.3% | 1.8017% | 55.0% |  |
| 2012-02-01 | OVTI@2004-01-02 | OVTI | 0.15968 | 10.2% | 1.6316% | 49.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.42 | -0.83 |

## Trials

Trials in this window, every evaluation counted: **12,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
