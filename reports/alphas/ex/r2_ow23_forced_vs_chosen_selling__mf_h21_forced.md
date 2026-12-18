# r2_ow23_forced_vs_chosen_selling__mf_h21_forced

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, forced leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 179% / 17% / 33% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -2.52 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.50 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.26 | 0.32 |
| residual Sharpe after momentum and reversal | 0.55 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.51 |
| rank IC x 100 | -0.48 | -0.39 |
| IC t-stat | -2.52 | -2.36 |
| P&L t-stat, gross, unsmoothed | 0.83 | 1.02 |
| Sharpe, gross, best-net half-life | 0.60 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.55** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.28 | 0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | -0.15 | 0.03 | -0.00 | 0.06 | 0.01 | -0.05 | 0.05 | 0.07 | -0.06 | 0.00 | 0.11 | 0.02 | 0.05 | 0.06 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.26 | -1.05% | 1.40% | 11.1% |
| 2 | -0.39 | 0.26 | -0.74% | 1.08% | 8.6% |
| 5 | -0.25 | 0.35 | -0.50% | 0.98% | 7.8% |
| 10 | -0.26 | 0.32 | -0.49% | 0.86% | 6.9% |
| 20 | 0.15 | 0.60 | 0.24% | 0.45% | 3.6% |
| 40 | 0.17 | 0.60 | 0.25% | 0.37% | 2.9% |
| 60 | 0.14 | 0.56 | 0.19% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.47 | -0.46 | -0.36 | -0.29 | -0.19 | -0.10 | -0.10 | -0.02 | 0.05 | -0.06 | 0.14 | 0.23 | 0.20 | 0.12 | 0.05 | 0.14 | 0.20 | 0.33 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 0.45 | -0.01 | 0.15 | -0.63 | 0.45 | -0.01 |
| 2013 | 0.02 | -0.76 | -1.23 | -0.70 | -1.72 | -0.76 | -1.23 |
| 2014 | -1.01 | 0.74 | 0.22 | -0.43 | -1.32 | 0.74 | 0.22 |
| 2015 | -0.41 | 0.65 | 0.14 | 0.27 | -0.81 | 0.65 | 0.14 |
| 2016 | 0.18 | 0.79 | 0.33 | 0.15 | -0.86 | 0.79 | 0.33 |
| 2017 | -0.28 | 1.28 | 0.78 | 0.41 | -0.81 | 1.28 | 0.78 |
| 2018 | -0.71 | 0.33 | -0.08 | 1.08 | 0.36 | 0.33 | -0.08 |
| 2019 | -1.10 | 1.89 | 1.47 | -0.25 | -1.00 | 1.89 | 1.47 |
| 2020 | -0.56 | -0.89 | -1.26 | 0.76 | 0.15 | -0.89 | -1.26 |
| 2021 | -0.64 | 1.92 | 1.56 | 0.40 | -0.31 | 1.92 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: 179% of the gross P&L (17% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.86% against 0.86%).
- Against the market: long side 0.52% a year (Sharpe 0.34), short side 0.35% (Sharpe 0.44; positive = its names lagged the market); long share 59%. Raw: long 8.37%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.03 | 0.35 |
| mid | 102% | 0.88% | 0.80 | 0.35 |
| high | 3% | 0.03% | 0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGY@2004-01-02 | SGY | -0.062% | -7.2% | 1027 |
| CTB@2004-01-02 |  | 0.059% | 6.9% | 2390 |
| OMCL@2004-01-02 | OMCL | 0.056% | 6.5% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.051% | 5.9% | 1700 |
| ASTM@2004-01-02 | VCEL | 0.047% | 5.4% | 861 |
| GTLS@2006-07-26 | GTLS | 0.046% | 5.4% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.046% | 5.3% | 1595 |
| TRNE@2019-05-03 | DM | -0.045% | -5.2% | 232 |
| WAL@2005-06-30 | WAL | 0.045% | 5.2% | 2517 |
| ENTA@2013-03-21 | ENTA | 0.044% | 5.1% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00263 | 193.5% | 0.5080% | 5.9% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.01045 | 29.3% | 0.3059% | 3.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00489 | 59.9% | 0.2926% | 3.4% |  |
| 2016-10-21 | SGY@2004-01-02 | SGY | 0.00794 | -35.0% | -0.2779% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00118 | 230.9% | 0.2723% | 3.2% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | 0.00667 | -39.7% | -0.2645% | -3.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00369 | -68.8% | -0.2541% | -2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00172 | 145.0% | 0.2487% | 2.9% |  |
| 2020-02-06 | UIS@2004-01-02 | UIS | 0.00404 | 45.9% | 0.1854% | 2.2% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00259 | 71.6% | 0.1851% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 555% of the gross P&L (29% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.39% against 0.51%).
- Against the market: long side 1.21% a year (Sharpe 0.55), short side -0.73% (Sharpe -0.69; positive = its names lagged the market); long share 250%. Raw: long 6.13%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -75% | -0.38% | -0.28 | 0.19 |
| mid | 241% | 1.22% | 0.86 | 0.19 |
| high | -67% | -0.34% | -0.30 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPWK@2018-10-03 | UPWK | 0.096% | 19.0% | 368 |
| STNG@2010-03-31 | STNG | 0.093% | 18.4% | 905 |
| ZMH@2004-01-02 | ZBH | 0.085% | 16.7% | 1492 |
| CLVS@2011-11-16 | CLVS | -0.081% | -16.0% | 1132 |
| MX@2011-03-11 | MX | 0.075% | 14.8% | 702 |
| VPRT@2005-09-30 | CMPR | 0.074% | 14.7% | 1492 |
| DHI@2004-01-02 | DHI | 0.064% | 12.8% | 1492 |
| FCX@2004-01-02 | FCX | -0.064% | -12.8% | 1475 |
| LJPC@2004-01-02 | LJPC | 0.064% | 12.7% | 389 |
| CPA@2005-12-15 | CPA | -0.063% | -12.5% | 1492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00955 | 92.5% | 0.8836% | 17.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00538 | 145.0% | 0.7803% | 15.5% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.01547 | 43.6% | 0.6738% | 13.4% |  |
| 2016-02-09 | VIA.B@2006-01-03 | VIAB | 0.02193 | -21.5% | -0.4712% | -9.3% |  |
| 2021-02-01 | OLN@2004-01-02 | OLN | 0.04335 | 9.7% | 0.4224% | 8.4% |  |
| 2012-11-12 | TIE@2004-01-02 | TIE | 0.00819 | 42.6% | 0.3489% | 6.9% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00488 | -69.6% | -0.3395% | -6.7% |  |
| 2021-02-01 | CSTM@2013-05-23 | CSTM | 0.04214 | 8.0% | 0.3384% | 6.7% |  |
| 2020-07-29 | SBLK@2007-12-03 | SBLK | 0.02786 | 12.1% | 0.3380% | 6.7% |  |
| 2018-02-08 | VIRT@2015-04-16 | VIRT | 0.01034 | 32.2% | 0.3328% | 6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.37 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **27,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
