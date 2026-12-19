# r2_in50_vest_retention__xmr

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried), W = 30, H = 126; its residual each session on the ranks of 12-1 momentum and 1-month reversal (insiders keep less after run-ups).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.11 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.02 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3152% / 11% / 235% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.43 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.13 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.13 | -0.18 |
| residual Sharpe after momentum and reversal | -0.11 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.16 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.84 | 0.58 |
| P&L t-stat, gross, unsmoothed | -0.43 | -0.59 |
| Sharpe, gross, best-net half-life | -0.01 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.60 |
| best-net half-life | 20 | 20 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.01 | **-0.11** | 0.09 | -0.01 | 0.10 |
| unsmoothed (h0) | -0.13 | -0.22 | 0.08 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.04 | 0.02 | 0.02 | 0.01 | 0.30 | 0.01 | 0.15 | 0.02 | -0.14 | -0.21 | -0.08 | -0.15 | 0.13 | 0.13 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.13 | -1.34% | 0.92% | 7.3% |
| 2 | -0.78 | -0.10 | -0.98% | 0.60% | 4.8% |
| 5 | -0.67 | -0.05 | -0.83% | 0.52% | 4.1% |
| 10 | -0.66 | -0.08 | -0.81% | 0.47% | 3.7% |
| 20 | -0.56 | -0.01 | -0.68% | 0.42% | 3.4% |
| 40 | -0.67 | -0.14 | -0.78% | 0.37% | 2.9% |
| 60 | -0.67 | -0.19 | -0.79% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.06 | 0.07 | 0.07 | 0.05 | 0.03 | 0.04 | 0.03 | 0.03 | 0.01 | 0.02 | 0.03 | 0.05 | 0.05 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.51 | -1.09 | -0.27 | -1.26 | -0.51 | -1.09 |
| 2013 | 0.14 | 1.80 | 1.19 | 1.44 | 0.33 | 1.80 | 1.19 |
| 2014 | -0.23 | 0.21 | -0.41 | 0.21 | -0.88 | 0.21 | -0.41 |
| 2015 | 0.48 | 1.49 | 0.93 | 1.78 | 0.86 | 1.49 | 0.93 |
| 2016 | 0.14 | 0.46 | -0.07 | 0.37 | -0.49 | 0.46 | -0.07 |
| 2017 | 0.02 | -1.42 | -2.09 | -1.22 | -2.26 | -1.42 | -2.09 |
| 2018 | 0.10 | 0.38 | -0.18 | 0.47 | -0.41 | 0.38 | -0.18 |
| 2019 | -0.08 | -0.68 | -1.32 | -1.52 | -2.59 | -0.68 | -1.32 |
| 2020 | 0.05 | -0.32 | -0.75 | -0.76 | -1.46 | -0.32 | -0.75 |
| 2021 | -0.05 | -1.44 | -1.98 | -1.54 | -2.45 | -1.44 | -1.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.01

- Top 1% of name-days: 3152% of the gross P&L (11% of the absolute contributions); top 10 names: 235%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.01%).
- Against the market: long side 0.34% a year (Sharpe 0.30), short side -0.35% (Sharpe -0.31; positive = its names lagged the market); long share -5191%. Raw: long 8.20%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5105% | -0.45% | -0.58 | 0.25 |
| mid | -5790% | 0.51% | 0.56 | 0.32 |
| high | 784% | -0.07% | -0.09 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.052% | 592.0% | 1886 |
| WFR@2004-01-02 | SUNE | -0.050% | 568.8% | 522 |
| TLRY@2018-07-19 | TLRY | -0.047% | 542.2% | 396 |
| SOLR@2008-07-24 |  | 0.044% | -501.1% | 506 |
| ARIA@2004-01-02 | ARIA | 0.043% | -497.9% | 1074 |
| BLDR@2005-06-22 | BLDR | 0.043% | -494.0% | 954 |
| REGN@2004-01-02 | REGN | 0.040% | -456.9% | 2517 |
| DAR@2004-01-02 | DAR | -0.039% | 452.5% | 2180 |
| AAPL@2004-01-02 | AAPL | -0.039% | 443.9% | 2517 |
| NCLH@2013-01-18 | NCLH | 0.036% | -414.7% | 917 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00186 | 170.8% | 0.3180% | -365.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00258 | -89.9% | -0.2321% | 266.3% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00187 | -92.8% | 0.1737% | -199.4% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00249 | 65.0% | 0.1618% | -185.7% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00242 | -66.0% | 0.1595% | -183.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00177 | 82.2% | 0.1458% | -167.3% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00331 | 39.7% | -0.1317% | 151.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00155 | 83.0% | -0.1288% | 147.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00193 | -61.9% | -0.1194% | 137.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00123 | 95.2% | 0.1175% | -134.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 89% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.18% against -0.17%).
- Against the market: long side 0.35% a year (Sharpe 0.29), short side -0.51% (Sharpe -0.44; positive = its names lagged the market); long share -206%. Raw: long 8.23%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 368% | -0.62% | -0.81 | 0.24 |
| mid | -270% | 0.46% | 0.51 | 0.32 |
| high | 3% | -0.00% | -0.01 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.057% | 33.8% | 1872 |
| PNFP@2004-01-02 | PNFP | 0.050% | -29.8% | 2195 |
| DNDN@2004-01-02 | DNDN | -0.049% | 29.3% | 206 |
| TWP@2004-01-02 | TREX | -0.049% | 29.1% | 2501 |
| REGN@2004-01-02 | REGN | 0.046% | -27.3% | 2510 |
| SOLR@2008-07-24 |  | 0.045% | -27.0% | 495 |
| ARIA@2004-01-02 | ARIA | 0.044% | -26.3% | 1023 |
| WFR@2004-01-02 | SUNE | -0.042% | 24.9% | 425 |
| AAPL@2004-01-02 | AAPL | -0.041% | 24.6% | 2517 |
| BLMN@2012-08-08 | BLMN | 0.040% | -23.9% | 1379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00273 | -89.9% | -0.2456% | 14.6% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00233 | -92.8% | 0.2158% | -12.8% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00303 | -66.0% | 0.1997% | -11.9% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00257 | 65.0% | 0.1667% | -9.9% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00290 | -55.0% | 0.1593% | -9.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00187 | 83.0% | -0.1549% | 9.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00188 | 82.2% | 0.1543% | -9.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00287 | -51.9% | 0.1489% | -8.8% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00371 | 39.7% | -0.1475% | 8.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00154 | 95.2% | 0.1466% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.13 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **82,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
