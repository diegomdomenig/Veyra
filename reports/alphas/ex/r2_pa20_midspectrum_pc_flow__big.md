# r2_pa20_midspectrum_pc_flow__big

PA20 using only factors whose 2-session move exceeds 1.5 sd (catalogue variant).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 20% / 23% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 7.4% |
| cost-model cost a year | 3.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.11 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.56 | -0.37 |
| residual Sharpe after momentum and reversal | 0.28 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.11 |
| rank IC x 100 | -0.17 | -0.15 |
| IC t-stat | -1.33 | -1.08 |
| P&L t-stat, gross, unsmoothed | -1.59 | -1.13 |
| Sharpe, gross, best-net half-life | 0.20 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.28** | 0.08 | -0.09 | 0.07 |
| unsmoothed (h0) | -0.56 | -0.32 | -0.01 | -0.07 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | 0.07 | 0.04 | -0.03 | -0.05 | 0.18 | 0.18 | 0.06 | 0.11 | -0.06 | -0.15 | -0.04 | -0.11 | 0.03 | 0.09 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.16 | -0.56 | -5.99% | 5.43% | 43.1% |
| 2 | -2.87 | -0.13 | -3.78% | 3.46% | 27.4% |
| 5 | -1.96 | -0.10 | -2.82% | 2.47% | 19.6% |
| 10 | -1.36 | -0.17 | -2.14% | 1.62% | 12.9% |
| 20 | -0.84 | 0.02 | -1.41% | 1.20% | 9.5% |
| 40 | -0.59 | 0.11 | -1.05% | 1.00% | 8.0% |
| 60 | -0.43 | 0.20 | -0.81% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.13 | -0.01 | 0.17 | 0.02 | 0.14 | 0.00 | 0.13 | 0.06 | 0.01 | -0.04 | -0.03 | 0.10 | 0.06 | -0.03 | 0.10 | 0.05 | 0.08 | -0.04 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.13 | -0.56 | 1.38 | -4.83 | 0.13 | -0.56 |
| 2013 | -0.16 | 1.30 | 0.48 | -0.55 | -7.90 | 1.30 | 0.48 |
| 2014 | 0.41 | 1.30 | 0.68 | 0.34 | -6.56 | 1.30 | 0.68 |
| 2015 | -0.43 | 0.30 | -0.35 | 0.11 | -6.65 | 0.30 | -0.35 |
| 2016 | -0.04 | -0.39 | -1.13 | 0.44 | -5.78 | -0.39 | -1.13 |
| 2017 | 0.34 | 1.76 | 1.09 | 1.53 | -5.86 | 1.76 | 1.09 |
| 2018 | -0.90 | -0.45 | -1.04 | -2.62 | -8.35 | -0.45 | -1.04 |
| 2019 | -0.10 | -0.07 | -0.64 | 0.11 | -5.66 | -0.07 | -0.64 |
| 2020 | -1.14 | -1.24 | -1.77 | -3.27 | -6.84 | -1.24 | -1.77 |
| 2021 | 0.09 | 0.47 | -0.23 | -0.14 | -7.07 | 0.47 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -28% of the gross P&L (20% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.35% against 0.37%).
- Against the market: long side -0.24% a year (Sharpe -0.13), short side 0.63% (Sharpe 0.35; positive = its names lagged the market); long share -63%. Raw: long 7.62%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.23% | 0.19 | 0.38 |
| mid | 42% | 0.16% | 0.13 | 0.34 |
| high | -4% | -0.01% | -0.01 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | 0.132% | 35.2% | 435 |
| GME@2004-01-02 | GME | 0.104% | 27.7% | 2283 |
| FSLY@2019-05-17 | FSLY | -0.089% | -23.7% | 396 |
| LC@2014-12-11 | LC | -0.076% | -20.4% | 809 |
| ICPT@2012-10-11 | ICPT | 0.070% | 18.7% | 2012 |
| SDRL@2010-04-15 | SDRL | 0.068% | 18.0% | 1150 |
| KNDI@2008-03-18 | KNDI | -0.064% | -17.1% | 1003 |
| BLDP@2004-01-02 | BLDP | 0.063% | 16.9% | 521 |
| BRY@2018-07-26 | BRY | -0.063% | -16.8% | 38 |
| SGY@2004-01-02 | SGY | -0.060% | -16.0% | 1026 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00253 | 281.1% | 0.7103% | 19.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00316 | 145.0% | -0.4586% | -12.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00456 | 86.9% | 0.3964% | 10.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00441 | 87.3% | -0.3851% | -10.3% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00902 | 37.8% | -0.3406% | -9.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00251 | 134.8% | 0.3387% | 9.0% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00522 | -63.6% | 0.3324% | 8.9% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | 0.00845 | 38.6% | 0.3259% | 8.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00497 | -62.9% | 0.3126% | 8.3% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | -0.01119 | 26.4% | -0.2954% | -7.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.56

- Top 1% of name-days: 58% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -0.45% against -0.48%).
- Against the market: long side -0.39% a year (Sharpe -0.61), short side -0.09% (Sharpe -0.12; positive = its names lagged the market); long share 82%. Raw: long 1.34%, short -1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | 0.10% | 0.18 | 0.10 |
| mid | 56% | -0.27% | -0.47 | 0.10 |
| high | 65% | -0.31% | -0.66 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GDOT@2010-07-22 | GDOT | 0.022% | -4.6% | 743 |
| DDS@2004-01-02 | DDS | -0.020% | 4.2% | 743 |
| FTCH@2018-09-21 | FTCH | 0.019% | -4.1% | 246 |
| MTDR@2012-02-02 | MTDR | -0.019% | 4.0% | 604 |
| VSTO@2015-02-10 | VSTO | -0.019% | 3.9% | 483 |
| AMC@2013-12-18 | AMC | 0.019% | -3.9% | 456 |
| OMER@2009-10-08 | OMER | -0.019% | 3.9% | 544 |
| AGIO@2013-07-24 | AGIO | 0.018% | -3.8% | 592 |
| NABI@2004-01-02 | VXRT | -0.018% | 3.8% | 154 |
| ESPR@2013-06-26 | ESPR | -0.018% | 3.8% | 542 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1600% | 3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00107 | 134.8% | 0.1438% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00067 | 172.2% | -0.1146% | 2.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00110 | 99.8% | 0.1094% | -2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00094 | 114.4% | 0.1078% | -2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00112 | 96.0% | 0.1070% | -2.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00085 | 124.5% | -0.1059% | 2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00112 | -92.8% | -0.1040% | 2.2% | yes |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.00173 | 51.8% | -0.0895% | 1.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00102 | 86.9% | 0.0887% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.16 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **36,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
