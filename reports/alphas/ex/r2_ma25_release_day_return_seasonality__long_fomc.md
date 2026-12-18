# r2_ma25_release_day_return_seasonality__long_fomc

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: ``__long`` on FOMC statement eves only.

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.25 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.42 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 3.23 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.53 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.53 |
| residual Sharpe after momentum and reversal | 0.25 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.55 |
| rank IC x 100 | 0.60 | 1.23 |
| IC t-stat | 2.81 | 2.81 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.68 |
| Sharpe, gross, best-net half-life | 0.27 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.38 | **0.25** | 0.03 | 0.01 | 0.06 |
| unsmoothed (h0) | 0.35 | 0.28 | 0.00 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.03 | 0.19 | 0.11 | -0.17 | 0.13 | 0.22 | -0.19 | 0.17 | 0.04 | -0.18 | -0.06 | -0.07 | -0.01 | 0.18 | 0.18 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.34 | 0.35 | -0.71% | 0.79% | 6.3% |
| 2 | -0.95 | 0.38 | -0.62% | 0.82% | 6.5% |
| 5 | -1.18 | -0.11 | -1.04% | 0.86% | 6.8% |
| 10 | -0.71 | 0.24 | -0.82% | 0.93% | 7.3% |
| 20 | -0.29 | 0.06 | -0.42% | 0.26% | 2.0% |
| 40 | -0.12 | 0.25 | -0.16% | 0.25% | 2.0% |
| 60 | -0.11 | 0.27 | -0.14% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.08 | 0.00 | 0.14 | 0.49 | -0.67 | -0.50 | -0.95 | -0.18 | 0.54 | 0.39 | 0.66 | 0.48 | -0.22 | 0.80 | 0.91 | 0.05 | -0.44 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.06 | 0.52 | -1.02 | 1.05 | -3.15 | 1.35 | 0.89 |
| 2013 | -0.16 | -0.69 | -2.88 | -0.01 | -3.10 | 0.01 | -0.47 |
| 2014 | 1.22 | -0.81 | -2.52 | 0.91 | -2.90 | -0.73 | -1.22 |
| 2015 | 0.76 | -0.24 | -2.33 | 0.73 | -2.60 | -0.51 | -1.01 |
| 2016 | 0.13 | -0.39 | -1.87 | 0.16 | -2.65 | -0.09 | -0.50 |
| 2017 | 1.19 | 1.29 | -0.31 | 0.60 | -2.36 | 0.89 | 0.50 |
| 2018 | -0.22 | -0.86 | -2.33 | -0.69 | -2.78 | -1.68 | -2.09 |
| 2019 | 1.67 | -0.53 | -2.13 | 1.54 | -2.08 | 2.01 | 1.61 |
| 2020 | 0.69 | 2.03 | 1.34 | 0.89 | -0.67 | 1.02 | 0.74 |
| 2021 | -0.33 | 0.89 | -0.11 | -1.06 | -2.91 | -0.25 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.38

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.26% against 0.24%).
- Against the market: long side 0.15% a year (Sharpe 0.48), short side 0.09% (Sharpe 0.22; positive = its names lagged the market); long share 64%. Raw: long 0.05%, short 0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.01% | 0.03 | 0.05 |
| mid | 19% | 0.05% | 0.14 | 0.05 |
| high | 76% | 0.18% | 0.57 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESI@2004-01-02 | ESI | 0.020% | 8.4% | 110 |
| OMI@2004-01-02 | OMI | 0.016% | 6.5% | 370 |
| SKYW@2004-01-02 | SKYW | -0.015% | -6.4% | 395 |
| TUP@2004-01-02 | TUP | 0.015% | 6.1% | 375 |
| CD@2004-01-02 | CAR | -0.014% | -5.9% | 395 |
| NABI@2004-01-02 | VXRT | -0.013% | -5.5% | 50 |
| TGI@2004-01-02 | TGI | 0.013% | 5.5% | 395 |
| DB@2004-01-02 | DB | 0.013% | 5.4% | 395 |
| STRA@2004-01-02 | STRA | -0.012% | -5.1% | 395 |
| PCR@2004-01-02 | TPC | -0.012% | -4.9% | 395 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00091 | 92.6% | -0.0845% | -3.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00094 | -75.5% | -0.0708% | -3.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00080 | 83.0% | -0.0666% | -2.8% |  |
| 2014-08-04 | ESI@2004-01-02 | ESI | -0.00138 | -46.1% | 0.0637% | 2.7% |  |
| 2020-11-09 | HA@2004-01-02 | HA | -0.00125 | 50.8% | -0.0635% | -2.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00102 | -62.3% | 0.0634% | 2.7% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00087 | 65.0% | -0.0567% | -2.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00076 | 74.1% | 0.0566% | 2.4% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | 0.00128 | 43.9% | 0.0562% | 2.4% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00087 | -64.9% | 0.0562% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.09% against 0.09%).
- Against the market: long side 0.02% a year (Sharpe 0.15), short side 0.07% (Sharpe 0.41; positive = its names lagged the market); long share 22%. Raw: long 0.70%, short -0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.05% | -0.30 | 0.01 |
| mid | 37% | 0.03% | 0.22 | 0.01 |
| high | 117% | 0.10% | 0.73 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TUP@2004-01-02 | TUP | 0.013% | 14.3% | 75 |
| IRBT@2005-11-09 | IRBT | 0.009% | 9.7% | 79 |
| DBD@2004-01-02 | DBD | 0.008% | 8.7% | 60 |
| MRCY@2004-01-02 | MRCY | 0.007% | 8.1% | 39 |
| NG@2004-01-02 | NG | 0.007% | 7.8% | 30 |
| CLR@2007-05-15 | CLR | 0.007% | 7.4% | 79 |
| TWOU@2014-03-28 | TWOU | 0.006% | 7.1% | 41 |
| ENPH@2012-03-30 | ENPH | 0.006% | 7.0% | 30 |
| QUAD@2010-07-06 | QUAD | -0.006% | -6.9% | 55 |
| DNJR@2018-03-20 | BTBT | -0.006% | -6.8% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00087 | -64.9% | 0.0562% | 6.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00104 | 52.9% | 0.0553% | 6.3% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00086 | -57.0% | -0.0490% | -5.6% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.00136 | 35.8% | -0.0488% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00034 | 134.8% | -0.0464% | -5.3% |  |
| 2018-08-01 | DBD@2004-01-02 | DBD | -0.00119 | -37.9% | 0.0451% | 5.1% |  |
| 2019-10-30 | TUP@2004-01-02 | TUP | -0.00122 | -34.6% | 0.0423% | 4.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00089 | 43.4% | -0.0387% | -4.4% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00064 | 59.0% | 0.0379% | 4.3% |  |
| 2015-04-29 | LL@2007-11-09 | LL | 0.00185 | -19.9% | -0.0369% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.20 | 1.09 |

## Trials

Trials in this window, every evaluation counted: **55,148**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
