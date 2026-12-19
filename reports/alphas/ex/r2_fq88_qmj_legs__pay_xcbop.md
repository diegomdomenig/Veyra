# r2_fq88_qmj_legs__pay_xcbop

Doubt test: rank of PAY less its daily fit on the rank of CBOP / A_lag (FQ2a) (variant e).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.00 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.30 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 12% / 71% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.89 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / -0.98% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.20 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.28 | -0.21 |
| residual Sharpe after momentum and reversal | -0.00 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | -0.14 |
| rank IC x 100 | -0.12 | 0.20 |
| IC t-stat | -1.01 | 1.21 |
| P&L t-stat, gross, unsmoothed | -0.89 | -0.66 |
| Sharpe, gross, best-net half-life | -0.28 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.35 |
| best-net half-life | 10 | 5 |
| style R² | 0.73 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.27 | **-0.00** | -0.37 | -0.02 | 0.45 |
| unsmoothed (h0) | -0.28 | -0.05 | -0.37 | 0.01 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | -0.32 | -0.01 | 0.00 | -0.09 | -0.62 | 0.05 | -0.53 | 0.00 | 0.53 | 0.43 | 0.45 | 0.40 | -0.44 | 0.73 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.28 | -1.36% | 0.39% | 3.1% |
| 2 | -0.50 | -0.28 | -1.26% | 0.31% | 2.5% |
| 5 | -0.49 | -0.27 | -1.23% | 0.29% | 2.3% |
| 10 | -0.49 | -0.28 | -1.22% | 0.28% | 2.2% |
| 20 | -0.51 | -0.30 | -1.26% | 0.26% | 2.1% |
| 40 | -0.54 | -0.33 | -1.30% | 0.26% | 2.0% |
| 60 | -0.56 | -0.34 | -1.32% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.10 | -0.11 | -0.10 | -0.10 | -0.10 | -0.09 | -0.10 | -0.09 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | -0.09 | -0.53 | -0.13 | -0.65 | -0.11 | -0.54 |
| 2013 | 0.15 | -1.16 | -1.63 | -1.00 | -1.57 | -1.25 | -1.71 |
| 2014 | 0.14 | -0.14 | -0.47 | -0.05 | -0.45 | -0.19 | -0.52 |
| 2015 | -0.38 | -0.92 | -1.15 | -0.95 | -1.23 | -0.94 | -1.18 |
| 2016 | 0.61 | 1.75 | 1.54 | 1.79 | 1.53 | 1.71 | 1.50 |
| 2017 | -0.41 | -0.92 | -1.18 | -0.96 | -1.27 | -0.95 | -1.21 |
| 2018 | -0.59 | -1.34 | -1.61 | -1.38 | -1.70 | -1.32 | -1.59 |
| 2019 | -0.21 | 0.27 | 0.05 | 0.18 | -0.07 | 0.27 | 0.06 |
| 2020 | -1.05 | -1.40 | -1.54 | -1.34 | -1.50 | -1.39 | -1.52 |
| 2021 | 0.27 | 0.84 | 0.67 | 0.73 | 0.52 | 0.89 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.27

- Top 1% of name-days: -66% of the gross P&L (12% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.74% against -0.69%).
- Against the market: long side 0.27% a year (Sharpe 0.20), short side -0.97% (Sharpe -0.57; positive = its names lagged the market); long share -38%. Raw: long 8.14%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.17% | -0.19 | 0.30 |
| mid | 72% | -0.50% | -0.47 | 0.32 |
| high | 4% | -0.03% | -0.02 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.079% | 11.4% | 2456 |
| DXCM@2005-04-14 | DXCM | -0.052% | 7.6% | 2480 |
| REGN@2004-01-02 | REGN | -0.050% | 7.2% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.049% | 7.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.047% | 6.8% | 1482 |
| CDN@2004-01-02 | CDNS | -0.046% | 6.7% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.045% | 6.5% | 705 |
| AMZN@2004-01-02 | AMZN | -0.043% | 6.2% | 2517 |
| ILMN@2004-01-02 | ILMN | -0.041% | 6.0% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.040% | 5.7% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2115% | 3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1686% | -2.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00163 | 83.0% | 0.1354% | -2.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00183 | -72.0% | -0.1315% | 1.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00220 | 55.7% | 0.1223% | -1.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00184 | 66.2% | 0.1218% | -1.8% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00161 | 75.0% | 0.1204% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00120 | 99.8% | -0.1202% | 1.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00166 | 71.9% | 0.1195% | -1.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00163 | -72.3% | -0.1182% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: -67% of the gross P&L (12% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.77% against -0.71%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side -0.95% (Sharpe -0.56; positive = its names lagged the market); long share -34%. Raw: long 8.12%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.17% | -0.20 | 0.31 |
| mid | 70% | -0.50% | -0.47 | 0.32 |
| high | 7% | -0.05% | -0.04 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | 11.2% | 2456 |
| DXCM@2005-04-14 | DXCM | -0.053% | 7.4% | 2479 |
| REGN@2004-01-02 | REGN | -0.051% | 7.1% | 2516 |
| NFLX@2004-01-02 | NFLX | -0.049% | 6.9% | 2517 |
| AMD@2004-01-02 | AMD | -0.047% | 6.6% | 1472 |
| CDN@2004-01-02 | CDNS | -0.046% | 6.4% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.046% | 6.4% | 705 |
| ILMN@2004-01-02 | ILMN | -0.043% | 6.1% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.043% | 6.0% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.039% | 5.5% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2120% | 3.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00136 | 124.5% | 0.1691% | -2.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00170 | 83.0% | 0.1409% | -2.0% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00191 | -72.0% | -0.1373% | 1.9% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00164 | 75.0% | 0.1229% | -1.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00185 | 66.2% | 0.1224% | -1.7% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00196 | 62.4% | 0.1223% | -1.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00162 | -72.3% | -0.1170% | 1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00116 | 99.8% | -0.1162% | 1.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00161 | 71.9% | 0.1157% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.21 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **85,724**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
