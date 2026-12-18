# r2_ma21_release_morning_gap__f1530

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: event exposure x TLT's move to 15:30 (the whole release-day repricing known at the decision), orthogonal to the stock's residual move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.60 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.65 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 12% / 24% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.31 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.22 | 0.16 |
| residual Sharpe after momentum and reversal | 0.60 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.34 |
| rank IC x 100 | -0.01 | -0.12 |
| IC t-stat | -0.06 | -0.57 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.58 |
| Sharpe, gross, best-net half-life | 0.51 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.24 |
| best-net half-life | 40 | 20 |
| style R² | 0.18 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.59 | **0.60** | 0.05 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.22 | 0.24 | -0.03 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.20 | 0.14 | 0.02 | 0.01 | -0.04 | 0.21 | 0.11 | 0.16 | 0.04 | -0.20 | -0.22 | -0.26 | -0.21 | 0.17 | 0.18 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.07 | 0.22 | -4.08% | 4.18% | 33.2% |
| 2 | -2.76 | -0.12 | -3.38% | 3.09% | 24.5% |
| 5 | -1.71 | -0.04 | -2.55% | 2.26% | 18.0% |
| 10 | -0.42 | 0.45 | -0.60% | 0.99% | 7.9% |
| 20 | -0.08 | 0.59 | -0.12% | 0.69% | 5.5% |
| 40 | -0.04 | 0.51 | -0.05% | 0.51% | 4.0% |
| 60 | -0.09 | 0.43 | -0.12% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.01 | -0.21 | -0.24 | -0.01 | 0.06 | 0.24 | 0.25 | 0.17 | -0.06 | 0.16 | -0.14 | -0.41 | 0.32 | -0.03 | 0.11 | 0.26 | -0.25 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.52 | -0.47 | -0.14 | -7.50 | 0.42 | -0.41 |
| 2013 | 0.68 | 0.77 | -0.45 | 1.42 | -7.09 | 0.28 | -0.68 |
| 2014 | 0.52 | 0.26 | -0.46 | 1.66 | -7.33 | 0.34 | -0.33 |
| 2015 | -0.55 | 0.59 | -0.14 | -1.25 | -8.22 | 0.62 | -0.02 |
| 2016 | -0.65 | -0.17 | -0.93 | -0.42 | -6.64 | -0.29 | -0.89 |
| 2017 | -0.63 | -1.67 | -2.69 | -1.67 | -7.02 | -1.68 | -2.48 |
| 2018 | 0.28 | 1.81 | 1.29 | 0.11 | -6.58 | 1.67 | 1.19 |
| 2019 | 0.10 | 0.51 | -0.22 | 0.26 | -6.06 | 0.22 | -0.33 |
| 2020 | 0.35 | 3.07 | 2.58 | 0.91 | -1.79 | 2.80 | 2.42 |
| 2021 | -0.25 | -0.87 | -1.48 | 0.17 | -4.75 | -0.81 | -1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.59

- Top 1% of name-days: 93% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.87% against 0.82%).
- Against the market: long side 0.81% a year (Sharpe 0.82), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 8.69%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.06% | 0.08 | 0.30 |
| mid | 33% | 0.27% | 0.34 | 0.33 |
| high | 60% | 0.49% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.109% | -13.2% | 2278 |
| OPK@2007-06-13 | OPK | 0.071% | 8.6% | 1223 |
| DVAX@2004-02-19 | DVAX | 0.066% | 8.0% | 994 |
| ARRY@2004-01-02 |  | 0.045% | 5.4% | 902 |
| CDE@2004-01-02 | CDE | 0.038% | 4.6% | 1959 |
| SVU@2004-01-02 |  | 0.034% | 4.1% | 1215 |
| MRO@2004-01-02 | MRO | 0.030% | 3.6% | 2451 |
| NVDA@2004-01-02 | NVDA | -0.029% | -3.6% | 2517 |
| ADBE@2004-01-02 | ADBE | 0.028% | 3.4% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.028% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00808 | 37.8% | -0.3053% | -3.7% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | -0.01421 | -19.5% | 0.2767% | 3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00181 | 134.8% | -0.2443% | -3.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00253 | 95.9% | -0.2431% | -3.0% |  |
| 2021-01-11 | APPY@2007-08-28 | RIOT | -0.01573 | -14.9% | 0.2336% | 2.8% |  |
| 2020-08-27 | OPK@2007-06-13 | OPK | -0.01227 | -17.7% | 0.2167% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00227 | 95.2% | -0.2160% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00124 | 171.6% | 0.2129% | 2.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00165 | 103.9% | -0.1714% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00180 | 92.7% | -0.1673% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 111% of the gross P&L (12% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.16% against 0.16%).
- Against the market: long side 0.05% a year (Sharpe 0.09), short side 0.11% (Sharpe 0.22; positive = its names lagged the market); long share 31%. Raw: long 1.05%, short -0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | -0.14% | -0.27 | 0.06 |
| mid | 2% | 0.00% | 0.01 | 0.06 |
| high | 190% | 0.29% | 0.49 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.021% | -13.4% | 436 |
| MYOK@2015-10-29 | MYOK | -0.014% | -8.7% | 98 |
| MTDR@2012-02-02 | MTDR | -0.013% | -8.5% | 321 |
| VRTX@2004-01-02 | VRTX | -0.012% | -7.9% | 479 |
| AMHC@2004-01-02 | TVTY | -0.012% | -7.7% | 479 |
| LEAP@2005-06-29 |  | 0.011% | 7.3% | 104 |
| ALDR@2014-05-08 | ALDR | -0.011% | -7.2% | 140 |
| FAF@2010-06-02 | FAF | 0.011% | 7.1% | 445 |
| OXY@2004-01-02 | OXY | 0.011% | 7.1% | 479 |
| INSM@2004-01-02 | INSM | -0.011% | -6.9% | 334 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00114 | 119.6% | -0.1360% | -8.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00098 | 114.4% | 0.1124% | 7.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00111 | 83.9% | -0.0934% | -6.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00079 | 112.4% | 0.0887% | 5.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00086 | 99.8% | 0.0860% | 5.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00124 | -64.1% | -0.0798% | -5.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00121 | -61.3% | -0.0741% | -4.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00099 | 69.6% | 0.0687% | 4.4% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00113 | 57.8% | -0.0654% | -4.2% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.00106 | 58.6% | -0.0624% | -4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.05 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **41,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
