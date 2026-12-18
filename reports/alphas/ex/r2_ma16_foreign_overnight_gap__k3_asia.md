# r2_ma16_foreign_overnight_gap__k3_asia

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` with the EWJ and FXI terms only (six-country joint exposures).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.60 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.41 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / 21% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.49 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.70 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -2.55 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 11.4% |
| cost-model cost a year | 3.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.38 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.04 | 0.13 |
| residual Sharpe after momentum and reversal | 0.60 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.37 |
| rank IC x 100 | -0.03 | -0.02 |
| IC t-stat | -0.49 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.40 |
| Sharpe, gross, best-net half-life | 0.29 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.41 | **0.60** | -0.01 | -0.07 | 0.04 |
| unsmoothed (h0) | 0.04 | 0.03 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | 0.03 | 0.02 | -0.04 | -0.06 | -0.03 | 0.21 | -0.04 | 0.04 | 0.01 | -0.03 | -0.12 | -0.01 | -0.10 | 0.07 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.00 | 0.04 | -9.42% | 9.21% | 73.1% |
| 2 | -5.10 | 0.06 | -6.62% | 6.45% | 51.2% |
| 5 | -3.37 | 0.32 | -4.49% | 4.66% | 37.0% |
| 10 | -2.47 | 0.37 | -3.26% | 3.49% | 27.7% |
| 20 | -1.70 | 0.41 | -2.23% | 2.51% | 19.9% |
| 40 | -1.13 | 0.36 | -1.51% | 1.74% | 13.8% |
| 60 | -0.95 | 0.29 | -1.29% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | 0.02 | 0.07 | -0.01 | -0.00 | 0.05 | 0.05 | 0.07 | 0.08 | 0.09 | 0.03 | -0.07 | 0.08 | 0.07 | 0.07 | 0.04 | 0.06 | 0.10 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.63 | -2.61 | 0.96 | -8.57 | -0.66 | -2.32 |
| 2013 | -0.34 | 0.11 | -3.26 | -0.65 | -11.55 | -0.42 | -2.11 |
| 2014 | -0.04 | 0.79 | -1.98 | 0.52 | -9.87 | 0.43 | -1.07 |
| 2015 | -0.14 | -0.27 | -2.20 | -0.22 | -7.15 | 0.26 | -0.98 |
| 2016 | -0.32 | -0.19 | -2.56 | -0.95 | -7.38 | -0.11 | -1.54 |
| 2017 | -0.39 | -1.93 | -5.02 | -1.85 | -9.54 | -1.95 | -3.82 |
| 2018 | -0.06 | 2.01 | -0.62 | -0.06 | -8.37 | 1.41 | 0.03 |
| 2019 | 0.46 | -0.05 | -2.70 | 2.33 | -5.55 | -0.55 | -2.04 |
| 2020 | 0.10 | 1.18 | 0.01 | 0.01 | -4.19 | 1.52 | 0.63 |
| 2021 | 0.14 | 1.25 | -0.02 | 0.40 | -5.83 | 1.29 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.41

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.52% against 0.53%).
- Against the market: long side 0.89% a year (Sharpe 0.76), short side -0.36% (Sharpe -0.32; positive = its names lagged the market); long share 168%. Raw: long 8.75%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.16% | 0.20 | 0.31 |
| mid | 21% | 0.11% | 0.15 | 0.32 |
| high | 49% | 0.26% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COUP@2016-10-06 | COUP | 0.027% | 5.2% | 753 |
| SRNE@2013-10-25 | SRNE | 0.027% | 5.0% | 568 |
| SGMS@2004-01-02 | SGMS | 0.027% | 5.0% | 2517 |
| CLB@2004-01-02 | CLB | 0.026% | 5.0% | 2517 |
| SGEN@2004-01-02 | SGEN | 0.026% | 4.8% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.025% | -4.8% | 1446 |
| BCRX@2004-01-02 | BCRX | 0.025% | 4.8% | 987 |
| AMC@2013-12-18 | AMC | 0.025% | 4.7% | 1173 |
| ARNA@2004-01-02 | ARNA | -0.025% | -4.7% | 1614 |
| FANG@2012-10-12 | FANG | -0.024% | -4.5% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01002 | 27.4% | 0.2745% | 5.2% |  |
| 2017-04-05 | BCRX@2004-01-02 | BCRX | -0.01896 | -9.4% | 0.1784% | 3.4% |  |
| 2014-06-10 | UNXLD@2010-12-10 | UNXL | -0.00945 | 15.0% | -0.1413% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00092 | 151.2% | -0.1394% | -2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00115 | 119.6% | -0.1375% | -2.6% |  |
| 2020-04-13 | RCL@2004-01-02 | RCL | 0.00786 | -17.0% | -0.1338% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1193% | 2.3% |  |
| 2015-04-01 | DYAX@2004-01-02 | DYAX | 0.00221 | 53.7% | 0.1185% | 2.2% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | 0.00399 | -29.0% | -0.1155% | -2.2% |  |
| 2020-07-20 | SRNE@2013-10-25 | SRNE | 0.00554 | 19.9% | 0.1104% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: 71% of the gross P&L (10% of the absolute contributions); top 10 names: -81%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.05%).
- Against the market: long side 0.51% a year (Sharpe 0.43), short side -0.46% (Sharpe -0.40; positive = its names lagged the market); long share 1161%. Raw: long 8.39%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 288% | 0.14% | 0.19 | 0.30 |
| mid | -208% | -0.10% | -0.13 | 0.32 |
| high | 20% | 0.01% | 0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.030% | 63.6% | 2517 |
| NBL@2004-01-02 |  | 0.030% | 63.2% | 2205 |
| OSIS@2004-01-02 | OSIS | -0.026% | -56.2% | 2517 |
| HP@2004-01-02 | HP | -0.026% | -54.7% | 2517 |
| WCC@2004-01-02 | WCC | -0.025% | -52.8% | 2517 |
| LRN@2007-12-13 | LRN | 0.024% | 51.5% | 2517 |
| AL@2011-04-19 | AL | 0.023% | 49.2% | 2139 |
| UPL@2004-01-02 | UPL | -0.023% | -48.8% | 985 |
| DRI@2004-01-02 | DRI | -0.023% | -48.0% | 2517 |
| MSG@2010-02-10 |  | -0.022% | -47.7% | 2246 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00076 | 172.2% | -0.1302% | -27.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1225% | -26.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00095 | 119.6% | 0.1133% | 24.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00090 | 121.7% | 0.1090% | 23.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00086 | 120.1% | -0.1036% | -22.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00080 | 114.4% | 0.0919% | 19.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00102 | 84.4% | -0.0858% | -18.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00050 | 171.6% | 0.0858% | 18.3% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00126 | 65.0% | -0.0817% | -17.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00115 | 69.1% | 0.0793% | 16.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.04 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **35,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
