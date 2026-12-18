# r2_pa20_midspectrum_pc_flow__k16_30

PA20 on PCs 16-30 only (catalogue: stronger).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.36 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.21 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 250% / 17% / 5% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.33 |
| Sharpe, net, traded one session later | -1.21 |
| Sharpe, net of the cost model ($100M) | -3.27 |
| annual return, net of 5 bps | -2.65% |
| daily turnover | 13.5% |
| cost-model cost a year | 5.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.45 |
| residual Sharpe after momentum and reversal | -0.36 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.19 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.56 | -1.01 |
| P&L t-stat, gross, unsmoothed | -1.27 | -1.54 |
| Sharpe, gross, best-net half-life | -0.35 | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.33 | -1.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.35 | **-0.36** | 0.12 | -0.08 | 0.10 |
| unsmoothed (h0) | -0.36 | -0.14 | -0.03 | -0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.01 | 0.02 | -0.04 | -0.03 | 0.27 | 0.13 | 0.05 | 0.16 | -0.08 | -0.13 | -0.02 | -0.02 | 0.08 | 0.12 | -1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.75 | -0.36 | -12.60% | 11.76% | 93.3% |
| 2 | -4.83 | -0.46 | -8.26% | 7.22% | 57.3% |
| 5 | -3.54 | -0.49 | -6.07% | 4.97% | 39.5% |
| 10 | -2.82 | -0.52 | -4.78% | 3.64% | 28.9% |
| 20 | -2.20 | -0.52 | -3.82% | 2.66% | 21.1% |
| 40 | -1.62 | -0.44 | -3.07% | 1.98% | 15.7% |
| 60 | -1.33 | -0.35 | -2.65% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.02 | -0.06 | -0.08 | 0.04 | 0.10 | 0.05 | -0.06 | -0.06 | 0.05 | 0.08 | 0.01 | -0.05 | 0.08 | 0.04 | 0.11 | 0.07 | 0.10 | -0.01 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.23 | -1.04 | -0.59 | -10.99 | 0.23 | -1.04 |
| 2013 | -0.19 | -1.48 | -2.97 | -1.41 | -12.48 | -1.48 | -2.97 |
| 2014 | 0.22 | 0.55 | -0.26 | 1.95 | -7.53 | 0.55 | -0.26 |
| 2015 | 0.06 | 0.32 | -0.81 | 0.45 | -7.92 | 0.32 | -0.81 |
| 2016 | -0.12 | -0.41 | -1.67 | -1.76 | -10.43 | -0.41 | -1.67 |
| 2017 | 0.14 | -0.22 | -1.49 | -0.31 | -9.24 | -0.22 | -1.49 |
| 2018 | -0.00 | 0.56 | -0.60 | -0.33 | -9.65 | 0.56 | -0.60 |
| 2019 | 0.12 | 0.57 | -0.54 | 0.71 | -7.73 | 0.57 | -0.54 |
| 2020 | -0.28 | -1.93 | -2.53 | -0.91 | -5.06 | -1.93 | -2.53 |
| 2021 | -0.16 | -0.63 | -1.48 | -0.90 | -6.70 | -0.63 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.35

- Top 1% of name-days: 250% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.39% against -0.70%).
- Against the market: long side -0.38% a year (Sharpe -0.26), short side -0.31% (Sharpe -0.20; positive = its names lagged the market); long share 55%. Raw: long 7.48%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -0.64% | -0.60 | 0.36 |
| mid | 22% | -0.15% | -0.12 | 0.34 |
| high | -13% | 0.09% | 0.10 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.189% | 27.0% | 2013 |
| GME@2004-01-02 | GME | 0.083% | -11.8% | 2283 |
| SPWRA@2008-09-30 | SPWR | -0.054% | 7.7% | 2330 |
| RCPT@2013-05-09 |  | 0.047% | -6.8% | 334 |
| ENDP@2004-01-02 | ENDP | 0.047% | -6.8% | 1942 |
| PTIE@2004-01-02 | SAVA | -0.047% | 6.7% | 203 |
| CLN@2004-01-02 | CLSN | -0.046% | 6.5% | 20 |
| BLUE@2013-06-19 | BLUE | 0.041% | -5.9% | 1866 |
| W@2014-10-02 | W | 0.040% | -5.7% | 1572 |
| EXEL@2004-01-02 | EXEL | 0.039% | -5.5% | 1654 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00559 | 281.1% | -1.5726% | 22.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00520 | 76.3% | -0.3969% | 5.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00443 | -81.2% | -0.3597% | 5.1% | yes |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00849 | 37.8% | -0.3208% | 4.6% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00635 | 47.2% | -0.2993% | 4.3% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00898 | 31.8% | 0.2859% | -4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00210 | 134.8% | 0.2829% | -4.0% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01151 | -23.6% | -0.2718% | 3.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00304 | 87.3% | 0.2651% | -3.8% |  |
| 2019-06-05 | PVTL@2018-04-20 | PVTL | -0.00610 | -41.3% | 0.2515% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 91% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.53% against -0.59%).
- Against the market: long side -0.39% a year (Sharpe -0.35), short side -0.19% (Sharpe -0.16; positive = its names lagged the market); long share 67%. Raw: long 7.49%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.02% | 0.02 | 0.35 |
| mid | 55% | -0.32% | -0.35 | 0.34 |
| high | 48% | -0.29% | -0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.054% | 9.2% | 2008 |
| EVH@2015-06-05 | EVH | 0.032% | -5.4% | 1299 |
| NVDA@2004-01-02 | NVDA | -0.031% | 5.2% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.030% | -5.1% | 2171 |
| MAXR@2017-10-10 | MAXR | -0.029% | 5.0% | 748 |
| CWEI@2004-01-02 |  | 0.029% | -4.9% | 1338 |
| MRTX@2013-07-15 | MRTX | -0.029% | 4.9% | 1107 |
| OMER@2009-10-08 | OMER | -0.029% | 4.9% | 1740 |
| NUS@2004-01-02 | NUS | 0.028% | -4.8% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.028% | 4.8% | 900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00108 | 281.1% | -0.3046% | 5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2059% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00117 | 168.1% | 0.1970% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1821% | 3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00100 | 170.8% | -0.1712% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00111 | 130.0% | 0.1438% | -2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00121 | 103.9% | 0.1262% | -2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1156% | -2.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00111 | 101.1% | 0.1124% | -1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00089 | 120.1% | -0.1065% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.02 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **36,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
