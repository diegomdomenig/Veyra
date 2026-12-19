# r2_an78_sr_defended_drop__sign

As main with x = sign(F - D) (direction of the verdict only).

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 24% / -1508% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.30 | -0.17 |
| residual Sharpe after momentum and reversal | -0.18 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.09 |
| rank IC x 100 | 0.01 | -0.00 |
| IC t-stat | 0.30 | -0.05 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.54 |
| Sharpe, gross, best-net half-life | -0.01 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.01 | **-0.18** | 0.25 | -0.02 | 0.22 |
| unsmoothed (h0) | -0.30 | -0.32 | 0.21 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.20 | -0.02 | 0.03 | 0.05 | 0.45 | 0.02 | 0.21 | 0.03 | -0.22 | -0.22 | -0.26 | -0.23 | 0.17 | 0.25 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.30 | -6.39% | 4.03% | 32.0% |
| 2 | -0.56 | -0.14 | -3.52% | 2.35% | 18.7% |
| 5 | -0.57 | -0.22 | -3.02% | 1.61% | 12.7% |
| 10 | -0.66 | -0.34 | -2.76% | 1.11% | 8.8% |
| 20 | -0.62 | -0.31 | -2.02% | 0.74% | 5.9% |
| 40 | -0.41 | -0.12 | -1.10% | 0.52% | 4.2% |
| 60 | -0.29 | -0.01 | -0.72% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.00 | 0.02 | 0.01 | 0.05 | 0.02 | 0.02 | -0.01 | 0.00 | -0.01 | -0.02 | -0.01 | -0.03 | -0.02 | -0.04 | -0.02 | -0.07 | -0.04 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -1.49 | -1.81 | 0.17 | -0.48 | -1.49 | -1.81 |
| 2013 | 0.17 | 0.01 | -0.39 | -0.46 | -1.45 | 0.01 | -0.39 |
| 2014 | 0.07 | 1.37 | 1.08 | 0.72 | 0.27 | 1.37 | 1.08 |
| 2015 | 0.02 | -0.37 | -0.63 | -1.67 | -2.22 | -0.37 | -0.63 |
| 2016 | -0.29 | -0.46 | -0.77 | -0.90 | -1.63 | -0.46 | -0.77 |
| 2017 | -0.15 | 0.61 | 0.33 | -1.65 | -2.26 | 0.61 | 0.33 |
| 2018 | -0.23 | 0.61 | 0.31 | -0.84 | -1.55 | 0.61 | 0.31 |
| 2019 | 0.17 | -0.20 | -0.47 | -0.03 | -0.79 | -0.20 | -0.47 |
| 2020 | 0.20 | -0.35 | -0.59 | -0.13 | -0.65 | -0.35 | -0.59 |
| 2021 | 0.09 | 0.18 | -0.08 | 1.12 | 0.60 | 0.18 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.01

- Top 1% of name-days: -102% of the gross P&L (24% of the absolute contributions); top 10 names: -1508%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.08% against -0.02%).
- Against the market: long side 0.32% a year (Sharpe 0.16), short side -0.35% (Sharpe -0.18; positive = its names lagged the market); long share -890%. Raw: long 8.19%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 282% | -0.07% | -0.06 | 0.22 |
| mid | -375% | 0.09% | 0.06 | 0.33 |
| high | 193% | -0.05% | -0.03 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.172% | -716.8% | 270 |
| PBYI@2012-10-19 | PBYI | -0.166% | 690.0% | 1845 |
| TSLA@2010-06-29 | TSLA | 0.113% | -470.5% | 2505 |
| CLVS@2011-11-16 | CLVS | 0.090% | -375.6% | 1678 |
| ENDP@2004-01-02 | ENDP | -0.089% | 370.1% | 1865 |
| SAGE@2014-07-18 | SAGE | 0.086% | -357.5% | 1081 |
| ITCI@2014-01-31 | ITCI | 0.080% | -334.4% | 1174 |
| ETSY@2015-04-16 | ETSY | 0.078% | -323.3% | 1296 |
| PTCT@2013-06-20 | PTCT | -0.078% | 323.1% | 1473 |
| VNCE@2013-11-22 | VNCE | 0.075% | -313.1% | 133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00388 | 295.4% | -1.1469% | 477.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01000 | -92.8% | 0.9271% | -385.8% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00384 | 193.5% | 0.7439% | -309.5% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01195 | 49.0% | 0.5849% | -243.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00981 | -55.0% | 0.5393% | -224.4% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01039 | 51.2% | -0.5327% | 221.7% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01016 | -51.9% | 0.5268% | -219.2% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01001 | 52.5% | 0.5257% | -218.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00708 | 67.6% | 0.4785% | -199.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00536 | -87.3% | -0.4680% | 194.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 34% of the gross P&L (16% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -2.33% against -2.11%).
- Against the market: long side -0.38% a year (Sharpe -0.07), short side -1.72% (Sharpe -0.29; positive = its names lagged the market); long share 18%. Raw: long 7.01%, short -9.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.76% | -0.19 | 0.21 |
| mid | 67% | -1.41% | -0.33 | 0.32 |
| high | -3% | 0.06% | 0.01 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FXCM@2010-12-02 | FXCM | -0.530% | 25.1% | 25 |
| EB@2018-09-20 | EB | 0.506% | -23.9% | 40 |
| SOLR@2008-07-24 | GTAT | 0.490% | -23.2% | 44 |
| ICPT@2012-10-11 | ICPT | -0.350% | 16.6% | 211 |
| VRX@2004-01-02 | BHC | -0.342% | 16.2% | 182 |
| MMR@2004-01-02 | MMR | 0.294% | -13.9% | 37 |
| MRVL@2004-01-02 | MRVL | 0.265% | -12.5% | 227 |
| PCTY@2014-03-19 | PCTY | -0.263% | 12.4% | 63 |
| MDV@2006-03-15 | MDVN | 0.263% | -12.4% | 84 |
| ACIA@2016-05-13 | ACIA | 0.254% | -12.0% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.07150 | -92.8% | 6.6325% | -31.4% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.08915 | 45.6% | -4.0673% | 19.3% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.38625 | 9.5% | 3.6878% | -17.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.03604 | 87.0% | 3.1351% | -14.9% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.05969 | 51.2% | -3.0593% | 14.5% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.14300 | -21.0% | -2.9975% | 14.2% |  |
| 2015-09-30 | HZNP@2011-07-28 | HZNP | 0.15722 | 17.9% | 2.8152% | -13.3% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.08266 | 33.0% | -2.7316% | 12.9% |  |
| 2021-04-16 | THLD@2005-02-04 | MTEM | 0.33774 | -6.8% | -2.2878% | 10.8% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.06620 | 31.5% | 2.0820% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **93,949**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
