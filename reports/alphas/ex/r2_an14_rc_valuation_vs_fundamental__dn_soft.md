# r2_an14_rc_valuation_vs_fundamental__dn_soft

Soft downgrades: new target still above the price (U > 0.1), short leg against every other universe name at 0 (ungated rank), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.19** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.49 / -0.54 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.19 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 547% / 14% / 118% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 86% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.19 | -0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.37 | -0.29 |
| residual Sharpe after momentum and reversal | -0.49 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.19 | -0.13 |
| rank IC x 100 | 0.03 | -0.02 |
| IC t-stat | 0.25 | -0.16 |
| P&L t-stat, gross, unsmoothed | -1.18 | -0.92 |
| Sharpe, gross, best-net half-life | -0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.19 | **-0.49** | 0.18 | 0.02 | 0.27 |
| unsmoothed (h0) | -0.37 | -0.54 | 0.12 | 0.00 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.00 | 0.23 | -0.07 | 0.07 | -0.16 | 0.50 | -0.09 | 0.34 | -0.06 | -0.28 | -0.29 | -0.28 | -0.28 | 0.22 | 0.40 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.37 | -1.76% | 0.92% | 7.3% |
| 2 | -0.93 | -0.34 | -1.46% | 0.69% | 5.4% |
| 5 | -0.83 | -0.29 | -1.29% | 0.60% | 4.8% |
| 10 | -0.78 | -0.26 | -1.18% | 0.53% | 4.2% |
| 20 | -0.72 | -0.24 | -1.07% | 0.46% | 3.7% |
| 40 | -0.62 | -0.20 | -0.94% | 0.39% | 3.1% |
| 60 | -0.58 | -0.19 | -0.90% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.01 | 0.02 | 0.04 | 0.06 | 0.10 | 0.07 | 0.08 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 | 0.01 | -0.00 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.82 | -1.24 | -0.59 | -1.43 | -0.82 | -1.24 |
| 2013 | -0.03 | 0.55 | 0.06 | 2.17 | 1.18 | 0.55 | 0.06 |
| 2014 | 0.24 | 1.62 | 1.18 | 0.89 | 0.03 | 1.62 | 1.18 |
| 2015 | -0.39 | 0.51 | 0.12 | 0.44 | -0.41 | 0.51 | 0.12 |
| 2016 | -0.02 | -1.39 | -1.75 | -1.32 | -2.06 | -1.39 | -1.75 |
| 2017 | 0.74 | 1.34 | 0.91 | 0.75 | -0.23 | 1.34 | 0.91 |
| 2018 | 0.08 | -2.31 | -2.74 | -3.22 | -4.10 | -2.31 | -2.74 |
| 2019 | 0.37 | -1.00 | -1.49 | -0.23 | -1.10 | -1.00 | -1.49 |
| 2020 | 0.25 | -0.79 | -1.13 | -1.63 | -2.17 | -0.79 | -1.13 |
| 2021 | -0.53 | 0.69 | 0.37 | 0.09 | -0.44 | 0.69 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.19

- Top 1% of name-days: 547% of the gross P&L (14% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.28% against -0.29%).
- Against the market: long side -0.17% a year (Sharpe -0.20), short side -0.16% (Sharpe -0.13; positive = its names lagged the market); long share 51%. Raw: long 7.71%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 0.44% | 0.44 | 0.25 |
| mid | 45% | -0.13% | -0.15 | 0.33 |
| high | 206% | -0.60% | -0.45 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.082% | 28.2% | 2328 |
| TSLA@2010-06-29 | TSLA | -0.063% | 21.5% | 2517 |
| WLL@2004-01-02 | WLL | 0.057% | -19.6% | 2077 |
| APHA@2018-11-02 |  | -0.057% | 19.5% | 143 |
| PACB@2010-10-27 | PACB | -0.057% | 19.5% | 881 |
| W@2014-10-02 | W | -0.051% | 17.4% | 1574 |
| BLNK@2018-02-14 | BLNK | -0.050% | 17.1% | 336 |
| SOLR@2008-07-24 |  | 0.045% | -15.3% | 506 |
| FCEL@2004-01-02 | FCEL | -0.044% | 15.2% | 273 |
| KBH@2004-01-02 | KBH | -0.042% | 14.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00349 | 199.7% | -0.6972% | 24.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00480 | 85.8% | -0.4122% | 14.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00154 | 140.1% | 0.2154% | -7.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00210 | -92.8% | 0.1951% | -6.7% | yes |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | -0.00359 | 47.5% | -0.1702% | 5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1650% | 5.7% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | -0.00479 | 32.4% | -0.1553% | 5.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1504% | -5.2% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.00412 | -35.8% | 0.1476% | -5.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1468% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 421% of the gross P&L (18% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.54% against -0.59%).
- Against the market: long side -0.20% a year (Sharpe -0.20), short side -0.38% (Sharpe -0.23; positive = its names lagged the market); long share 35%. Raw: long 7.66%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 0.12% | 0.12 | 0.22 |
| mid | 55% | -0.33% | -0.35 | 0.32 |
| high | 64% | -0.38% | -0.30 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.070% | 11.8% | 2328 |
| GME@2004-01-02 | GME | -0.058% | 9.9% | 2285 |
| EIDX@2018-06-20 |  | -0.058% | 9.8% | 356 |
| IPOA@2017-09-29 | SPCE | 0.055% | -9.3% | 545 |
| TLRY@2018-07-19 | TLRY | 0.053% | -9.0% | 588 |
| SOLR@2008-07-24 |  | 0.053% | -8.9% | 506 |
| XEC@2004-01-02 |  | 0.044% | -7.5% | 2475 |
| WLL@2004-01-02 | WLL | 0.043% | -7.3% | 2077 |
| IRTC@2016-10-20 | IRTC | 0.043% | -7.3% | 1048 |
| AEOS@2004-01-02 | AEO | 0.042% | -7.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00193 | 199.7% | -0.3862% | 6.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00415 | 85.8% | -0.3562% | 6.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00289 | 108.3% | -0.3126% | 5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00305 | 97.6% | -0.2982% | 5.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00338 | 83.4% | -0.2815% | 4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00295 | -92.8% | 0.2736% | -4.6% | yes |
| 2012-05-31 | END@2004-06-15 | END | -0.00352 | 70.5% | -0.2478% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00171 | 134.8% | -0.2305% | 3.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | -0.00278 | 82.0% | -0.2276% | 3.8% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00499 | 44.1% | -0.2197% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.26 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **89,525**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
