# r2_in50_vest_retention__f40

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; vested = F shares / 0.4 always (acquisition lines ignored).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.09 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.14 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 11% / -49% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0018 / -2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 46% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.05 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.27 | -0.21 |
| residual Sharpe after momentum and reversal | 0.09 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.10 |
| rank IC x 100 | -0.12 | -0.14 |
| IC t-stat | -1.76 | -1.86 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.72 |
| Sharpe, gross, best-net half-life | -0.10 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.52 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.10 | **0.09** | -0.11 | -0.02 | 0.15 |
| unsmoothed (h0) | -0.27 | -0.12 | -0.12 | -0.01 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.05 | 0.01 | 0.04 | 0.03 | -0.35 | 0.05 | -0.12 | -0.12 | 0.11 | 0.06 | 0.09 | 0.03 | -0.10 | 0.15 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.27 | -1.21% | 0.60% | 4.7% |
| 2 | -0.83 | -0.26 | -1.10% | 0.51% | 4.0% |
| 5 | -0.75 | -0.21 | -1.00% | 0.47% | 3.7% |
| 10 | -0.72 | -0.20 | -0.95% | 0.44% | 3.5% |
| 20 | -0.61 | -0.10 | -0.78% | 0.40% | 3.2% |
| 40 | -0.73 | -0.25 | -0.91% | 0.35% | 2.8% |
| 60 | -0.82 | -0.36 | -1.00% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.14 | -0.13 | -0.13 | -0.12 | -0.12 | -0.10 | -0.14 | -0.15 | -0.14 | -0.15 | -0.14 | -0.15 | -0.15 | -0.15 | -0.14 | -0.14 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.21 | -1.72 | -0.63 | -1.31 | -1.21 | -1.72 |
| 2013 | -0.12 | 0.81 | 0.25 | 0.39 | -0.32 | 0.81 | 0.25 |
| 2014 | -0.25 | 0.93 | 0.39 | 0.34 | -0.44 | 0.93 | 0.39 |
| 2015 | 0.23 | 0.83 | 0.28 | 1.17 | 0.47 | 0.83 | 0.28 |
| 2016 | 0.22 | 1.29 | 0.77 | 0.85 | 0.22 | 1.29 | 0.77 |
| 2017 | -0.17 | -1.12 | -1.71 | -1.09 | -1.83 | -1.12 | -1.71 |
| 2018 | -0.31 | -0.13 | -0.65 | -0.65 | -1.30 | -0.13 | -0.65 |
| 2019 | -0.00 | 0.29 | -0.15 | 0.04 | -0.54 | 0.29 | -0.15 |
| 2020 | -0.29 | -0.31 | -0.80 | -0.78 | -1.30 | -0.31 | -0.80 |
| 2021 | -0.33 | -2.02 | -2.49 | -1.88 | -2.47 | -2.02 | -2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.10

- Top 1% of name-days: 4% of the gross P&L (11% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.18% against -0.12%).
- Against the market: long side 0.30% a year (Sharpe 0.25), short side -0.41% (Sharpe -0.36; positive = its names lagged the market); long share -257%. Raw: long 8.16%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 403% | -0.49% | -0.74 | 0.24 |
| mid | -354% | 0.44% | 0.49 | 0.32 |
| high | 51% | -0.06% | -0.07 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.053% | 43.3% | 396 |
| WFR@2004-01-02 | SUNE | -0.050% | 40.9% | 522 |
| SOLR@2008-07-24 |  | 0.048% | -39.2% | 506 |
| BLDR@2005-06-22 | BLDR | 0.043% | -34.9% | 954 |
| DAR@2004-01-02 | DAR | -0.040% | 32.9% | 2209 |
| ARIA@2004-01-02 | ARIA | 0.038% | -31.3% | 1074 |
| HUBS@2014-10-09 | HUBS | -0.038% | 31.0% | 1574 |
| AMC@2013-12-18 | AMC | 0.038% | -30.8% | 793 |
| BBG@2004-12-10 | HPR | 0.038% | -30.6% | 1267 |
| ITMN@2004-01-02 | ITMN | 0.037% | -30.4% | 467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00233 | 170.8% | 0.3973% | -32.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00241 | -89.9% | -0.2167% | 17.7% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00263 | 65.0% | 0.1707% | -13.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00193 | 82.2% | 0.1588% | -12.9% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00381 | 39.7% | -0.1512% | 12.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00162 | -92.8% | 0.1503% | -12.2% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00219 | -66.0% | 0.1442% | -11.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00141 | 95.2% | 0.1345% | -11.0% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00213 | -61.9% | -0.1317% | 10.7% |  |
| 2021-01-05 | BPFH@2004-01-02 | BPFH | -0.00318 | 35.9% | -0.1139% | 9.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 26% of the gross P&L (11% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.41% against -0.36%).
- Against the market: long side 0.29% a year (Sharpe 0.24), short side -0.64% (Sharpe -0.50; positive = its names lagged the market); long share -83%. Raw: long 8.14%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 181% | -0.66% | -0.99 | 0.23 |
| mid | -84% | 0.31% | 0.35 | 0.32 |
| high | 3% | -0.01% | -0.01 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DNDN@2004-01-02 | DNDN | -0.055% | 15.0% | 206 |
| UCTT@2004-03-25 | UCTT | -0.045% | 12.5% | 1196 |
| PNFP@2004-01-02 | PNFP | 0.045% | -12.4% | 2195 |
| INFN@2007-06-07 | INFN | -0.045% | 12.2% | 1872 |
| SOLR@2008-07-24 |  | 0.043% | -11.8% | 506 |
| WFR@2004-01-02 | SUNE | -0.042% | 11.5% | 425 |
| BLDR@2005-06-22 | BLDR | 0.041% | -11.2% | 754 |
| BLMN@2012-08-08 | BLMN | 0.041% | -11.2% | 1505 |
| AMD@2004-01-02 | AMD | -0.040% | 10.9% | 702 |
| HUBS@2014-10-09 | HUBS | -0.038% | 10.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00249 | -89.9% | -0.2238% | 6.2% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00221 | -92.8% | 0.2054% | -5.6% | yes |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00454 | 39.7% | -0.1803% | 5.0% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00277 | 65.0% | 0.1800% | -5.0% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00272 | -66.0% | 0.1797% | -4.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00195 | 82.2% | 0.1605% | -4.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00248 | -55.0% | 0.1366% | -3.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00256 | -51.9% | 0.1325% | -3.6% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | 0.00317 | 40.1% | 0.1271% | -3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00131 | 95.2% | 0.1249% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.09 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **83,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
