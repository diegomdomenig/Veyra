# r2_in50_vest_retention__h21

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions; W = 30, H = 21 (short hold).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.05 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 205% / 12% / 18% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 23% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.08 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.07 | -0.06 |
| residual Sharpe after momentum and reversal | 0.22 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.04 |
| rank IC x 100 | -0.04 | -0.08 |
| IC t-stat | -0.30 | -0.58 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.18 |
| Sharpe, gross, best-net half-life | -0.14 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.09 | **0.22** | -0.12 | -0.01 | 0.08 |
| unsmoothed (h0) | 0.07 | 0.15 | -0.11 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.08 | 0.02 | 0.03 | 0.05 | -0.36 | -0.01 | -0.13 | -0.08 | 0.13 | 0.10 | 0.11 | 0.07 | -0.12 | 0.15 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.07 | -2.53% | 2.45% | 19.5% |
| 2 | -1.07 | -0.16 | -2.45% | 1.85% | 14.7% |
| 5 | -0.88 | -0.02 | -1.86% | 1.56% | 12.4% |
| 10 | -0.69 | 0.09 | -1.31% | 1.23% | 9.8% |
| 20 | -0.68 | -0.00 | -1.13% | 0.87% | 6.9% |
| 40 | -0.75 | -0.17 | -1.13% | 0.62% | 5.0% |
| 60 | -0.66 | -0.14 | -0.95% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.12 | -0.18 | -0.19 | -0.13 | -0.12 | -0.14 | -0.06 | -0.10 | -0.05 | -0.02 | -0.06 | -0.06 | -0.11 | -0.10 | -0.11 | -0.09 | -0.17 | -0.18 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 1.10 | 0.32 | 0.81 | -0.30 | -0.14 | -0.75 |
| 2013 | -0.37 | 0.16 | -0.67 | -0.66 | -1.81 | 1.20 | 0.56 |
| 2014 | 0.43 | 1.94 | 0.99 | 2.15 | 0.84 | 1.26 | 0.66 |
| 2015 | 0.34 | 1.31 | 0.55 | 0.62 | -0.44 | 0.63 | 0.12 |
| 2016 | -0.44 | 0.15 | -0.73 | -1.24 | -2.50 | 1.61 | 1.06 |
| 2017 | -0.35 | -1.71 | -2.61 | -0.94 | -2.21 | -1.49 | -2.02 |
| 2018 | 0.08 | -0.14 | -0.94 | 0.11 | -0.93 | -0.37 | -0.87 |
| 2019 | 0.72 | 1.37 | 0.53 | 2.19 | 1.04 | 0.84 | 0.36 |
| 2020 | -0.70 | -1.65 | -2.25 | -1.29 | -2.07 | -1.33 | -1.80 |
| 2021 | 0.06 | -0.85 | -1.56 | -0.47 | -1.58 | -2.49 | -2.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.09

- Top 1% of name-days: 205% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.09% against 0.17%).
- Against the market: long side 0.24% a year (Sharpe 0.14), short side -0.06% (Sharpe -0.03; positive = its names lagged the market); long share 132%. Raw: long 8.09%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.12% | 0.11 | 0.22 |
| mid | 114% | 0.20% | 0.15 | 0.31 |
| high | -82% | -0.14% | -0.11 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BSFT@2010-06-16 |  | 0.084% | 49.0% | 1321 |
| RP@2010-08-12 | RP | 0.081% | 47.0% | 1540 |
| TTD@2016-09-21 | TTD | 0.078% | 45.5% | 253 |
| HBI@2006-09-06 | HBI | -0.074% | -42.8% | 1409 |
| PLT@2004-01-02 | POLY | 0.073% | 42.5% | 1259 |
| DAR@2004-01-02 | DAR | -0.072% | -41.8% | 1053 |
| RNG@2013-09-27 | RNG | -0.071% | -41.1% | 779 |
| SFIX@2017-11-17 | SFIX | -0.069% | -40.3% | 246 |
| TDCw@2007-09-12 | TDC | -0.068% | -39.5% | 913 |
| CAI@2004-01-02 | CACI | 0.067% | 39.2% | 1129 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00684 | 82.2% | 0.5621% | 32.7% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00500 | -66.0% | -0.3301% | -19.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00621 | 52.6% | 0.3266% | 19.0% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.01225 | 26.4% | 0.3240% | 18.9% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00583 | 50.9% | 0.2970% | 17.3% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.01038 | -28.5% | -0.2961% | -17.2% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00825 | -35.7% | 0.2948% | 17.2% |  |
| 2015-08-28 | ARIA@2004-01-02 | ARIA | 0.00697 | 41.7% | 0.2904% | 16.9% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00580 | -49.7% | -0.2880% | -16.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00516 | -55.0% | 0.2835% | 16.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 118% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.09% against 0.17%).
- Against the market: long side -0.08% a year (Sharpe -0.03), short side 0.25% (Sharpe 0.11; positive = its names lagged the market); long share -44%. Raw: long 7.77%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 278% | 0.47% | 0.35 | 0.21 |
| mid | -229% | -0.38% | -0.23 | 0.31 |
| high | 50% | 0.08% | 0.05 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRNCV@2019-09-16 | CRNC | -0.112% | -66.7% | 162 |
| ANGI@2011-11-17 | ANGI | 0.112% | 66.4% | 568 |
| RPD@2015-07-17 | RPD | -0.107% | -63.5% | 484 |
| SOLR@2008-07-24 |  | 0.101% | 60.0% | 279 |
| INTC@2004-01-02 | INTC | -0.096% | -56.8% | 1691 |
| CVLT@2006-09-22 | CVLT | -0.094% | -56.0% | 1235 |
| RP@2010-08-12 | RP | 0.092% | 54.7% | 799 |
| FSLR@2006-11-17 | FSLR | 0.091% | 54.3% | 609 |
| AMD@2004-01-02 | AMD | -0.091% | -53.8% | 162 |
| KLAC@2004-01-02 | KLAC | 0.090% | 53.2% | 751 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01109 | -66.0% | -0.7321% | -43.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01306 | 52.6% | 0.6871% | 40.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00769 | 82.2% | 0.6320% | 37.6% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.02277 | 26.4% | 0.6021% | 35.8% |  |
| 2015-08-28 | ARIA@2004-01-02 | ARIA | 0.01184 | 41.7% | 0.4936% | 29.4% |  |
| 2013-11-05 | BSFT@2010-06-16 | BSFT | 0.01906 | -24.0% | -0.4578% | -27.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00809 | -55.0% | 0.4448% | 26.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00849 | -51.9% | 0.4402% | 26.2% |  |
| 2016-11-03 | LCI@2004-01-02 | LCI | 0.01555 | -26.6% | -0.4136% | -24.6% |  |
| 2013-11-26 | NUAN@2004-01-02 | NUAN | -0.02278 | -18.1% | 0.4117% | 24.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.16 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **83,008**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
