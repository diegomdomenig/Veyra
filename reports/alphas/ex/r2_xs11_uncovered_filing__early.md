# r2_xs11_uncovered_filing__early

[1530] Part (i) entered one session earlier: hard non-earnings 8-K known on t0, no 2.02 in t0-1 .. t0, no non-LIST article in the return windows of t0-1 .. t0 nor known by 15:30 of t0+1; score z0 + the 15:30 move of t0+1 (clipped +-3), decayed over 15 sessions from t0+1.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.03 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 18% / 287% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.12 |
| residual Sharpe after momentum and reversal | 0.03 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.21 |
| rank IC x 100 | 0.04 | 0.02 |
| IC t-stat | 0.84 | 0.39 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.42 |
| Sharpe, gross, best-net half-life | 0.06 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.03** | 0.12 | -0.05 | 0.13 |
| unsmoothed (h0) | -0.07 | 0.24 | -0.04 | -0.33 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.04 | 0.06 | -0.01 | -0.10 | 0.28 | 0.10 | 0.05 | 0.18 | -0.11 | -0.11 | -0.04 | -0.04 | 0.07 | 0.14 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.36 | -0.07 | -4.65% | 4.14% | 32.9% |
| 2 | -1.03 | -0.09 | -3.07% | 2.54% | 20.1% |
| 5 | -0.89 | -0.08 | -2.21% | 1.77% | 14.0% |
| 10 | -0.74 | -0.03 | -1.56% | 1.24% | 9.8% |
| 20 | -0.57 | 0.02 | -1.04% | 0.83% | 6.6% |
| 40 | -0.45 | 0.06 | -0.74% | 0.58% | 4.6% |
| 60 | -0.41 | 0.06 | -0.65% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.02 | 0.00 | -0.00 | 0.02 | 0.01 | 0.02 | 0.07 | 0.03 | 0.00 | 0.02 | 0.01 | -0.02 | 0.03 | 0.00 | 0.03 | 0.00 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.31 | -0.26 | -1.03 | -2.60 | 0.31 | -0.26 |
| 2013 | 0.06 | 0.33 | -0.21 | -0.03 | -1.70 | 0.33 | -0.21 |
| 2014 | 0.02 | -0.09 | -0.61 | 1.16 | -0.24 | -0.09 | -0.61 |
| 2015 | 0.26 | 1.22 | 0.77 | 1.00 | -0.33 | 1.22 | 0.77 |
| 2016 | -0.04 | 0.52 | 0.01 | 0.70 | -0.71 | 0.52 | 0.01 |
| 2017 | -0.06 | 0.03 | -0.49 | -0.53 | -2.10 | 0.03 | -0.49 |
| 2018 | 0.03 | -0.34 | -0.84 | -1.95 | -3.39 | -0.34 | -0.84 |
| 2019 | 0.02 | -0.49 | -0.98 | -0.13 | -1.61 | -0.49 | -0.98 |
| 2020 | -0.16 | -0.20 | -0.55 | -0.28 | -1.12 | -0.20 | -0.55 |
| 2021 | 0.16 | -0.48 | -0.93 | 0.11 | -0.94 | -0.48 | -0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -101% of the gross P&L (18% of the absolute contributions); top 10 names: 287%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.09% against 0.10%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share -25%. Raw: long 7.83%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 276% | 0.27% | 0.27 | 0.34 |
| mid | 115% | 0.12% | 0.11 | 0.36 |
| high | -291% | -0.29% | -0.38 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.213% | -213.2% | 251 |
| BCEI@2011-12-15 |  | 0.099% | 98.8% | 1482 |
| TRNE@2019-05-03 | DM | 0.090% | 89.9% | 225 |
| PTC@2004-01-02 | PAR | 0.076% | 76.0% | 442 |
| CDIS@2004-01-02 | HLX | 0.075% | 74.8% | 1968 |
| NTLA@2016-05-06 | NTLA | 0.058% | 58.6% | 934 |
| IDIX@2004-07-22 | IDIX | -0.054% | -54.0% | 208 |
| TSRA@2004-01-02 | XPER | 0.053% | 53.3% | 2517 |
| THC@2004-01-02 | THC | 0.052% | 52.0% | 2472 |
| CWH@2016-10-07 | CWH | 0.051% | 50.7% | 1059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.01751 | 31.8% | -0.5576% | -56.0% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | -0.01942 | 23.4% | -0.4552% | -45.7% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | -0.01821 | 24.8% | -0.4515% | -45.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00463 | -81.2% | -0.3759% | -37.7% | yes |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00760 | 42.4% | -0.3225% | -32.4% |  |
| 2021-01-08 | MARA@2014-07-28 | MARA | -0.01669 | 18.0% | -0.3008% | -30.2% |  |
| 2020-04-06 | PTC@2004-01-02 | PAR | 0.01623 | 18.5% | 0.3006% | 30.2% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | -0.00490 | 60.6% | -0.2969% | -29.8% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.00801 | 37.0% | -0.2964% | -29.8% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00409 | -63.6% | -0.2601% | -26.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: 135% of the gross P&L (14% of the absolute contributions); top 10 names: -133%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.10% against -0.25%).
- Against the market: long side -0.98% a year (Sharpe -0.39), short side 0.71% (Sharpe 0.28; positive = its names lagged the market); long share 372%. Raw: long 6.91%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -129% | 0.33% | 0.14 | 0.34 |
| mid | 268% | -0.68% | -0.30 | 0.36 |
| high | -39% | 0.10% | 0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | 0.202% | -79.6% | 397 |
| CLN@2004-01-02 | CLSN | -0.160% | 62.9% | 4 |
| BCEI@2011-12-15 | BCEI | 0.151% | -59.4% | 336 |
| BXC@2004-12-14 | BXC | 0.137% | -53.7% | 48 |
| TSRA@2004-01-02 | XPER | 0.133% | -52.2% | 398 |
| RVNC@2014-02-06 | RVNC | -0.117% | 46.1% | 264 |
| TMSTw@2014-06-19 | TMST | -0.116% | 45.7% | 155 |
| AERI@2013-10-25 | AERI | -0.116% | 45.6% | 153 |
| SYNA@2004-01-02 | SYNA | 0.114% | -44.7% | 518 |
| CDIS@2004-01-02 | HLX | 0.110% | -43.4% | 533 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01735 | -81.2% | -1.4081% | 55.4% | yes |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | 0.01970 | 50.2% | 0.9879% | -38.9% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.01355 | 70.5% | -0.9551% | 37.6% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | 0.01839 | 49.8% | 0.9163% | -36.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01563 | -57.8% | -0.9033% | 35.6% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.01416 | -63.6% | -0.9011% | 35.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00905 | 87.7% | -0.7939% | 31.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.01076 | -69.4% | 0.7467% | -29.4% |  |
| 2020-12-04 | PD@2019-04-11 | PD | -0.02382 | 26.2% | -0.6242% | 24.6% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.01694 | 36.0% | 0.6104% | -24.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.01 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **15,752**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
