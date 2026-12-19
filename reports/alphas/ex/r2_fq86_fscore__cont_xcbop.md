# r2_fq86_fscore__cont_xcbop

Doubt test of __cont: its rank less the fit on the rank of CBOP / A_lag (FQ2a).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1376% / 12% / -121% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 5.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.19 |
| residual Sharpe after momentum and reversal | -0.30 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.10 |
| rank IC x 100 | 0.45 | 0.48 |
| IC t-stat | 5.83 | 5.51 |
| P&L t-stat, gross, unsmoothed | -0.20 | -0.62 |
| Sharpe, gross, best-net half-life | -0.06 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.54 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **-0.30** | 0.18 | 0.00 | 0.27 |
| unsmoothed (h0) | -0.06 | -0.30 | 0.18 | 0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.03 | -0.00 | -0.02 | -0.05 | 0.46 | -0.02 | 0.13 | 0.18 | -0.13 | -0.13 | 0.14 | -0.08 | 0.24 | 0.35 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.06 | -0.79% | 0.44% | 3.5% |
| 2 | -0.50 | -0.12 | -0.80% | 0.37% | 2.9% |
| 5 | -0.53 | -0.15 | -0.83% | 0.34% | 2.7% |
| 10 | -0.53 | -0.17 | -0.83% | 0.32% | 2.6% |
| 20 | -0.56 | -0.20 | -0.85% | 0.31% | 2.4% |
| 40 | -0.55 | -0.20 | -0.83% | 0.29% | 2.3% |
| 60 | -0.57 | -0.21 | -0.85% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.43 | 0.41 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.36 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.32 | 0.32 | 0.32 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.69 | -1.28 | -0.69 | -1.28 | -0.69 | -1.28 |
| 2013 | 0.50 | 0.12 | -0.50 | 0.12 | -0.50 | 0.12 | -0.50 |
| 2014 | 0.81 | 1.51 | 0.91 | 1.51 | 0.91 | 1.51 | 0.91 |
| 2015 | 0.77 | 0.29 | -0.14 | 0.29 | -0.14 | 0.29 | -0.14 |
| 2016 | 0.19 | -1.15 | -1.57 | -1.15 | -1.57 | -1.15 | -1.57 |
| 2017 | 0.87 | 0.92 | 0.50 | 0.92 | 0.50 | 0.92 | 0.50 |
| 2018 | 0.46 | 0.01 | -0.40 | 0.01 | -0.40 | 0.01 | -0.40 |
| 2019 | -0.18 | -2.05 | -2.52 | -2.05 | -2.52 | -2.05 | -2.52 |
| 2020 | -0.02 | -0.69 | -1.01 | -0.69 | -1.01 | -0.69 | -1.01 |
| 2021 | 0.72 | 1.58 | 1.19 | 1.58 | 1.19 | 1.58 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: 1376% of the gross P&L (12% of the absolute contributions); top 10 names: -121%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.06% against -0.10%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side -0.30% (Sharpe -0.23; positive = its names lagged the market); long share -186%. Raw: long 8.07%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 175% | -0.17% | -0.20 | 0.32 |
| mid | -322% | 0.31% | 0.34 | 0.33 |
| high | 247% | -0.23% | -0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.066% | -69.4% | 2412 |
| SPWRA@2008-09-30 | SPWR | 0.060% | -63.6% | 2331 |
| NFLX@2004-01-02 | NFLX | -0.055% | 58.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.052% | -54.4% | 2398 |
| REGN@2004-01-02 | REGN | -0.042% | 43.9% | 2517 |
| X@2004-01-02 | X | -0.041% | 43.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.039% | -40.7% | 705 |
| AVII@2004-01-02 | SRPT | -0.037% | 39.1% | 2328 |
| BE@2018-07-25 | BE | 0.037% | -38.7% | 537 |
| TNDM@2013-11-14 | TNDM | 0.037% | -38.5% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00134 | 199.7% | -0.2682% | 28.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00154 | 168.1% | 0.2589% | -27.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00179 | -92.8% | 0.1659% | -17.5% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 130.4% | -0.1494% | 15.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1388% | 14.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00208 | 66.2% | 0.1376% | -14.5% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00244 | -48.6% | -0.1186% | 12.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00144 | 81.1% | -0.1168% | 12.3% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00208 | 55.4% | 0.1150% | -12.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00123 | 91.1% | 0.1116% | -11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.61 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **83,855**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
