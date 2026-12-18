# r2_ow80_activist_sub5__conc_small_hold5_ctrl

Control for OW80: __conc_ctrl (filers with 10-60 share positions, not 13D filers) in the less liquid half, first 5 sessions after each 13F report.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.38 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.51 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 277% / 17% / 46% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0048 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 67% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.26 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.13 | 0.08 |
| residual Sharpe after momentum and reversal | 0.38 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.21 |
| rank IC x 100 | 0.28 | -0.40 |
| IC t-stat | 1.10 | -2.09 |
| P&L t-stat, gross, unsmoothed | 0.43 | 0.27 |
| Sharpe, gross, best-net half-life | 0.49 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.49 | **0.38** | 0.06 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.13 | 0.11 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.08 | -0.14 | 0.17 | -0.04 | 0.12 | -0.14 | 0.12 | 0.06 | -0.18 | -0.05 | -0.14 | -0.02 | 0.21 | 0.15 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.13 | -3.99% | 4.48% | 35.6% |
| 2 | -0.78 | -0.13 | -3.14% | 2.42% | 19.2% |
| 5 | -0.90 | -0.27 | -2.73% | 1.69% | 13.4% |
| 10 | -0.70 | -0.08 | -1.47% | 1.06% | 8.4% |
| 20 | -0.05 | 0.44 | -0.07% | 0.50% | 4.0% |
| 40 | 0.07 | 0.49 | 0.10% | 0.40% | 3.1% |
| 60 | 0.09 | 0.49 | 0.13% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.14 | 0.32 | 0.46 | 0.20 | 0.09 | 0.07 | 0.18 | 0.15 | 0.07 | 0.16 | 0.15 | 0.09 | 0.13 | 0.10 | 0.07 | 0.06 | 0.02 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.02 | 0.39 | -0.20 | -0.01 | -1.09 | 0.39 | -0.18 |
| 2013 | -0.04 | 0.90 | 0.35 | -0.75 | -1.75 | 0.81 | 0.30 |
| 2014 | 0.77 | -1.49 | -2.01 | -0.25 | -1.30 | -1.27 | -1.76 |
| 2015 | -0.62 | -1.34 | -1.82 | -1.07 | -1.76 | -1.39 | -1.84 |
| 2016 | -0.22 | -0.03 | -0.50 | -1.17 | -2.36 | -0.03 | -0.48 |
| 2017 | 0.86 | 1.54 | 1.08 | -0.11 | -1.10 | 1.70 | 1.25 |
| 2018 | -1.10 | 0.79 | 0.36 | 0.49 | -0.29 | 0.92 | 0.50 |
| 2019 | 0.68 | 2.52 | 2.12 | 2.36 | 1.58 | 2.38 | 1.99 |
| 2020 | -0.16 | 0.30 | 0.00 | -0.60 | -1.54 | 0.30 | 0.02 |
| 2021 | 1.51 | 1.21 | 0.79 | 1.64 | 0.74 | 1.08 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.49

- Top 1% of name-days: 277% of the gross P&L (17% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.73% against 0.75%).
- Against the market: long side 0.76% a year (Sharpe 0.46), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.62%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | 0.88% | 0.48 | 0.50 |
| mid | 75% | 0.56% | 0.56 | 0.35 |
| high | -92% | -0.69% | -0.62 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCPT@2013-05-09 |  | 0.069% | 9.1% | 337 |
| KRA@2009-12-17 | KRA | 0.068% | 9.1% | 2517 |
| TRUP@2014-07-18 | TRUP | 0.057% | 7.6% | 945 |
| LGIH@2013-11-07 | LGIH | 0.056% | 7.5% | 1574 |
| FATE@2013-10-01 | FATE | 0.052% | 7.0% | 757 |
| REXX@2007-07-25 | REXX | -0.051% | -6.8% | 839 |
| CTRN@2005-05-18 | CTRN | 0.050% | 6.7% | 2517 |
| HRIw@2016-06-20 | HRI | 0.046% | 6.2% | 1125 |
| FMI@2013-09-25 |  | 0.046% | 6.1% | 862 |
| MRTX@2013-07-15 | MRTX | -0.045% | -6.0% | 1109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00723 | 36.8% | 0.2658% | 3.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2193% | -2.9% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | 0.00328 | 65.2% | 0.2137% | 2.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00201 | 106.0% | 0.2126% | 2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00152 | 130.4% | 0.1976% | 2.6% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | 0.00531 | 36.0% | 0.1908% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1867% | -2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00155 | 120.1% | 0.1861% | 2.5% |  |
| 2019-06-17 | BID@2004-01-02 | BID | 0.00313 | 58.6% | 0.1835% | 2.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00249 | 71.5% | 0.1782% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 669% of the gross P&L (46% of the absolute contributions); top 10 names: 256%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.66% against 0.65%).
- Against the market: long side 1.15% a year (Sharpe 0.22), short side -0.24% (Sharpe -0.11; positive = its names lagged the market); long share 127%. Raw: long 8.19%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -101% | -0.66% | -0.16 | 0.31 |
| mid | 271% | 1.77% | 0.48 | 0.23 |
| high | -70% | -0.45% | -0.41 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCH@2016-10-05 | ARCH | -0.504% | -77.3% | 670 |
| AREX@2007-11-08 | AREX | 0.451% | 69.2% | 618 |
| CWH@2016-10-07 | CWH | 0.417% | 63.9% | 697 |
| BRLI@2004-01-02 |  | -0.312% | -47.8% | 639 |
| ABM@2004-01-02 | ABM | 0.288% | 44.1% | 1677 |
| TUP@2004-01-02 | TUP | 0.285% | 43.7% | 1593 |
| RJET@2004-05-27 | RJET | 0.285% | 43.7% | 458 |
| LC@2014-12-11 | LC | 0.279% | 42.8% | 515 |
| HCC@2017-04-13 | HCC | 0.243% | 37.3% | 623 |
| EE@2004-01-02 |  | 0.238% | 36.4% | 1451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-03 | EE@2004-01-02 | EE | 0.20370 | 13.5% | 2.7580% | 42.3% |  |
| 2015-10-22 | ENTA@2013-03-21 | ENTA | 0.05773 | -40.6% | -2.3452% | -36.0% |  |
| 2013-11-27 | BRLI@2004-01-02 | BRLI | 0.10769 | -21.7% | -2.3349% | -35.8% |  |
| 2014-01-13 | AREX@2007-11-08 | AREX | 0.34365 | -6.6% | -2.2771% | -35.0% |  |
| 2012-09-17 | GLUU@2007-03-22 | GLUU | 0.29602 | 7.6% | 2.2633% | 34.7% |  |
| 2018-11-28 | HCC@2017-04-13 | HCC | 0.38092 | 5.9% | 2.2588% | 34.7% |  |
| 2019-01-15 | ARCH@2016-10-05 | ARCH | 0.39279 | -5.7% | -2.2357% | -34.3% |  |
| 2020-04-27 | ABM@2004-01-02 | ABM | 0.42448 | 4.6% | 1.9343% | 29.7% |  |
| 2012-09-06 | AREX@2007-11-08 | AREX | 0.25628 | 7.5% | 1.9126% | 29.4% |  |
| 2018-08-02 | WIFI@2011-05-04 | WIFI | 0.04555 | 41.5% | 1.8909% | 29.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.07 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **72,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
