# r2_ma16_foreign_overnight_gap__dev

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: the EFA and EEM terms only (six-country joint exposures), orthogonal to e_on.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.57 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.92 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -2.60 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.33 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.09 | 0.20 |
| residual Sharpe after momentum and reversal | 0.62 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.34 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.26 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.67 |
| Sharpe, gross, best-net half-life | 0.19 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.94 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.55 | **0.62** | -0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.09 | 0.11 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.03 | 0.01 | 0.05 | -0.02 | 0.09 | 0.04 | 0.15 | -0.01 | -0.10 | -0.12 | -0.11 | -0.11 | 0.05 | 0.05 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.05 | 0.09 | -15.02% | 14.89% | 118.2% |
| 2 | -6.32 | 0.48 | -9.60% | 10.05% | 79.7% |
| 5 | -3.92 | 0.55 | -5.96% | 6.53% | 51.8% |
| 10 | -3.03 | 0.18 | -4.43% | 4.44% | 35.2% |
| 20 | -2.07 | 0.08 | -2.93% | 2.79% | 22.1% |
| 40 | -1.26 | 0.18 | -1.74% | 1.75% | 13.9% |
| 60 | -0.99 | 0.19 | -1.37% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.20 | 0.04 | 0.07 | -0.05 | 0.08 | 0.08 | 0.05 | 0.10 | -0.08 | 0.07 | 0.05 | -0.15 | -0.19 | 0.08 | 0.01 | -0.03 | 0.07 | 0.25 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -1.08 | -6.77 | -0.80 | -14.07 | -0.04 | -1.18 |
| 2013 | -0.30 | -0.44 | -7.68 | -1.25 | -15.79 | 0.69 | -0.94 |
| 2014 | 0.16 | -0.02 | -7.58 | 0.58 | -14.29 | -0.69 | -2.43 |
| 2015 | 0.06 | 1.70 | -3.44 | -0.29 | -11.15 | 1.28 | 0.09 |
| 2016 | -0.24 | 0.20 | -3.28 | -0.29 | -8.01 | -0.78 | -2.03 |
| 2017 | 0.28 | 0.62 | -4.71 | 0.06 | -10.07 | -0.43 | -1.99 |
| 2018 | -0.08 | -0.29 | -4.64 | 0.30 | -10.59 | 0.11 | -0.95 |
| 2019 | 0.41 | 1.58 | -4.72 | 0.98 | -10.53 | -0.29 | -1.68 |
| 2020 | 0.36 | 1.91 | -0.80 | 1.97 | -5.58 | 1.74 | 0.63 |
| 2021 | -0.41 | -0.15 | -3.93 | -1.24 | -9.74 | -1.01 | -2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.55

- Top 1% of name-days: 78% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 0.85% against 0.82%).
- Against the market: long side 0.86% a year (Sharpe 0.70), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 104%. Raw: long 8.73%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.13% | -0.16 | 0.30 |
| mid | 42% | 0.35% | 0.40 | 0.32 |
| high | 74% | 0.60% | 0.71 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | 0.043% | 5.2% | 2075 |
| FOE@2004-01-02 | FOE | 0.038% | 4.6% | 2311 |
| TROX@2012-06-18 | TROX | 0.031% | 3.8% | 1340 |
| SEMG@2010-11-11 |  | 0.030% | 3.7% | 1712 |
| TRGP@2010-12-07 | TRGP | 0.030% | 3.6% | 2223 |
| MGNX@2013-10-10 | MGNX | -0.026% | -3.1% | 1425 |
| HHCw@2010-11-05 | HHC | 0.025% | 3.0% | 2223 |
| BBG@2004-12-10 | HPR | -0.024% | -3.0% | 1364 |
| EDIT@2016-02-03 | EDIT | -0.024% | -2.9% | 900 |
| AMC@2013-12-18 | AMC | -0.023% | -2.8% | 1173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1841% | 2.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00188 | 95.2% | -0.1789% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1381% | 1.7% |  |
| 2020-05-04 | WPXw@2011-12-12 | WPX | -0.01783 | 7.6% | -0.1346% | -1.6% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.00431 | 30.8% | 0.1327% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00119 | 98.0% | -0.1168% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00044 | 230.9% | -0.1024% | -1.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00109 | 92.6% | 0.1007% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00075 | 130.0% | -0.0981% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 130.4% | -0.0918% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 175% of the gross P&L (10% of the absolute contributions); top 10 names: 198%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.12% against 0.12%).
- Against the market: long side 0.57% a year (Sharpe 0.48), short side -0.45% (Sharpe -0.38; positive = its names lagged the market); long share 495%. Raw: long 8.45%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -162% | -0.19% | -0.24 | 0.30 |
| mid | 202% | 0.24% | 0.30 | 0.32 |
| high | 61% | 0.07% | 0.09 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CENX@2004-01-02 | CENX | 0.034% | 28.8% | 1972 |
| OIS@2004-01-02 | OIS | 0.033% | 28.1% | 2075 |
| OKE@2004-01-02 | OKE | 0.032% | 27.2% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.031% | 26.9% | 2223 |
| DLPH@2011-11-17 | APTV | 0.027% | 22.7% | 1970 |
| SGMO@2004-01-02 | SGMO | -0.026% | -22.2% | 1890 |
| LCC@2005-09-27 | AAL | 0.026% | 22.0% | 2516 |
| HA@2004-01-02 | HA | 0.026% | 22.0% | 2370 |
| SINA@2004-01-02 |  | 0.025% | 21.3% | 2321 |
| AVZ@2004-01-02 | IVZ | 0.025% | 21.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1725% | 14.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00132 | 98.0% | -0.1290% | -11.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1259% | -10.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00071 | 172.2% | 0.1227% | 10.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00102 | 106.0% | -0.1079% | -9.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 130.4% | -0.1067% | -9.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00082 | 121.7% | -0.1002% | -8.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00108 | 92.7% | -0.0999% | -8.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00062 | 145.0% | 0.0905% | 7.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00069 | 130.0% | -0.0895% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.16 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **33,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
