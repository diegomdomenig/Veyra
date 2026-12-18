# r2_ma21_release_morning_gap__id

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: event exposure (fitted on the event days' full-day TLT return) x TLT's open-to-15:30 move, orthogonal to the move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.26 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.19 | 0.12 |
| residual Sharpe after momentum and reversal | 0.50 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.27 |
| rank IC x 100 | 0.22 | 0.26 |
| IC t-stat | 1.57 | 1.42 |
| P&L t-stat, gross, unsmoothed | 0.62 | 0.39 |
| Sharpe, gross, best-net half-life | 0.38 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.46 | **0.50** | 0.05 | -0.05 | 0.04 |
| unsmoothed (h0) | 0.19 | 0.22 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.16 | 0.17 | 0.04 | -0.01 | 0.00 | 0.25 | 0.10 | 0.23 | 0.02 | -0.20 | -0.26 | -0.27 | -0.23 | 0.21 | 0.21 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.84 | 0.19 | -4.18% | 4.25% | 33.7% |
| 2 | -2.49 | 0.25 | -2.97% | 3.09% | 24.5% |
| 5 | -1.74 | -0.05 | -2.47% | 2.17% | 17.2% |
| 10 | -0.58 | 0.33 | -0.82% | 1.03% | 8.2% |
| 20 | -0.26 | 0.46 | -0.37% | 0.75% | 5.9% |
| 40 | -0.19 | 0.38 | -0.27% | 0.56% | 4.5% |
| 60 | -0.14 | 0.38 | -0.20% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.34 | 0.04 | -0.24 | -0.08 | -0.03 | 0.06 | 0.06 | 0.23 | 0.37 | -0.10 | -0.11 | 0.00 | -0.49 | 0.16 | 0.05 | -0.15 | -0.04 | -0.22 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | -0.01 | -0.65 | 0.73 | -7.01 | -0.39 | -0.90 |
| 2013 | 0.19 | 0.22 | -0.89 | 0.15 | -7.20 | -0.09 | -0.88 |
| 2014 | 0.12 | 0.64 | -0.33 | -0.50 | -8.54 | 0.38 | -0.43 |
| 2015 | -0.25 | 0.00 | -0.91 | -0.79 | -8.76 | 0.64 | -0.05 |
| 2016 | -0.00 | -0.08 | -0.65 | 0.34 | -5.60 | -0.08 | -0.56 |
| 2017 | 0.57 | -0.43 | -1.54 | 0.00 | -6.47 | -0.58 | -1.25 |
| 2018 | -0.02 | 1.34 | 0.60 | 0.49 | -6.87 | 1.11 | 0.57 |
| 2019 | 0.36 | -0.38 | -1.55 | 0.85 | -6.13 | -1.31 | -1.99 |
| 2020 | 0.12 | 2.36 | 1.90 | -0.34 | -3.91 | 2.73 | 2.32 |
| 2021 | 0.66 | -0.26 | -0.74 | 1.28 | -5.23 | -0.17 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.46

- Top 1% of name-days: 64% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.73% against 0.63%).
- Against the market: long side 0.84% a year (Sharpe 0.82), short side -0.22% (Sharpe -0.19; positive = its names lagged the market); long share 136%. Raw: long 8.71%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.21% | -0.27 | 0.31 |
| mid | 66% | 0.41% | 0.48 | 0.33 |
| high | 68% | 0.43% | 0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.161% | -25.6% | 2278 |
| DVAX@2004-02-19 | DVAX | 0.103% | 16.3% | 994 |
| OSTK@2004-01-02 | OSTK | 0.079% | 12.6% | 2178 |
| OPK@2007-06-13 | OPK | 0.073% | 11.6% | 1223 |
| UCTT@2004-03-25 | UCTT | 0.066% | 10.5% | 1192 |
| LC@2014-12-11 | LC | -0.057% | -9.0% | 541 |
| SPWRA@2008-09-30 | SPWR | 0.052% | 8.2% | 2326 |
| AMC@2013-12-18 | AMC | -0.042% | -6.6% | 1152 |
| CLNE@2007-05-25 | CLNE | -0.041% | -6.5% | 1128 |
| VRX@2004-01-02 | BHC | 0.040% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00340 | 134.8% | -0.4587% | -7.3% |  |
| 2021-05-10 | DVAX@2004-02-19 | DVAX | -0.01686 | -19.5% | 0.3282% | 5.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00339 | 92.7% | -0.3142% | -5.0% |  |
| 2013-02-14 | SPWRA@2008-09-30 | SPWR | 0.01044 | 22.4% | 0.2339% | 3.7% |  |
| 2021-05-10 | LC@2014-12-11 | LC | 0.02076 | -11.1% | -0.2306% | -3.7% |  |
| 2021-05-11 | TDSC@2004-01-02 | DDD | -0.00621 | 35.2% | -0.2189% | -3.5% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00565 | 37.8% | -0.2135% | -3.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00337 | -62.9% | -0.2123% | -3.4% |  |
| 2017-04-27 | UCTT@2004-03-25 | UCTT | 0.01453 | 13.1% | 0.1900% | 3.0% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.01125 | -16.7% | -0.1880% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.13% against 0.11%).
- Against the market: long side -0.03% a year (Sharpe -0.06), short side 0.14% (Sharpe 0.28; positive = its names lagged the market); long share -24%. Raw: long 0.98%, short -0.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.03% | -0.08 | 0.06 |
| mid | 63% | 0.07% | 0.22 | 0.06 |
| high | 67% | 0.08% | 0.17 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.022% | -19.2% | 436 |
| MTDR@2012-02-02 | MTDR | -0.016% | -14.2% | 321 |
| PTEN@2004-01-02 | PTEN | -0.015% | -13.2% | 395 |
| INSM@2004-01-02 | INSM | -0.015% | -13.0% | 334 |
| CNK@2007-04-24 | CNK | 0.014% | 12.1% | 479 |
| LEAP@2005-06-29 |  | 0.013% | 11.6% | 104 |
| PENN@2004-01-02 | PENN | 0.013% | 11.1% | 479 |
| AMHC@2004-01-02 | TVTY | -0.012% | -10.9% | 479 |
| VPRT@2005-09-30 | CMPR | 0.012% | 10.4% | 479 |
| NUS@2004-01-02 | NUS | -0.011% | -9.9% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00107 | 119.6% | -0.1279% | -11.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1105% | 9.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00160 | -61.3% | -0.0977% | -8.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00072 | 114.4% | 0.0826% | 7.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00120 | -64.1% | -0.0772% | -6.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00121 | 60.8% | 0.0734% | 6.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00092 | -75.9% | -0.0698% | -6.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00125 | 55.5% | 0.0694% | 6.1% |  |
| 2020-03-18 | PVAC@2016-12-28 | PVAC | -0.00136 | -48.6% | 0.0660% | 5.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00117 | 55.4% | -0.0647% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.47 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **42,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
