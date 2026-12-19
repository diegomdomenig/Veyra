# r2_in50_vest_retention__z

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; z-scored.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.15 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.09 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 364% / 15% / 272% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.51 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.00 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.16 | -0.09 |
| residual Sharpe after momentum and reversal | 0.15 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.09 | -0.02 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.21 | -0.89 |
| P&L t-stat, gross, unsmoothed | -0.51 | -0.29 |
| Sharpe, gross, best-net half-life | -0.09 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.19 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.08 | **0.15** | -0.16 | -0.02 | 0.20 |
| unsmoothed (h0) | -0.16 | 0.03 | -0.16 | -0.02 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.08 | 0.02 | 0.04 | -0.02 | -0.40 | 0.05 | -0.15 | -0.12 | 0.15 | 0.12 | 0.12 | 0.07 | -0.14 | 0.19 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.16 | -1.20% | 0.69% | 5.5% |
| 2 | -0.67 | -0.15 | -1.07% | 0.58% | 4.6% |
| 5 | -0.56 | -0.08 | -0.89% | 0.52% | 4.2% |
| 10 | -0.59 | -0.12 | -0.92% | 0.48% | 3.8% |
| 20 | -0.54 | -0.09 | -0.83% | 0.44% | 3.5% |
| 40 | -0.69 | -0.27 | -1.02% | 0.38% | 3.0% |
| 60 | -0.83 | -0.43 | -1.20% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.03 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.04 | -0.05 | -0.03 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.19 | -0.71 | -0.04 | -0.68 | -0.65 | -1.14 |
| 2013 | 0.25 | 1.21 | 0.63 | 1.38 | 0.65 | 1.18 | 0.66 |
| 2014 | -0.17 | 0.38 | -0.17 | 0.40 | -0.27 | 0.52 | 0.04 |
| 2015 | 0.23 | 0.43 | -0.09 | 0.52 | -0.12 | 0.16 | -0.32 |
| 2016 | 0.30 | 1.03 | 0.51 | 0.84 | 0.23 | 1.30 | 0.80 |
| 2017 | -0.28 | -1.59 | -2.12 | -1.63 | -2.27 | -1.71 | -2.19 |
| 2018 | -0.29 | -0.30 | -0.80 | -0.49 | -1.07 | 0.10 | -0.36 |
| 2019 | 0.13 | 0.56 | 0.09 | 0.36 | -0.19 | 0.51 | 0.10 |
| 2020 | -0.04 | -0.06 | -0.45 | -0.36 | -0.81 | -0.04 | -0.43 |
| 2021 | -0.19 | -1.85 | -2.30 | -1.99 | -2.52 | -1.90 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.08

- Top 1% of name-days: 364% of the gross P&L (15% of the absolute contributions); top 10 names: 272%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.13% against -0.12%).
- Against the market: long side 0.16% a year (Sharpe 0.12), short side -0.28% (Sharpe -0.18; positive = its names lagged the market); long share -134%. Raw: long 8.02%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 445% | -0.53% | -0.65 | 0.23 |
| mid | -356% | 0.43% | 0.35 | 0.32 |
| high | 11% | -0.01% | -0.01 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.096% | 80.4% | 396 |
| WFR@2004-01-02 | SUNE | -0.087% | 72.7% | 455 |
| CNMD@2004-01-02 | CNMD | -0.071% | 59.6% | 2394 |
| RUN@2015-08-05 | RUN | -0.071% | 59.0% | 198 |
| TWLO@2016-06-23 | TWLO | -0.067% | 56.0% | 764 |
| BLDR@2005-06-22 | BLDR | 0.061% | -50.9% | 804 |
| SABR@2014-04-17 | SABR | 0.059% | -49.5% | 982 |
| PNFP@2004-01-02 | PNFP | 0.057% | -47.4% | 2223 |
| INFN@2007-06-07 | INFN | -0.056% | 46.8% | 1882 |
| MSA@2004-01-02 | MSA | -0.054% | 45.2% | 2399 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00411 | -89.9% | -0.3695% | 31.0% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00379 | -66.0% | 0.2503% | -21.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00248 | -92.8% | 0.2297% | -19.3% | yes |
| 2021-02-05 | TDCw@2007-09-12 | TDC | -0.00619 | 37.1% | -0.2294% | 19.2% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00324 | -61.9% | -0.2006% | 16.8% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00448 | 44.2% | -0.1982% | 16.6% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00743 | 26.4% | 0.1964% | -16.5% |  |
| 2020-03-18 | VAC@2011-11-22 | VAC | -0.00475 | -39.7% | 0.1885% | -15.8% |  |
| 2021-02-08 | TDCw@2007-09-12 | TDC | -0.00618 | 30.1% | -0.1861% | 15.6% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | -0.00634 | 29.3% | -0.1860% | 15.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 185% of the gross P&L (15% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.29% against -0.26%).
- Against the market: long side 0.21% a year (Sharpe 0.16), short side -0.47% (Sharpe -0.31; positive = its names lagged the market); long share -81%. Raw: long 8.06%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 249% | -0.65% | -0.79 | 0.23 |
| mid | -142% | 0.37% | 0.30 | 0.32 |
| high | -7% | 0.02% | 0.02 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.076% | 28.9% | 396 |
| CNMD@2004-01-02 | CNMD | -0.074% | 28.2% | 2354 |
| SABR@2014-04-17 | SABR | 0.069% | -26.4% | 971 |
| TWLO@2016-06-23 | TWLO | -0.067% | 25.8% | 764 |
| PNFP@2004-01-02 | PNFP | 0.065% | -24.8% | 2195 |
| RUN@2015-08-05 | RUN | -0.063% | 24.0% | 188 |
| BLDR@2005-06-22 | BLDR | 0.063% | -23.9% | 754 |
| URI@2004-01-02 | URI | 0.062% | -23.6% | 1953 |
| WFR@2004-01-02 | SUNE | -0.059% | 22.4% | 425 |
| INFN@2007-06-07 | INFN | -0.057% | 21.9% | 1872 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00428 | -89.9% | -0.3847% | 14.7% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00415 | -66.0% | 0.2741% | -10.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00288 | -92.8% | 0.2671% | -10.2% | yes |
| 2021-02-05 | TDCw@2007-09-12 | TDC | -0.00613 | 37.1% | -0.2272% | 8.7% |  |
| 2020-03-18 | VAC@2011-11-22 | VAC | -0.00524 | -39.7% | 0.2078% | -7.9% |  |
| 2020-03-19 | EAT@2004-01-02 | EAT | -0.00455 | 44.2% | -0.2014% | 7.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00323 | -61.9% | -0.2001% | 7.6% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00729 | 26.4% | 0.1929% | -7.4% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | -0.00635 | 29.3% | -0.1861% | 7.1% |  |
| 2021-02-08 | TDCw@2007-09-12 | TDC | -0.00612 | 30.1% | -0.1842% | 7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.04 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **83,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
