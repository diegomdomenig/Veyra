# r2_sh79_flow_in_constrained_names__xint

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; the pure interaction: xr(-M_10(a)) * xr(CI), residual of a cross-sectional OLS among members on xr(-M_10(a)) and xr(CI) (inputs winsorised).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.23 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.18 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 16% / 2% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.98 |
| IC t-stat (Newey-West, 10 lags) | -3.09 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.89 |
| annual return, net of 5 bps | -1.46% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.53 | -0.46 |
| residual Sharpe after momentum and reversal | -0.23 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.03 |
| rank IC x 100 | -0.14 | -0.11 |
| IC t-stat | -3.09 | -2.31 |
| P&L t-stat, gross, unsmoothed | -1.86 | -1.56 |
| Sharpe, gross, best-net half-life | -0.30 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.00 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.30 | **-0.23** | -0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.53 | -0.39 | -0.02 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.15 | 0.02 | 0.04 | -0.21 | -0.06 | 0.03 | -0.08 | 0.12 | 0.08 | 0.06 | 0.08 | 0.05 | -0.10 | 0.08 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.57 | -0.53 | -3.73% | 2.93% | 23.2% |
| 2 | -2.68 | -0.68 | -2.84% | 1.87% | 14.8% |
| 5 | -2.28 | -0.69 | -2.49% | 1.48% | 11.8% |
| 10 | -1.91 | -0.64 | -2.21% | 1.22% | 9.7% |
| 20 | -1.59 | -0.58 | -1.98% | 1.01% | 8.0% |
| 40 | -1.23 | -0.42 | -1.67% | 0.85% | 6.7% |
| 60 | -1.00 | -0.30 | -1.46% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.14 | -0.14 | -0.14 | -0.15 | -0.16 | -0.14 | -0.12 | -0.12 | -0.12 | -0.11 | -0.10 | -0.09 | -0.08 | -0.04 | -0.00 | -0.00 | -0.00 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.13 | -0.60 | 0.50 | -3.01 | 0.13 | -0.60 |
| 2013 | -0.07 | -0.75 | -1.66 | -0.17 | -4.27 | -0.75 | -1.66 |
| 2014 | 0.07 | 0.31 | -0.49 | 1.33 | -2.61 | 0.31 | -0.49 |
| 2015 | 0.06 | -2.05 | -2.85 | -0.34 | -3.31 | -2.05 | -2.85 |
| 2016 | -0.11 | 1.52 | 0.73 | -1.73 | -5.24 | 1.52 | 0.73 |
| 2017 | -0.08 | 0.26 | -0.52 | -0.38 | -3.72 | 0.26 | -0.52 |
| 2018 | -0.25 | -0.23 | -1.05 | -0.35 | -3.65 | -0.23 | -1.05 |
| 2019 | -0.40 | -1.10 | -1.80 | -1.56 | -4.40 | -1.10 | -1.80 |
| 2020 | -0.24 | -1.02 | -1.55 | -0.96 | -2.92 | -1.02 | -1.55 |
| 2021 | -0.16 | 0.10 | -0.43 | -1.04 | -3.71 | 0.10 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.30

- Top 1% of name-days: 26% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.25% against -0.43%).
- Against the market: long side 0.21% a year (Sharpe 0.19), short side -0.62% (Sharpe -0.52; positive = its names lagged the market); long share -51%. Raw: long 8.07%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -66% | 0.29% | 0.28 | 0.33 |
| mid | 128% | -0.55% | -0.55 | 0.33 |
| high | 38% | -0.16% | -0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.063% | 14.5% | 2328 |
| AGIO@2013-07-24 | AGIO | 0.052% | -12.1% | 1868 |
| TNDM@2013-11-14 | TNDM | -0.049% | 11.3% | 903 |
| CODX@2017-07-12 | CODX | 0.049% | -11.2% | 442 |
| IPOA@2017-09-29 | SPCE | -0.045% | 10.5% | 545 |
| GPRO@2014-06-26 | GPRO | 0.042% | -9.8% | 1244 |
| X@2004-01-02 | X | 0.042% | -9.7% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.042% | -9.7% | 674 |
| ADXS@2013-10-17 | ADXS | -0.041% | 9.4% | 653 |
| BLNK@2018-02-14 | BLNK | -0.040% | 9.1% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00213 | 199.7% | -0.4247% | 9.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00151 | 281.1% | -0.4242% | 9.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00428 | 86.9% | 0.3715% | -8.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00474 | 76.3% | 0.3615% | -8.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00397 | 87.3% | 0.3469% | -8.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00209 | 140.1% | -0.2928% | 6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00158 | 171.6% | -0.2712% | 6.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00355 | 72.7% | -0.2582% | 6.0% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00539 | 42.9% | 0.2315% | -5.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2089% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: -38% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.44% against -0.56%).
- Against the market: long side 0.12% a year (Sharpe 0.17), short side -0.67% (Sharpe -0.96; positive = its names lagged the market); long share -21%. Raw: long 7.99%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | -0.42% | -0.64 | 0.32 |
| mid | -8% | 0.04% | 0.06 | 0.33 |
| high | 32% | -0.18% | -0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.042% | 7.5% | 1574 |
| NAV@2004-01-02 |  | 0.041% | -7.4% | 2394 |
| AGIO@2013-07-24 | AGIO | 0.035% | -6.3% | 1868 |
| OSTK@2004-01-02 | OSTK | 0.035% | -6.3% | 2181 |
| SNTA@2007-02-06 | MDGL | -0.032% | 5.7% | 1319 |
| NVAX@2004-01-02 | NVAX | 0.031% | -5.5% | 985 |
| IPOA@2017-09-29 | SPCE | -0.030% | 5.3% | 545 |
| FOSL@2004-01-02 | FOSL | 0.028% | -5.1% | 2053 |
| COP@2004-01-02 | COP | 0.028% | -5.0% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.027% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1960% | 3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1603% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00074 | 199.7% | -0.1478% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1317% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00090 | 145.0% | -0.1306% | 2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00113 | 114.4% | 0.1295% | -2.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00125 | 87.0% | 0.1086% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00113 | 95.2% | -0.1074% | 1.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00116 | 86.9% | 0.1006% | -1.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00113 | 87.3% | 0.0987% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.04 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **81,727**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
