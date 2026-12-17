# r2_pa3_voltime_resid_s__sflip_rev

Control for __sflip: the mirror in the less liquid half, trading time in the more liquid half.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.12 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.41 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.90% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.29 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.09 | 1.05 |
| residual Sharpe after momentum and reversal | 1.12 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.41 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 2.01 | 2.05 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.94 |
| Sharpe, gross, best-net half-life | 1.19 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.31 |
| best-net half-life | 10 | 10 |
| style R² | 0.19 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.29 | **1.12** | -0.03 | 0.15 | 0.17 |
| unsmoothed (h0) | 1.09 | 0.82 | 0.00 | 0.21 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | -0.05 | -0.06 | 0.02 | 0.11 | -0.11 | -0.33 | -0.00 | -0.16 | 0.07 | 0.15 | 0.11 | 0.04 | -0.04 | 0.19 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.73 | 1.09 | -2.64% | 4.07% | 32.3% |
| 2 | -0.24 | 1.27 | -0.34% | 1.90% | 15.1% |
| 5 | 0.11 | 1.29 | 0.15% | 1.38% | 10.9% |
| 10 | 0.19 | 1.19 | 0.26% | 1.14% | 9.0% |
| 20 | 0.16 | 1.00 | 0.23% | 0.97% | 7.7% |
| 40 | 0.05 | 0.74 | 0.07% | 0.85% | 6.7% |
| 60 | -0.02 | 0.59 | -0.03% | 0.79% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.19 | 0.18 | 0.17 | 0.15 | 0.15 | 0.15 | 0.13 | 0.13 | 0.13 | 0.10 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.01 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.19 | -0.19 | 1.32 | -2.70 | 1.45 | 0.34 |
| 2013 | 0.37 | 1.24 | -0.66 | 2.02 | -2.88 | 1.07 | -0.53 |
| 2014 | 0.19 | 0.03 | -1.39 | 0.59 | -3.05 | -0.65 | -1.79 |
| 2015 | 0.10 | 1.04 | -0.37 | 1.48 | -2.35 | 0.39 | -0.78 |
| 2016 | -0.07 | 0.79 | -0.46 | -0.11 | -3.26 | 0.87 | -0.24 |
| 2017 | 0.31 | 2.24 | 0.65 | 1.10 | -3.24 | 2.73 | 1.40 |
| 2018 | 0.25 | 1.29 | -0.03 | 2.21 | -1.11 | 0.51 | -0.61 |
| 2019 | -0.34 | -0.02 | -1.50 | -0.77 | -4.61 | 0.60 | -0.60 |
| 2020 | 0.35 | 1.86 | 1.18 | 1.50 | 0.08 | 1.89 | 1.30 |
| 2021 | 0.16 | 2.87 | 1.85 | 1.96 | -0.47 | 2.65 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.29

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 1.88% against 1.78%).
- Against the market: long side 0.80% a year (Sharpe 1.06), short side 0.98% (Sharpe 1.31; positive = its names lagged the market); long share 45%. Raw: long 8.65%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.48% | 0.52 | 0.34 |
| mid | 40% | 0.71% | 0.93 | 0.33 |
| high | 33% | 0.59% | 0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.031% | 1.7% | 2064 |
| INSM@2004-01-02 | INSM | 0.027% | 1.5% | 2055 |
| HRTX@2014-01-23 | HRTX | 0.026% | 1.5% | 1616 |
| GME@2004-01-02 | GME | 0.025% | 1.4% | 2285 |
| TLRY@2018-07-19 | TLRY | 0.025% | 1.4% | 588 |
| ASGN@2004-01-02 | ASGN | -0.025% | -1.4% | 2412 |
| SMTC@2004-01-02 | SMTC | 0.024% | 1.4% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.023% | 1.3% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.023% | 1.3% | 2517 |
| PCR@2004-01-02 | TPC | 0.023% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2685% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00109 | 193.5% | -0.2106% | -1.2% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00069 | 229.0% | -0.1579% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1552% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1111% | -0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00096 | 114.4% | -0.1098% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1082% | -0.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00097 | 110.5% | 0.1075% | 0.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00134 | 78.7% | -0.1053% | -0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1051% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.09

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.77% against 1.67%).
- Against the market: long side 0.73% a year (Sharpe 0.90), short side 0.94% (Sharpe 1.13; positive = its names lagged the market); long share 44%. Raw: long 8.59%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.74% | 0.80 | 0.34 |
| mid | 21% | 0.35% | 0.43 | 0.33 |
| high | 35% | 0.58% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.039% | 2.3% | 2032 |
| ASGN@2004-01-02 | ASGN | -0.032% | -1.9% | 2389 |
| VECO@2004-01-02 | VECO | 0.031% | 1.9% | 2493 |
| TK@2004-01-02 | TK | -0.030% | -1.8% | 1698 |
| LL@2007-11-09 | LL | 0.030% | 1.8% | 2024 |
| BOOT@2014-10-30 | BOOT | -0.028% | -1.7% | 1455 |
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.7% | 2324 |
| PVAC@2016-12-28 | PVAC | 0.027% | 1.6% | 437 |
| TRIL@2014-12-19 | TRIL | 0.027% | 1.6% | 209 |
| SGMO@2004-01-02 | SGMO | 0.024% | 1.5% | 1772 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00080 | 281.1% | -0.2245% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1793% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1726% | -1.0% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00088 | 188.8% | 0.1654% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1518% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1275% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00073 | 171.6% | 0.1245% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00082 | 151.2% | 0.1238% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1207% | 0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00098 | 114.4% | -0.1115% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.02 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **3,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
