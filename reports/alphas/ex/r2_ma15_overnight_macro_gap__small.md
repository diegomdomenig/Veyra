# r2_ma15_overnight_macro_gap__small

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main in half S only (the less liquid half).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.40 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.20 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 14% / 62% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.16 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -1.15 |
| Sharpe, net of the cost model ($100M) | -3.28 |
| annual return, net of 5 bps | -2.32% |
| daily turnover | 13.3% |
| cost-model cost a year | 6.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -1.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.27 |
| residual Sharpe after momentum and reversal | -0.40 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.25 |
| rank IC x 100 | -0.07 | -0.06 |
| IC t-stat | -1.16 | -0.85 |
| P&L t-stat, gross, unsmoothed | -0.98 | -0.95 |
| Sharpe, gross, best-net half-life | -0.20 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.15 | -1.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.20 | **-0.40** | 0.17 | 0.02 | 0.14 |
| unsmoothed (h0) | -0.28 | -0.26 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.13 | -0.03 | 0.06 | 0.06 | 0.32 | -0.04 | 0.27 | -0.04 | -0.23 | -0.28 | -0.22 | -0.22 | 0.26 | 0.22 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.67 | -0.28 | -16.70% | 15.86% | 125.9% |
| 2 | -5.26 | -0.40 | -11.10% | 10.02% | 79.6% |
| 5 | -3.61 | -0.32 | -7.58% | 6.66% | 52.9% |
| 10 | -2.68 | -0.31 | -5.55% | 4.66% | 37.0% |
| 20 | -2.06 | -0.38 | -4.20% | 3.18% | 25.2% |
| 40 | -1.49 | -0.31 | -2.99% | 2.11% | 16.7% |
| 60 | -1.15 | -0.20 | -2.32% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.01 | -0.02 | -0.02 | 0.01 | 0.06 | -0.01 | 0.11 | 0.04 | -0.04 | -0.02 | 0.02 | -0.04 | 0.07 | 0.03 | -0.05 | -0.10 | -0.13 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.52 | -0.99 | 0.23 | -11.09 | 0.52 | -0.99 |
| 2013 | 0.18 | 0.88 | -0.61 | 0.94 | -11.83 | 0.88 | -0.61 |
| 2014 | -0.08 | 0.38 | -1.06 | -0.22 | -13.75 | 0.38 | -1.06 |
| 2015 | -0.21 | 1.32 | 0.59 | -0.54 | -6.99 | 1.32 | 0.59 |
| 2016 | -0.12 | -1.25 | -1.92 | -0.07 | -5.87 | -1.25 | -1.92 |
| 2017 | -0.33 | -2.09 | -3.56 | -0.76 | -9.47 | -2.09 | -3.56 |
| 2018 | -0.26 | -0.38 | -1.65 | -1.44 | -9.74 | -0.38 | -1.65 |
| 2019 | -0.08 | 0.29 | -0.67 | -0.69 | -8.72 | 0.29 | -0.67 |
| 2020 | 0.04 | 0.08 | -0.32 | 0.11 | -4.38 | 0.08 | -0.32 |
| 2021 | -0.15 | -1.07 | -2.31 | -0.29 | -7.04 | -1.07 | -2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.20

- Top 1% of name-days: 38% of the gross P&L (14% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.39% against -0.40%).
- Against the market: long side 0.64% a year (Sharpe 0.31), short side -1.05% (Sharpe -0.45; positive = its names lagged the market); long share -155%. Raw: long 8.52%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | -0.52% | -0.33 | 0.62 |
| mid | -13% | 0.05% | 0.04 | 0.37 |
| high | -17% | 0.07% | 0.49 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.071% | -17.8% | 1338 |
| REGI@2012-01-19 | REGI | -0.068% | 17.0% | 1782 |
| EXEL@2004-01-02 | EXEL | -0.065% | 16.3% | 1657 |
| CTRN@2005-05-18 | CTRN | -0.064% | 16.1% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.064% | -16.0% | 2517 |
| CPS@2013-10-17 | CPS | -0.061% | 15.2% | 1110 |
| KFY@2004-01-02 | KFY | -0.059% | 14.9% | 2517 |
| RRGB@2004-01-02 | RRGB | -0.059% | 14.8% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.057% | 14.2% | 1823 |
| WMS@2014-07-25 | WMS | 0.050% | -12.5% | 1299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-05-04 | OSUR@2004-01-02 | OSUR | -0.02484 | 18.4% | -0.4570% | 11.5% |  |
| 2014-03-26 | EXEL@2004-01-02 | EXEL | 0.00868 | -39.4% | -0.3416% | 8.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00189 | 171.6% | 0.3246% | -8.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00158 | 193.5% | 0.3057% | -7.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00427 | -62.9% | -0.2688% | 6.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00283 | 76.3% | 0.2157% | -5.4% |  |
| 2012-08-03 | OMPI@2006-12-14 | OMPI | -0.01155 | -18.6% | 0.2149% | -5.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.00545 | 36.0% | 0.1962% | -4.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00403 | 47.8% | -0.1926% | 4.8% |  |
| 2013-02-11 | SPWRA@2008-09-30 | SPWR | -0.01007 | 19.0% | -0.1917% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: -38% of the gross P&L (11% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.66% against -0.59%).
- Against the market: long side 0.57% a year (Sharpe 0.24), short side -1.16% (Sharpe -0.50; positive = its names lagged the market); long share -97%. Raw: long 8.45%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | -0.70% | -0.43 | 0.65 |
| mid | -17% | 0.10% | 0.09 | 0.35 |
| high | 0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROG@2004-01-02 | ROG | 0.062% | -10.5% | 2418 |
| KRO@2004-01-02 | KRO | 0.058% | -9.7% | 1863 |
| IMO@2004-01-02 | IMO | -0.058% | 9.7% | 2517 |
| NTGR@2004-01-02 | NTGR | 0.053% | -8.9% | 2435 |
| DRQ@2004-01-02 | DRQ | 0.052% | -8.8% | 1356 |
| PETQ@2017-07-21 | PETQ | -0.051% | 8.6% | 522 |
| CRS@2004-01-02 | CRS | -0.051% | 8.5% | 2142 |
| CYBX@2004-01-02 | LIVN | -0.050% | 8.5% | 1771 |
| KOP@2006-02-01 | KOP | 0.049% | -8.3% | 2517 |
| IBKC@2004-01-02 |  | 0.048% | -8.1% | 1798 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00189 | 171.6% | 0.3243% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3086% | 5.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00180 | 130.0% | 0.2337% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00147 | 146.0% | 0.2153% | -3.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00245 | 84.2% | 0.2063% | -3.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00203 | 95.9% | 0.1944% | -3.3% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00316 | -61.3% | -0.1934% | 3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00218 | 87.7% | 0.1917% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00126 | 151.2% | 0.1906% | -3.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00278 | 65.2% | 0.1813% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.02 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **24,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
