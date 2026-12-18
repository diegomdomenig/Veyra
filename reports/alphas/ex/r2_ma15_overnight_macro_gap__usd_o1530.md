# r2_ma15_overnight_macro_gap__usd_o1530

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: the USD term alone, orthogonal to the stock's residual move to 15:30.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.52 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.47 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.01 |
| Sharpe, net, traded one session later | -1.10 |
| Sharpe, net of the cost model ($100M) | -3.44 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 14.7% |
| cost-model cost a year | 5.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.52 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.44 | 0.31 |
| residual Sharpe after momentum and reversal | 0.52 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.49 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.36 | 0.46 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.04 |
| Sharpe, gross, best-net half-life | 0.46 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.09 | -0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.51 | **0.52** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.48 | -0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.01 | 0.02 | -0.02 | 0.08 | -0.02 | -0.03 | 0.10 | -0.04 | -0.03 | -0.10 | -0.09 | -0.10 | -0.01 | 0.04 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.12 | 0.44 | -13.00% | 13.37% | 106.1% |
| 2 | -5.60 | 0.39 | -9.08% | 9.41% | 74.7% |
| 5 | -4.24 | 0.29 | -6.44% | 6.59% | 52.3% |
| 10 | -3.01 | 0.51 | -4.51% | 4.99% | 39.6% |
| 20 | -2.28 | 0.47 | -3.38% | 3.82% | 30.3% |
| 40 | -1.46 | 0.48 | -2.02% | 2.42% | 19.2% |
| 60 | -1.09 | 0.46 | -1.48% | 1.85% | 14.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | -0.07 | 0.07 | -0.12 | -0.06 | 0.12 | 0.08 | 0.08 | -0.02 | -0.08 | -0.03 | -0.01 | 0.01 | -0.02 | -0.01 | 0.00 | -0.10 | -0.11 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.18 | -3.54 | 0.13 | -11.09 | 0.01 | -0.78 |
| 2013 | -0.26 | -0.19 | -4.92 | -0.79 | -12.33 | 1.12 | -0.50 |
| 2014 | -0.00 | 1.66 | -4.29 | 0.33 | -11.18 | 1.50 | -1.04 |
| 2015 | 0.21 | 1.37 | -3.03 | 1.09 | -10.49 | 1.65 | 0.16 |
| 2016 | -0.11 | -0.31 | -5.25 | 0.83 | -9.29 | -0.72 | -2.44 |
| 2017 | -0.19 | 0.29 | -4.72 | -0.60 | -12.00 | -0.57 | -2.63 |
| 2018 | 0.27 | 0.31 | -3.91 | 0.92 | -8.49 | -0.21 | -2.41 |
| 2019 | 0.60 | 1.10 | -2.19 | 2.21 | -5.00 | 0.52 | -2.17 |
| 2020 | -0.22 | 0.64 | -0.79 | -0.22 | -4.62 | 0.41 | -0.24 |
| 2021 | 0.05 | 0.39 | -2.70 | 0.57 | -8.08 | 1.28 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.51

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.67% against 0.74%).
- Against the market: long side 0.96% a year (Sharpe 0.79), short side -0.22% (Sharpe -0.19; positive = its names lagged the market); long share 129%. Raw: long 8.84%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.24% | 0.27 | 0.30 |
| mid | 54% | 0.40% | 0.48 | 0.33 |
| high | 13% | 0.10% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | -0.060% | -8.2% | 1595 |
| AMRS@2010-09-28 | AMRS | 0.057% | 7.8% | 213 |
| BETR@2015-08-05 |  | -0.044% | -6.0% | 40 |
| CLNE@2007-05-25 | CLNE | 0.037% | 5.0% | 1136 |
| IMGN@2004-01-02 | IMGN | -0.036% | -4.9% | 1508 |
| UNT@2004-01-02 | UNT | 0.035% | 4.7% | 1929 |
| MRNA@2018-12-07 | MRNA | 0.034% | 4.6% | 207 |
| WRLD@2004-01-02 | WRLD | 0.033% | 4.5% | 2500 |
| QPSA@2011-01-21 |  | 0.033% | 4.5% | 149 |
| OCN@2004-01-02 | OCN | 0.032% | 4.3% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-05 | CLVS@2011-11-16 | CLVS | 0.02426 | -26.9% | -0.6526% | -8.9% |  |
| 2021-03-02 | CLVS@2011-11-16 | CLVS | 0.04872 | -8.2% | -0.3988% | -5.4% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | 0.01723 | 22.5% | 0.3884% | 5.3% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01520 | 23.1% | 0.3512% | 4.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00323 | 103.9% | -0.3359% | -4.6% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01085 | 27.4% | 0.2973% | 4.0% |  |
| 2019-02-04 | IMGN@2004-01-02 | IMGN | 0.04383 | -6.7% | -0.2916% | -4.0% |  |
| 2021-03-11 | MRNA@2018-12-07 | MRNA | 0.03137 | 8.3% | 0.2592% | 3.5% |  |
| 2019-12-05 | ENDP@2004-01-02 | ENDP | 0.02072 | -12.4% | -0.2578% | -3.5% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00657 | 37.8% | 0.2484% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 38% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.52% against 0.62%).
- Against the market: long side 0.91% a year (Sharpe 0.76), short side -0.29% (Sharpe -0.26; positive = its names lagged the market); long share 147%. Raw: long 8.80%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.12% | 0.15 | 0.30 |
| mid | 48% | 0.29% | 0.39 | 0.33 |
| high | 33% | 0.20% | 0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 0.031% | 5.1% | 2516 |
| PDX@2004-01-02 | MD | 0.027% | 4.3% | 2517 |
| OSK@2004-01-02 | OSK | 0.026% | 4.2% | 2517 |
| SABR@2014-04-17 | SABR | -0.025% | -4.1% | 1383 |
| AMG@2004-01-02 | AMG | 0.025% | 4.1% | 2517 |
| ROG@2004-01-02 | ROG | 0.025% | 4.1% | 2517 |
| CREE@2004-01-02 | WOLF | -0.025% | -4.0% | 2517 |
| ATRA@2014-10-16 | ATRA | 0.025% | 4.0% | 1257 |
| FFIV@2004-01-02 | FFIV | -0.024% | -3.9% | 2517 |
| AXE@2004-01-02 |  | 0.024% | 3.9% | 2131 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1773% | 2.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00118 | 114.4% | 0.1346% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1250% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1168% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00059 | 171.6% | 0.1018% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00075 | 130.0% | 0.0970% | 1.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00096 | 92.7% | -0.0894% | -1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00080 | 108.0% | -0.0860% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00044 | 193.5% | -0.0859% | -1.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00091 | 92.6% | 0.0846% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.03 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **24,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
