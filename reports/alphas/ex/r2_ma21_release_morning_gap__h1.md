# r2_ma21_release_morning_gap__h1

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: the catalogue's main held 1 session (the decision only).

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.01 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.15 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 292% / 12% / 187% |
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -1.65 |
| IC t-stat (Newey-West, 10 lags) | -2.62 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | -0.12 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.35 | -0.28 |
| residual Sharpe after momentum and reversal | 0.01 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | -0.09 |
| rank IC x 100 | -0.39 | -0.55 |
| IC t-stat | -2.62 | -2.70 |
| P&L t-stat, gross, unsmoothed | -1.24 | -1.10 |
| Sharpe, gross, best-net half-life | 0.12 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.54 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.12 | **0.01** | 0.09 | 0.00 | 0.09 |
| unsmoothed (h0) | -0.35 | -0.34 | -0.02 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.18 | 0.18 | -0.01 | 0.06 | -0.02 | 0.28 | 0.04 | 0.22 | 0.00 | -0.22 | -0.25 | -0.28 | -0.21 | 0.22 | 0.21 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.51 | -0.35 | -4.52% | 4.23% | 33.5% |
| 2 | -2.85 | -0.38 | -3.67% | 3.04% | 24.1% |
| 5 | -1.90 | -0.36 | -2.92% | 2.16% | 17.2% |
| 10 | -0.86 | 0.01 | -1.24% | 1.00% | 7.9% |
| 20 | -0.58 | 0.12 | -0.82% | 0.74% | 5.9% |
| 40 | -0.48 | 0.12 | -0.67% | 0.59% | 4.7% |
| 60 | -0.50 | 0.05 | -0.71% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.33 | -0.17 | 0.14 | -0.16 | -0.22 | 0.03 | 0.27 | 0.17 | -0.09 | -0.25 | 0.10 | -0.19 | -0.22 | 0.10 | 0.06 | -0.14 | 0.18 | 0.21 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.53 | -0.62 | 0.26 | -7.68 | 0.78 | -0.23 |
| 2013 | 0.06 | 0.91 | -0.06 | -0.72 | -7.44 | 0.65 | -0.20 |
| 2014 | -0.29 | -0.01 | -1.11 | 0.36 | -7.98 | 0.09 | -0.95 |
| 2015 | -0.41 | 0.29 | -0.47 | -0.73 | -7.84 | 0.12 | -0.56 |
| 2016 | -1.21 | -0.24 | -1.32 | -0.97 | -6.84 | -0.60 | -1.47 |
| 2017 | -0.71 | 0.07 | -0.92 | -1.16 | -6.90 | -0.73 | -1.57 |
| 2018 | 0.38 | 1.27 | 0.59 | 0.25 | -7.17 | 1.21 | 0.61 |
| 2019 | -0.72 | 0.66 | -0.23 | -1.38 | -6.93 | 0.34 | -0.34 |
| 2020 | -0.86 | 1.10 | 0.74 | -0.45 | -3.13 | 1.31 | 0.99 |
| 2021 | -0.15 | -2.26 | -2.77 | 0.33 | -4.47 | -1.96 | -2.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.12

- Top 1% of name-days: 292% of the gross P&L (12% of the absolute contributions); top 10 names: 187%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.20% against 0.17%).
- Against the market: long side 0.52% a year (Sharpe 0.52), short side -0.36% (Sharpe -0.30; positive = its names lagged the market); long share 329%. Raw: long 8.39%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.09% | 0.09 | 0.31 |
| mid | -204% | -0.35% | -0.39 | 0.33 |
| high | 250% | 0.43% | 0.42 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | -0.069% | -40.1% | 2094 |
| ARRY@2004-01-02 |  | 0.067% | 39.3% | 902 |
| ABD@2005-08-17 | ACCO | 0.063% | 36.6% | 2450 |
| HERO@2005-10-27 | HERO | 0.060% | 34.9% | 327 |
| OPK@2007-06-13 | OPK | 0.057% | 33.3% | 1223 |
| LPI@2011-12-15 | LPI | 0.053% | 31.0% | 1277 |
| EXEL@2004-01-02 | EXEL | 0.047% | 27.4% | 1644 |
| CDE@2004-01-02 | CDE | 0.043% | 24.8% | 1959 |
| ROCK@2004-01-02 | ROCK | -0.035% | -20.5% | 1506 |
| OSTK@2004-01-02 | OSTK | 0.035% | 20.5% | 2178 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01579 | -14.7% | -0.2320% | -13.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00214 | 95.9% | -0.2055% | -12.0% |  |
| 2016-12-15 | PIR@2004-01-02 | PIR | 0.00587 | 32.3% | 0.1893% | 11.0% |  |
| 2019-08-07 | LC@2014-12-11 | LC | -0.01308 | 14.0% | -0.1832% | -10.7% |  |
| 2013-10-18 | VNDA@2006-04-12 | VNDA | -0.01025 | -17.6% | 0.1801% | 10.5% |  |
| 2020-08-27 | OPK@2007-06-13 | OPK | -0.00962 | -17.7% | 0.1698% | 9.9% |  |
| 2012-04-23 | CEDC@2004-01-02 | CEDC | 0.01169 | 14.1% | 0.1650% | 9.6% |  |
| 2016-11-11 | GORO@2010-08-30 | GORO | 0.01140 | -14.2% | -0.1622% | -9.5% |  |
| 2016-02-18 | ROCK@2004-01-02 | ROCK | -0.00643 | 25.1% | -0.1613% | -9.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00102 | 146.0% | 0.1490% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: -29% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.20% against -0.24%).
- Against the market: long side -0.17% a year (Sharpe -0.32), short side -0.08% (Sharpe -0.15; positive = its names lagged the market); long share 68%. Raw: long 0.84%, short -1.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | -0.01% | -0.02 | 0.06 |
| mid | 61% | -0.15% | -0.34 | 0.06 |
| high | 35% | -0.09% | -0.15 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYOK@2015-10-29 |  | -0.014% | 5.9% | 99 |
| INSM@2004-01-02 | INSM | -0.014% | 5.8% | 334 |
| IMMU@2004-01-02 | IMMU | -0.014% | 5.7% | 119 |
| RRGB@2004-01-02 | RRGB | 0.014% | -5.6% | 479 |
| SM@2004-01-02 | SM | -0.011% | 4.7% | 436 |
| OXY@2004-01-02 | OXY | 0.011% | -4.5% | 479 |
| MOH@2004-01-02 | MOH | 0.011% | -4.5% | 479 |
| HIIQ@2013-02-08 | BFYT | 0.011% | -4.4% | 89 |
| TDOC@2015-07-01 | TDOC | 0.011% | -4.4% | 198 |
| OKE@2004-01-02 | OKE | 0.011% | -4.4% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | 5.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00095 | 114.4% | 0.1088% | -4.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00106 | 99.8% | -0.1061% | 4.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00074 | 112.4% | -0.0832% | 3.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00125 | -64.1% | -0.0802% | 3.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00127 | -61.3% | -0.0779% | 3.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00087 | 83.9% | -0.0726% | 3.0% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00096 | 69.6% | 0.0670% | -2.8% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00106 | 57.8% | -0.0615% | 2.5% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00105 | 58.6% | -0.0613% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.38 | -0.89 |

## Trials

Trials in this window, every evaluation counted: **41,428**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
