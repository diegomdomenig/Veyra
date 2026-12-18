# r2_ma21_release_morning_gap__o1530

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: the catalogue's main orthogonal to the stock's residual move to 15:30 instead of e_on, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.05 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.18 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 217% / 13% / 108% |
| rank IC (1 session ahead), mean | -0.0041 |
| IC information ratio, annualised | -1.73 |
| IC t-stat (Newey-West, 10 lags) | -2.76 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.10 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.38 | -0.29 |
| residual Sharpe after momentum and reversal | 0.05 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | -0.08 |
| rank IC x 100 | -0.41 | -0.55 |
| IC t-stat | -2.76 | -2.76 |
| P&L t-stat, gross, unsmoothed | -1.39 | -1.12 |
| Sharpe, gross, best-net half-life | 0.14 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.53 |
| best-net half-life | 40 | 40 |
| style R² | 0.21 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.16 | **0.05** | 0.09 | 0.00 | 0.08 |
| unsmoothed (h0) | -0.38 | -0.37 | -0.02 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | 0.19 | -0.02 | 0.06 | -0.01 | 0.27 | 0.03 | 0.22 | -0.01 | -0.22 | -0.24 | -0.28 | -0.21 | 0.22 | 0.21 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.53 | -0.38 | -4.54% | 4.23% | 33.6% |
| 2 | -2.86 | -0.44 | -3.76% | 3.04% | 24.2% |
| 5 | -1.88 | -0.36 | -2.94% | 2.16% | 17.1% |
| 10 | -0.83 | 0.04 | -1.19% | 1.00% | 7.9% |
| 20 | -0.54 | 0.16 | -0.76% | 0.74% | 5.9% |
| 40 | -0.46 | 0.14 | -0.65% | 0.59% | 4.7% |
| 60 | -0.51 | 0.05 | -0.71% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.41 | -0.30 | -0.16 | 0.13 | -0.16 | -0.19 | 0.08 | 0.20 | 0.16 | -0.13 | -0.21 | 0.08 | -0.17 | -0.20 | 0.10 | 0.06 | -0.12 | 0.18 | 0.19 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.65 | -0.48 | 0.09 | -7.72 | 0.77 | -0.22 |
| 2013 | 0.02 | 0.90 | -0.07 | -0.92 | -7.47 | 0.64 | -0.20 |
| 2014 | -0.36 | -0.02 | -1.11 | 0.26 | -8.04 | 0.05 | -0.97 |
| 2015 | -0.40 | 0.49 | -0.25 | -0.94 | -7.82 | 0.29 | -0.38 |
| 2016 | -1.18 | -0.12 | -1.18 | -0.80 | -6.69 | -0.50 | -1.36 |
| 2017 | -0.66 | 0.32 | -0.68 | -1.13 | -6.98 | -0.53 | -1.38 |
| 2018 | 0.36 | 1.39 | 0.70 | 0.19 | -7.24 | 1.38 | 0.76 |
| 2019 | -0.78 | 0.58 | -0.30 | -1.48 | -6.97 | 0.17 | -0.51 |
| 2020 | -0.85 | 1.14 | 0.78 | -0.35 | -3.03 | 1.34 | 1.02 |
| 2021 | -0.16 | -2.41 | -2.92 | 0.21 | -4.65 | -2.08 | -2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.16

- Top 1% of name-days: 217% of the gross P&L (13% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.26% against 0.23%).
- Against the market: long side 0.60% a year (Sharpe 0.61), short side -0.39% (Sharpe -0.33; positive = its names lagged the market); long share 282%. Raw: long 8.48%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.13% | 0.13 | 0.30 |
| mid | -163% | -0.37% | -0.41 | 0.33 |
| high | 204% | 0.46% | 0.44 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTEN@2004-01-02 | PTEN | -0.070% | -30.9% | 2094 |
| ABD@2005-08-17 | ACCO | 0.064% | 28.2% | 2450 |
| HERO@2005-10-27 | HERO | 0.064% | 28.2% | 327 |
| OPK@2007-06-13 | OPK | 0.059% | 26.3% | 1223 |
| ARRY@2004-01-02 |  | 0.058% | 25.5% | 902 |
| LPI@2011-12-15 | LPI | 0.053% | 23.5% | 1277 |
| EXEL@2004-01-02 | EXEL | 0.045% | 20.1% | 1629 |
| CDE@2004-01-02 | CDE | 0.045% | 20.0% | 1959 |
| GME@2004-01-02 | GME | -0.038% | -16.7% | 2278 |
| ROCK@2004-01-02 | ROCK | -0.036% | -15.8% | 1506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01702 | -14.7% | -0.2501% | -11.1% |  |
| 2016-11-11 | GORO@2010-08-30 | GORO | 0.01531 | -14.2% | -0.2179% | -9.7% |  |
| 2016-12-15 | PIR@2004-01-02 | PIR | 0.00633 | 32.3% | 0.2042% | 9.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00195 | 95.9% | -0.1869% | -8.3% |  |
| 2019-08-07 | LC@2014-12-11 | LC | -0.01328 | 14.0% | -0.1859% | -8.2% |  |
| 2013-10-18 | VNDA@2006-04-12 | VNDA | -0.01034 | -17.6% | 0.1818% | 8.1% |  |
| 2020-08-27 | OPK@2007-06-13 | OPK | -0.00978 | -17.7% | 0.1727% | 7.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1680% | 7.5% |  |
| 2016-02-18 | ROCK@2004-01-02 | ROCK | -0.00662 | 25.1% | -0.1661% | -7.4% |  |
| 2012-04-23 | CEDC@2004-01-02 | CEDC | 0.01129 | 14.1% | 0.1594% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: -25% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -0.22% against -0.26%).
- Against the market: long side -0.16% a year (Sharpe -0.31), short side -0.10% (Sharpe -0.20; positive = its names lagged the market); long share 61%. Raw: long 0.84%, short -1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.01% | -0.01 | 0.06 |
| mid | 63% | -0.17% | -0.39 | 0.06 |
| high | 34% | -0.09% | -0.15 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MYOK@2015-10-29 | MYOK | -0.015% | 5.6% | 98 |
| INSM@2004-01-02 | INSM | -0.014% | 5.4% | 334 |
| SM@2004-01-02 | SM | -0.014% | 5.4% | 436 |
| RRGB@2004-01-02 | RRGB | 0.012% | -4.7% | 479 |
| HIIQ@2013-02-08 | BFYT | 0.012% | -4.5% | 89 |
| OXY@2004-01-02 | OXY | 0.012% | -4.4% | 479 |
| GIII@2004-01-02 | GIII | -0.011% | 4.3% | 479 |
| ALDR@2014-05-08 | ALDR | -0.011% | 4.2% | 140 |
| IMMU@2004-01-02 | IMMU | -0.011% | 4.2% | 119 |
| OKE@2004-01-02 | OKE | 0.011% | -4.1% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | 5.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00098 | 114.4% | 0.1124% | -4.3% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00111 | 83.9% | -0.0934% | 3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00079 | 112.4% | -0.0887% | 3.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00086 | 99.8% | -0.0860% | 3.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00124 | -64.1% | -0.0798% | 3.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00121 | -61.3% | -0.0741% | 2.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00099 | 69.6% | 0.0687% | -2.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00113 | 57.8% | -0.0654% | 2.5% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00106 | 58.6% | -0.0624% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.40 | -0.91 |

## Trials

Trials in this window, every evaluation counted: **41,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
