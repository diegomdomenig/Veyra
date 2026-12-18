# r2_pm33_hi52_recency__w756

Recency of the 756-session closing high, as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0073 / 4.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.78% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.52 | 0.19 |
| residual Sharpe after momentum and reversal | 0.40 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.31 |
| rank IC x 100 | 0.75 | 1.02 |
| IC t-stat | 4.71 | 4.63 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.59 |
| Sharpe, gross, best-net half-life | 0.55 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.83 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.40** | 0.51 | 0.01 | 0.68 |
| unsmoothed (h0) | 0.52 | 0.35 | 0.53 | 0.02 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.09 | 0.16 | 0.04 | -0.04 | -0.01 | 0.80 | -0.02 | 0.66 | 0.08 | -0.38 | -0.40 | -0.31 | -0.34 | 0.32 | 0.83 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.52 | 0.47% | 0.69% | 5.5% |
| 2 | 0.27 | 0.53 | 0.74% | 0.45% | 3.6% |
| 5 | 0.32 | 0.54 | 0.87% | 0.38% | 3.0% |
| 10 | 0.33 | 0.54 | 0.91% | 0.33% | 2.6% |
| 20 | 0.32 | 0.52 | 0.89% | 0.30% | 2.4% |
| 40 | 0.33 | 0.53 | 0.94% | 0.29% | 2.3% |
| 60 | 0.36 | 0.55 | 1.01% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.74 | 0.74 | 0.76 | 0.77 | 0.77 | 0.78 | 0.79 | 0.79 | 0.78 | 0.78 | 0.78 | 0.79 | 0.78 | 0.79 | 0.79 | 0.79 | 0.78 | 0.78 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.67 | 0.43 | 0.34 | -0.03 | 0.67 | 0.43 |
| 2013 | 0.48 | 0.09 | -0.20 | 0.54 | -0.24 | 0.09 | -0.20 |
| 2014 | 0.38 | -0.12 | -0.40 | 0.03 | -0.56 | -0.12 | -0.40 |
| 2015 | 1.67 | 1.81 | 1.63 | 1.63 | 1.33 | 1.81 | 1.63 |
| 2016 | -0.11 | -1.30 | -1.49 | -1.25 | -1.56 | -1.30 | -1.49 |
| 2017 | 1.04 | 1.67 | 1.45 | 1.43 | 0.98 | 1.67 | 1.45 |
| 2018 | 0.88 | 0.37 | 0.18 | 0.65 | 0.30 | 0.37 | 0.18 |
| 2019 | 0.64 | 0.07 | -0.11 | -0.15 | -0.41 | 0.07 | -0.11 |
| 2020 | 1.02 | 1.39 | 1.24 | 1.03 | 0.82 | 1.39 | 1.24 |
| 2021 | 1.02 | 0.36 | 0.21 | 0.62 | 0.27 | 0.36 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.55% against 1.54%).
- Against the market: long side 0.74% a year (Sharpe 0.47), short side 0.78% (Sharpe 0.54; positive = its names lagged the market); long share 49%. Raw: long 8.61%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.43% | 0.47 | 0.35 |
| mid | 48% | 0.74% | 0.53 | 0.34 |
| high | 24% | 0.37% | 0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.039% | 2.5% | 695 |
| TREE@2008-08-21 | TREE | 0.038% | 2.5% | 1742 |
| IMMU@2004-01-02 |  | 0.035% | 2.3% | 926 |
| ITMN@2004-01-02 |  | -0.034% | -2.2% | 691 |
| STRP@2013-08-01 |  | 0.033% | 2.2% | 543 |
| ERI@2014-09-22 | CZR | 0.033% | 2.1% | 1177 |
| ENPH@2012-03-30 | ENPH | 0.032% | 2.1% | 989 |
| FATE@2013-10-01 | FATE | 0.031% | 2.0% | 775 |
| SDRL@2010-04-15 | SDRL | 0.030% | 2.0% | 974 |
| GME@2004-01-02 | GME | -0.029% | -1.9% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00143 | 170.8% | -0.2443% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00116 | 199.7% | 0.2321% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00156 | 140.1% | 0.2179% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1878% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1401% | -0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00153 | 87.3% | 0.1334% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00087 | 146.0% | 0.1271% | 0.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00176 | 70.5% | 0.1239% | 0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00122 | 101.1% | 0.1232% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00063 | 193.5% | -0.1220% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.40% against 1.41%).
- Against the market: long side 0.75% a year (Sharpe 0.43), short side 0.65% (Sharpe 0.50; positive = its names lagged the market); long share 53%. Raw: long 8.63%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.48% | 0.54 | 0.34 |
| mid | 46% | 0.65% | 0.50 | 0.34 |
| high | 20% | 0.29% | 0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.040% | 2.9% | 695 |
| IMMU@2004-01-02 |  | 0.033% | 2.3% | 926 |
| TREE@2008-08-21 | TREE | 0.032% | 2.3% | 1742 |
| FLGT@2016-09-29 | FLGT | 0.029% | 2.0% | 442 |
| FATE@2013-10-01 | FATE | 0.028% | 2.0% | 775 |
| SDRL@2010-04-15 | SDRL | 0.027% | 1.9% | 974 |
| STRP@2013-08-01 |  | 0.026% | 1.8% | 543 |
| AEGR@2010-10-22 | AEGR | 0.025% | 1.8% | 757 |
| ENPH@2012-03-30 | ENPH | 0.025% | 1.8% | 989 |
| CRC@2014-12-01 | CRC | -0.025% | -1.8% | 732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2200% | -1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2125% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00127 | 140.1% | 0.1776% | 1.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00196 | 70.5% | 0.1384% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1311% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00128 | 98.0% | 0.1257% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00081 | 145.0% | 0.1167% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00078 | 146.0% | 0.1143% | 0.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00130 | 87.3% | 0.1133% | 0.8% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00146 | 70.0% | 0.1024% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.68 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **28,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
