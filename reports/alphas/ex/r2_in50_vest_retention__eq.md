# r2_in50_vest_retention__eq

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the equal-weighted mean of dev over the vests usable in the last 126 sessions (carried); W = 30.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.23 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.06 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14892% / 11% / 13173% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.51 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.06 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.17 | -0.10 |
| residual Sharpe after momentum and reversal | 0.23 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.01 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -1.65 | -1.98 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.31 |
| Sharpe, gross, best-net half-life | 0.00 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.38 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.00 | **0.23** | -0.13 | -0.02 | 0.21 |
| unsmoothed (h0) | -0.17 | 0.03 | -0.13 | -0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.09 | 0.01 | 0.02 | 0.06 | -0.42 | 0.07 | -0.16 | -0.11 | 0.16 | 0.12 | 0.13 | 0.11 | -0.13 | 0.20 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.17 | -1.08% | 0.61% | 4.8% |
| 2 | -0.68 | -0.11 | -0.91% | 0.51% | 4.1% |
| 5 | -0.62 | -0.08 | -0.82% | 0.47% | 3.8% |
| 10 | -0.57 | -0.05 | -0.75% | 0.44% | 3.5% |
| 20 | -0.51 | 0.00 | -0.66% | 0.41% | 3.2% |
| 40 | -0.62 | -0.14 | -0.79% | 0.36% | 2.8% |
| 60 | -0.72 | -0.27 | -0.90% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.10 | -0.09 | -0.09 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.14 | -0.13 | -0.13 | -0.13 | -0.12 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.22 | -0.74 | 0.26 | -0.42 | -0.22 | -0.74 |
| 2013 | -0.07 | 1.20 | 0.59 | 0.63 | -0.17 | 1.20 | 0.59 |
| 2014 | -0.20 | 0.57 | -0.00 | 0.48 | -0.33 | 0.57 | -0.00 |
| 2015 | -0.06 | -0.55 | -1.06 | -0.10 | -0.77 | -0.55 | -1.06 |
| 2016 | 0.15 | 1.21 | 0.70 | 0.75 | 0.12 | 1.21 | 0.70 |
| 2017 | -0.24 | -0.93 | -1.50 | -1.04 | -1.74 | -0.93 | -1.50 |
| 2018 | -0.27 | -0.12 | -0.65 | -0.46 | -1.09 | -0.12 | -0.65 |
| 2019 | -0.10 | 0.47 | 0.05 | 0.12 | -0.42 | 0.47 | 0.05 |
| 2020 | -0.33 | -0.44 | -0.90 | -1.03 | -1.56 | -0.44 | -0.90 |
| 2021 | 0.01 | -0.93 | -1.42 | -0.85 | -1.47 | -0.93 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.00

- Top 1% of name-days: 14892% of the gross P&L (11% of the absolute contributions); top 10 names: 13173%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.07% against 0.00%).
- Against the market: long side 0.37% a year (Sharpe 0.30), short side -0.37% (Sharpe -0.32; positive = its names lagged the market); long share 20431%. Raw: long 8.23%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72927% | -0.38% | -0.56 | 0.24 |
| mid | 90431% | 0.47% | 0.53 | 0.32 |
| high | -17403% | -0.09% | -0.10 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.049% | -9311.4% | 522 |
| TLRY@2018-07-19 | TLRY | -0.047% | -9074.3% | 396 |
| INFN@2007-06-07 | INFN | -0.045% | -8575.2% | 1886 |
| ARIA@2004-01-02 | ARIA | 0.044% | 8332.3% | 1074 |
| AMC@2013-12-18 | AMC | 0.043% | 8287.1% | 584 |
| IRBT@2005-11-09 | IRBT | 0.043% | 8225.1% | 2376 |
| BLDR@2005-06-22 | BLDR | 0.041% | 7891.9% | 954 |
| SOLR@2008-07-24 |  | 0.039% | 7457.1% | 506 |
| BPFH@2004-01-02 |  | -0.038% | -7187.0% | 1524 |
| BBG@2004-12-10 | HPR | 0.037% | 7127.4% | 1267 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00227 | 170.8% | 0.3872% | 7409.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00199 | -89.9% | -0.1787% | -3419.1% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00272 | 65.0% | 0.1769% | 3385.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00189 | 82.2% | 0.1551% | 2967.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00156 | 95.2% | 0.1486% | 2843.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00217 | -66.0% | 0.1430% | 2735.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00091 | 151.2% | 0.1374% | 2629.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00216 | -61.9% | -0.1336% | -2555.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00325 | 39.7% | -0.1293% | -2474.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00138 | -92.8% | 0.1278% | 2445.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 64% of the gross P&L (11% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.28% against -0.23%).
- Against the market: long side 0.35% a year (Sharpe 0.28), short side -0.57% (Sharpe -0.45; positive = its names lagged the market); long share -157%. Raw: long 8.20%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 253% | -0.57% | -0.79 | 0.23 |
| mid | -123% | 0.28% | 0.31 | 0.32 |
| high | -31% | 0.07% | 0.08 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URI@2004-01-02 | URI | 0.052% | -23.0% | 1953 |
| PNFP@2004-01-02 | PNFP | 0.047% | -21.0% | 2195 |
| DNDN@2004-01-02 | DNDN | -0.047% | 20.9% | 206 |
| ARIA@2004-01-02 | ARIA | 0.046% | -20.3% | 1023 |
| INFN@2007-06-07 | INFN | -0.046% | 20.3% | 1872 |
| ABMD@2004-01-02 | ABMD | -0.045% | 20.0% | 1381 |
| WDC@2004-01-02 | WDC | 0.042% | -18.5% | 2366 |
| OAS@2010-06-17 | OAS | -0.041% | 18.3% | 1507 |
| SOLR@2008-07-24 |  | 0.041% | -18.2% | 506 |
| AMC@2013-12-18 | AMC | 0.041% | -18.1% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00206 | -92.8% | 0.1913% | -8.5% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00207 | -89.9% | -0.1861% | 8.3% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00283 | 65.0% | 0.1838% | -8.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00260 | -66.0% | 0.1716% | -7.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00206 | 82.2% | 0.1690% | -7.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00153 | 95.2% | 0.1459% | -6.5% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00358 | 39.7% | -0.1423% | 6.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00088 | 151.2% | 0.1332% | -5.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00206 | -61.9% | -0.1274% | 5.7% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | 0.00312 | 40.1% | 0.1252% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.11 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **83,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
