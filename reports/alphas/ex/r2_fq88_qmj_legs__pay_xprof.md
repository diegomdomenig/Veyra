# r2_fq88_qmj_legs__pay_xprof

PAY at equal PROF, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.39** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.18 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.40 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 12% / 39% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -1.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.39 | -0.27 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | -0.40 | -0.29 |
| residual Sharpe after momentum and reversal | -0.18 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.40 | -0.21 |
| rank IC x 100 | -0.18 | 0.13 |
| IC t-stat | -1.47 | 0.81 |
| P&L t-stat, gross, unsmoothed | -1.27 | -0.90 |
| Sharpe, gross, best-net half-life | -0.40 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.43 |
| best-net half-life | 10 | 20 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.39 | **-0.18** | -0.38 | -0.00 | 0.47 |
| unsmoothed (h0) | -0.40 | -0.21 | -0.38 | 0.01 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.16 | -0.31 | -0.01 | 0.01 | -0.09 | -0.62 | 0.04 | -0.53 | -0.01 | 0.53 | 0.44 | 0.45 | 0.40 | -0.44 | 0.73 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.40 | -1.64% | 0.39% | 3.1% |
| 2 | -0.62 | -0.39 | -1.54% | 0.31% | 2.5% |
| 5 | -0.61 | -0.39 | -1.52% | 0.29% | 2.3% |
| 10 | -0.61 | -0.40 | -1.51% | 0.28% | 2.2% |
| 20 | -0.62 | -0.41 | -1.52% | 0.26% | 2.1% |
| 40 | -0.65 | -0.44 | -1.56% | 0.26% | 2.0% |
| 60 | -0.67 | -0.45 | -1.57% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.17 | -0.17 | -0.17 | -0.16 | -0.16 | -0.15 | -0.15 | -0.15 | -0.14 | -0.14 | -0.13 | -0.14 | -0.14 | -0.14 | -0.13 | -0.13 | -0.13 | -0.13 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.28 | -0.74 | -0.25 | -0.79 | -0.28 | -0.72 |
| 2013 | 0.05 | -1.44 | -1.93 | -1.39 | -1.96 | -1.40 | -1.87 |
| 2014 | 0.05 | -0.62 | -0.98 | -0.56 | -0.97 | -0.70 | -1.03 |
| 2015 | -0.45 | -1.07 | -1.31 | -1.11 | -1.39 | -1.05 | -1.29 |
| 2016 | 0.57 | 1.53 | 1.31 | 1.54 | 1.29 | 1.48 | 1.27 |
| 2017 | -0.56 | -1.21 | -1.48 | -1.27 | -1.58 | -1.25 | -1.50 |
| 2018 | -0.61 | -1.33 | -1.60 | -1.36 | -1.67 | -1.29 | -1.55 |
| 2019 | -0.22 | 0.29 | 0.06 | 0.23 | -0.02 | 0.35 | 0.13 |
| 2020 | -0.99 | -1.26 | -1.41 | -1.20 | -1.36 | -1.32 | -1.45 |
| 2021 | 0.21 | 0.57 | 0.39 | 0.49 | 0.27 | 0.61 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.39

- Top 1% of name-days: -36% of the gross P&L (12% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -1.00% against -0.98%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side -1.00% (Sharpe -0.63; positive = its names lagged the market); long share -1%. Raw: long 7.89%, short -8.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.28% | -0.33 | 0.30 |
| mid | 65% | -0.64% | -0.61 | 0.32 |
| high | 7% | -0.07% | -0.05 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.066% | 6.8% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.051% | 5.2% | 2480 |
| AMZN@2004-01-02 | AMZN | -0.047% | 4.8% | 2517 |
| CDN@2004-01-02 | CDNS | -0.046% | 4.7% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.045% | 4.5% | 2517 |
| REGN@2004-01-02 | REGN | -0.044% | 4.5% | 2517 |
| ILMN@2004-01-02 | ILMN | -0.040% | 4.1% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.039% | 4.0% | 2456 |
| ENPH@2012-03-30 | ENPH | -0.039% | 3.9% | 989 |
| MXB@2007-11-15 | MSCI | 0.037% | -3.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2490% | 2.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00139 | 124.5% | 0.1731% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1705% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00068 | 199.7% | 0.1356% | -1.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00155 | 83.0% | 0.1282% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00109 | 114.4% | -0.1245% | 1.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00161 | -72.0% | -0.1161% | 1.2% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00173 | 66.2% | 0.1142% | -1.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00153 | 71.9% | 0.1104% | -1.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00152 | -72.3% | -0.1101% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.02% against -1.00%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side -1.00% (Sharpe -0.63; positive = its names lagged the market); long share 0%. Raw: long 7.88%, short -8.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | -0.29% | -0.34 | 0.30 |
| mid | 64% | -0.64% | -0.62 | 0.32 |
| high | 7% | -0.07% | -0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.067% | 6.7% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.051% | 5.1% | 2479 |
| AMZN@2004-01-02 | AMZN | -0.047% | 4.7% | 2517 |
| CDN@2004-01-02 | CDNS | -0.046% | 4.6% | 2517 |
| REGN@2004-01-02 | REGN | -0.045% | 4.5% | 2516 |
| ALGN@2004-01-02 | ALGN | -0.045% | 4.5% | 2517 |
| ILMN@2004-01-02 | ILMN | -0.041% | 4.1% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.039% | 3.9% | 2456 |
| ENPH@2012-03-30 | ENPH | -0.039% | 3.9% | 989 |
| MXB@2007-11-15 | MSCI | 0.037% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2503% | 2.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00140 | 124.5% | 0.1748% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 230.9% | -0.1696% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00067 | 199.7% | 0.1329% | -1.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00156 | 83.0% | 0.1294% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00109 | 114.4% | -0.1246% | 1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00166 | -72.0% | -0.1193% | 1.2% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00151 | 76.2% | 0.1149% | -1.2% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00173 | 66.2% | 0.1144% | -1.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00152 | -72.3% | -0.1101% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.29 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **86,207**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
