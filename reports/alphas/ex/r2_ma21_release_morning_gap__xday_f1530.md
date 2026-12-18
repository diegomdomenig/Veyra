# r2_ma21_release_morning_gap__xday_f1530

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: event exposure fitted on the event day's full-day TLT return (not its overnight part) x TLT's move to 15:30, orthogonal to the move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.44 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.52 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 12% / -4% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.06 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.10 | -0.18 |
| residual Sharpe after momentum and reversal | 0.44 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.12 |
| rank IC x 100 | -0.00 | -0.12 |
| IC t-stat | -0.02 | -0.64 |
| P&L t-stat, gross, unsmoothed | 0.32 | -0.60 |
| Sharpe, gross, best-net half-life | 0.39 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.20 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.47 | **0.44** | 0.08 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.10 | 0.13 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.19 | 0.16 | 0.03 | -0.00 | 0.05 | 0.26 | 0.08 | 0.23 | 0.01 | -0.19 | -0.26 | -0.25 | -0.23 | 0.20 | 0.20 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.86 | 0.10 | -4.17% | 4.18% | 33.2% |
| 2 | -3.05 | -0.33 | -3.63% | 3.10% | 24.6% |
| 5 | -1.85 | -0.19 | -2.77% | 2.27% | 18.0% |
| 10 | -0.52 | 0.35 | -0.75% | 1.01% | 8.0% |
| 20 | -0.22 | 0.47 | -0.30% | 0.70% | 5.6% |
| 40 | -0.17 | 0.39 | -0.23% | 0.51% | 4.1% |
| 60 | -0.20 | 0.31 | -0.28% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.04 | 0.00 | -0.34 | -0.17 | -0.10 | -0.00 | 0.25 | 0.17 | 0.07 | 0.16 | -0.03 | -0.12 | -0.40 | -0.01 | 0.08 | -0.17 | 0.01 | -0.34 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.11 | -0.73 | 0.20 | -7.00 | -0.05 | -0.74 |
| 2013 | 0.54 | 0.72 | -0.37 | 1.05 | -6.99 | 0.96 | 0.10 |
| 2014 | 0.37 | -0.14 | -0.88 | 0.95 | -7.94 | -0.13 | -0.81 |
| 2015 | -0.47 | 0.48 | -0.20 | -1.33 | -8.68 | 0.52 | -0.06 |
| 2016 | -1.04 | -0.17 | -0.87 | -1.28 | -6.70 | -0.50 | -1.05 |
| 2017 | -0.41 | -0.85 | -1.84 | -1.33 | -6.88 | -1.06 | -1.80 |
| 2018 | 0.21 | 1.29 | 0.76 | 0.31 | -7.11 | 1.30 | 0.82 |
| 2019 | 0.32 | -0.06 | -0.80 | 0.58 | -6.37 | -0.56 | -1.11 |
| 2020 | 0.37 | 3.21 | 2.65 | 0.67 | -2.72 | 3.15 | 2.73 |
| 2021 | -0.23 | -0.86 | -1.47 | 0.28 | -5.92 | -1.06 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.47

- Top 1% of name-days: 72% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.70% against 0.65%).
- Against the market: long side 0.69% a year (Sharpe 0.69), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 108%. Raw: long 8.56%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.12% | 0.16 | 0.31 |
| mid | 29% | 0.19% | 0.23 | 0.33 |
| high | 53% | 0.34% | 0.36 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.140% | -21.6% | 2278 |
| DVAX@2004-02-19 | DVAX | 0.062% | 9.6% | 994 |
| OPK@2007-06-13 | OPK | 0.060% | 9.3% | 1223 |
| OSTK@2004-01-02 | OSTK | 0.044% | 6.8% | 2178 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 6.7% | 2326 |
| TDSC@2004-01-02 | DDD | 0.042% | 6.5% | 2273 |
| NIHD@2004-01-02 | NIHD | -0.036% | -5.6% | 418 |
| CLNE@2007-05-25 | CLNE | -0.036% | -5.5% | 1128 |
| LC@2014-12-11 | LC | -0.035% | -5.4% | 541 |
| AMRS@2010-09-28 | AMRS | -0.033% | -5.1% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.01290 | 37.8% | -0.4873% | -7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00258 | 134.8% | -0.3474% | -5.4% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | -0.01544 | -19.5% | 0.3006% | 4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00276 | 103.9% | -0.2866% | -4.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00285 | 95.9% | -0.2738% | -4.2% |  |
| 2013-02-11 | SPWRA@2008-09-30 | SPWR | 0.01404 | 19.0% | 0.2673% | 4.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2388% | -3.7% |  |
| 2013-02-14 | SPWRA@2008-09-30 | SPWR | 0.01030 | 22.4% | 0.2308% | 3.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00241 | 95.2% | -0.2296% | -3.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00337 | 67.9% | -0.2287% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 191% of the gross P&L (12% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.08% against 0.06%).
- Against the market: long side -0.05% a year (Sharpe -0.12), short side 0.11% (Sharpe 0.22; positive = its names lagged the market); long share -94%. Raw: long 0.95%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.00% | -0.01 | 0.06 |
| mid | -32% | -0.02% | -0.06 | 0.06 |
| high | 137% | 0.08% | 0.17 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.029% | -49.7% | 436 |
| MTDR@2012-02-02 | MTDR | -0.017% | -28.9% | 321 |
| HAL@2004-01-02 | HAL | 0.014% | 25.0% | 479 |
| VRTX@2004-01-02 | VRTX | -0.014% | -25.0% | 479 |
| PTEN@2004-01-02 | PTEN | -0.013% | -23.0% | 395 |
| HBHC@2004-01-02 | HWC | -0.013% | -22.9% | 479 |
| BCC@2013-02-06 | BCC | 0.013% | 22.0% | 287 |
| GME@2004-01-02 | GME | -0.012% | -21.1% | 432 |
| LEAP@2005-06-29 |  | 0.012% | 20.8% | 104 |
| MTH@2004-01-02 | MTH | 0.011% | 19.4% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1279% | -22.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1105% | 19.1% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00160 | -61.3% | -0.0977% | -16.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00072 | 114.4% | 0.0826% | 14.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00120 | -64.1% | -0.0772% | -13.3% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00121 | 60.8% | 0.0734% | 12.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00092 | -75.9% | -0.0698% | -12.1% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00125 | 55.5% | 0.0694% | 12.0% |  |
| 2020-03-18 | PVAC@2016-12-28 | PVAC | -0.00136 | -48.6% | 0.0660% | 11.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00117 | 55.4% | -0.0647% | -11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | -0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **41,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
