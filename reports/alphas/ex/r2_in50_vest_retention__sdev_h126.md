# r2_in50_vest_retention__sdev_h126

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean, over the vests usable in the last H sessions, of kept minus the kept of the same owner's vest nearest to d - 365 days (within 30 days); W = 30, H = 126.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.10 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 13% / 181% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.68 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | -0.25 |
| residual Sharpe after momentum and reversal | 0.12 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.26 |
| rank IC x 100 | -0.05 | -0.13 |
| IC t-stat | -0.68 | -1.80 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.85 |
| Sharpe, gross, best-net half-life | -0.08 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.70 |
| best-net half-life | 10 | 10 |
| style R² | 0.18 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.08 | **0.12** | -0.13 | -0.01 | 0.18 |
| unsmoothed (h0) | -0.11 | 0.12 | -0.13 | -0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.00 | -0.08 | -0.02 | 0.06 | 0.00 | -0.40 | 0.04 | -0.09 | -0.10 | 0.16 | 0.10 | 0.11 | 0.06 | -0.12 | 0.18 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.11 | -1.03% | 0.62% | 4.9% |
| 2 | -0.67 | -0.12 | -0.96% | 0.54% | 4.3% |
| 5 | -0.66 | -0.12 | -0.92% | 0.50% | 4.0% |
| 10 | -0.60 | -0.08 | -0.83% | 0.47% | 3.7% |
| 20 | -0.63 | -0.10 | -0.82% | 0.44% | 3.5% |
| 40 | -0.78 | -0.28 | -0.98% | 0.38% | 3.0% |
| 60 | -0.77 | -0.31 | -0.95% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.05 | -0.06 | -0.07 | -0.07 | -0.05 | -0.04 | -0.07 | -0.07 | -0.06 | -0.07 | -0.08 | -0.07 | -0.07 | -0.07 | -0.08 | -0.09 | -0.10 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.20 | -0.37 | -0.16 | -0.82 | 0.20 | -0.37 |
| 2013 | 0.29 | 0.77 | 0.19 | 1.12 | 0.42 | 0.77 | 0.19 |
| 2014 | -0.03 | 0.80 | 0.20 | 1.06 | 0.34 | 0.80 | 0.20 |
| 2015 | -0.27 | -0.07 | -0.67 | -0.10 | -0.81 | -0.07 | -0.67 |
| 2016 | 0.04 | 1.03 | 0.52 | 0.98 | 0.37 | 1.03 | 0.52 |
| 2017 | -0.39 | -1.59 | -2.13 | -1.09 | -1.74 | -1.59 | -2.13 |
| 2018 | 0.02 | 0.14 | -0.44 | 0.97 | 0.30 | 0.14 | -0.44 |
| 2019 | 0.02 | 0.68 | 0.21 | -0.09 | -0.66 | 0.68 | 0.21 |
| 2020 | -0.28 | -1.17 | -1.58 | -1.55 | -1.99 | -1.17 | -1.58 |
| 2021 | 0.11 | -0.95 | -1.42 | -1.01 | -1.53 | -0.95 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.08

- Top 1% of name-days: -105% of the gross P&L (13% of the absolute contributions); top 10 names: 181%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.13% against -0.11%).
- Against the market: long side 0.38% a year (Sharpe 0.29), short side -0.48% (Sharpe -0.35; positive = its names lagged the market); long share -397%. Raw: long 8.24%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | -0.20% | -0.27 | 0.23 |
| mid | -278% | 0.31% | 0.36 | 0.32 |
| high | 205% | -0.23% | -0.26 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAOI@2013-09-26 | AAOI | -0.067% | 59.2% | 1178 |
| TLRY@2018-07-19 | TLRY | -0.063% | 55.6% | 323 |
| SABR@2014-04-17 | SABR | 0.052% | -45.8% | 1324 |
| REGN@2004-01-02 | REGN | 0.051% | -45.1% | 2246 |
| DERM@2014-10-03 |  | -0.048% | 42.2% | 405 |
| CROX@2006-02-08 | CROX | -0.047% | 41.9% | 1996 |
| MU@2004-01-02 | MU | -0.043% | 38.1% | 2230 |
| EHTH@2006-10-13 | EHTH | -0.040% | 35.7% | 1503 |
| VSAT@2004-01-02 | VSAT | 0.040% | -35.7% | 2325 |
| AYX@2017-03-24 | AYX | -0.039% | 34.7% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00295 | -65.9% | -0.1944% | 17.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00207 | -92.8% | 0.1925% | -17.0% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00125 | 151.2% | 0.1887% | -16.7% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00433 | 42.6% | 0.1846% | -16.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00204 | 87.7% | 0.1787% | -15.8% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00254 | -66.0% | 0.1675% | -14.8% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | -0.00441 | -37.3% | 0.1647% | -14.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00397 | 39.7% | -0.1576% | 13.9% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | -0.00459 | -34.3% | 0.1573% | -13.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00240 | 65.0% | -0.1560% | 13.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -63% of the gross P&L (13% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.21% against -0.16%).
- Against the market: long side 0.45% a year (Sharpe 0.32), short side -0.59% (Sharpe -0.41; positive = its names lagged the market); long share -314%. Raw: long 8.30%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | -0.19% | -0.26 | 0.23 |
| mid | -97% | 0.16% | 0.17 | 0.32 |
| high | 82% | -0.13% | -0.14 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAOI@2013-09-26 | AAOI | -0.060% | 37.3% | 1158 |
| SABR@2014-04-17 | SABR | 0.059% | -36.6% | 1264 |
| REGN@2004-01-02 | REGN | 0.051% | -31.4% | 2169 |
| EHTH@2006-10-13 | EHTH | -0.050% | 31.0% | 1416 |
| DERM@2014-10-03 |  | -0.050% | 31.0% | 365 |
| UCTT@2004-03-25 | UCTT | -0.049% | 30.4% | 1089 |
| SPWRA@2008-09-30 | SPWR | -0.048% | 29.9% | 1978 |
| ALKS@2004-01-02 | ALKS | 0.047% | -29.3% | 2168 |
| CROX@2006-02-08 | CROX | -0.045% | 27.9% | 1808 |
| MU@2004-01-02 | MU | -0.044% | 27.5% | 2131 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00289 | -92.8% | 0.2683% | -16.6% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00321 | -66.0% | 0.2121% | -13.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00480 | 42.6% | 0.2042% | -12.7% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00309 | -65.9% | -0.2033% | 12.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00211 | 87.7% | 0.1851% | -11.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00345 | -49.7% | -0.1713% | 10.6% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00334 | 50.9% | 0.1699% | -10.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00304 | -55.0% | 0.1670% | -10.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1669% | -10.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00372 | -44.4% | 0.1652% | -10.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.12 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **83,547**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
