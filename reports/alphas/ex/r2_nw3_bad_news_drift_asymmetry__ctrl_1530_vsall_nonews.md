# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_vsall_nonews

[1530] no-news contrast for __1530_vsall: the same score where no article of any kind is known by 15:30 of t, against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.00 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 457% / 15% / 232% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 24% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.10% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.02 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | -0.02 |
| residual Sharpe after momentum and reversal | 0.22 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | -0.06 |
| rank IC x 100 | -0.02 | -0.21 |
| IC t-stat | -0.23 | -2.38 |
| P&L t-stat, gross, unsmoothed | 0.06 | -0.07 |
| Sharpe, gross, best-net half-life | 0.13 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.22** | 0.17 | -0.15 | 0.21 |
| unsmoothed (h0) | 0.02 | 0.60 | -0.02 | -0.30 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.35 | -0.16 | -0.03 | 0.12 | -0.12 | 0.33 | 0.27 | 0.11 | 0.17 | -0.11 | -0.25 | -0.11 | -0.21 | 0.02 | 0.34 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.66 | 0.02 | -5.11% | 4.90% | 38.9% |
| 2 | -1.95 | -0.39 | -3.93% | 2.88% | 22.9% |
| 5 | -1.56 | -0.42 | -3.13% | 2.04% | 16.2% |
| 10 | -1.23 | -0.36 | -2.46% | 1.48% | 11.8% |
| 20 | -0.90 | -0.25 | -1.80% | 1.06% | 8.4% |
| 40 | -0.53 | -0.02 | -1.07% | 0.79% | 6.2% |
| 60 | -0.32 | 0.13 | -0.66% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.12 | -0.09 | -0.03 | -0.01 | 0.01 | 0.02 | -0.02 | 0.00 | -0.07 | -0.12 | -0.09 | -0.05 | 0.02 | -0.01 | -0.04 | -0.07 | -0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.04 | -0.50 | 1.27 | -2.86 | 0.04 | -0.50 |
| 2013 | 0.40 | 1.97 | 1.42 | 1.01 | -3.38 | 1.97 | 1.42 |
| 2014 | 0.42 | 1.64 | 1.21 | 2.71 | -0.15 | 1.64 | 1.21 |
| 2015 | 0.23 | 2.09 | 1.74 | 0.97 | -1.99 | 2.09 | 1.74 |
| 2016 | -0.13 | -1.58 | -2.02 | -1.19 | -4.22 | -1.58 | -2.02 |
| 2017 | -0.11 | -0.44 | -0.99 | -0.53 | -4.49 | -0.44 | -0.99 |
| 2018 | -0.19 | 0.40 | -0.13 | -0.52 | -4.26 | 0.40 | -0.13 |
| 2019 | -0.08 | -1.17 | -1.71 | 0.83 | -2.45 | -1.17 | -1.71 |
| 2020 | -0.30 | -1.25 | -1.61 | -1.04 | -2.47 | -1.25 | -1.61 |
| 2021 | -0.54 | -0.20 | -0.62 | -1.31 | -3.61 | -0.20 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: 457% of the gross P&L (15% of the absolute contributions); top 10 names: 232%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.00% against 0.26%).
- Against the market: long side 0.19% a year (Sharpe 0.15), short side 0.10% (Sharpe 0.08; positive = its names lagged the market); long share 66%. Raw: long 8.03%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 185% | 0.48% | 0.43 | 0.36 |
| mid | -214% | -0.55% | -0.42 | 0.31 |
| high | 129% | 0.33% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.093% | 35.9% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.083% | 32.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.082% | 31.7% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.081% | 31.1% | 2517 |
| ESV@2004-01-02 |  | -0.080% | -30.9% | 1658 |
| AAPL@2004-01-02 | AAPL | 0.078% | 30.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.071% | 27.4% | 1574 |
| IPAR@2004-01-02 | IPAR | 0.066% | 25.6% | 2517 |
| FB@2012-05-18 | FB | 0.064% | 24.8% | 2162 |
| MRTN@2004-01-02 | MRTN | 0.062% | 24.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00747 | -91.8% | 0.6858% | 26.5% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00218 | 281.1% | 0.6116% | 23.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00310 | 172.2% | 0.5335% | 20.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00374 | 110.5% | -0.4137% | -16.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1893% | -7.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00246 | 76.3% | -0.1878% | -7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00094 | 199.7% | 0.1873% | 7.2% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00277 | 62.4% | 0.1727% | 6.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00119 | 134.8% | 0.1608% | 6.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00250 | 61.6% | 0.1541% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 1% of the gross P&L (13% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.04%).
- Against the market: long side 0.07% a year (Sharpe 0.11), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 7.91%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 537% | 0.21% | 0.24 | 0.34 |
| mid | -322% | -0.12% | -0.11 | 0.33 |
| high | -115% | -0.04% | -0.06 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.046% | 120.1% | 2014 |
| AVII@2004-01-02 | SRPT | -0.045% | -117.5% | 2328 |
| TSRO@2012-06-28 |  | -0.045% | -117.0% | 1407 |
| WATT@2014-03-28 | WATT | -0.033% | -86.5% | 669 |
| SPWRA@2008-09-30 | SPWR | -0.033% | -85.8% | 2331 |
| TSLA@2010-06-29 | TSLA | 0.033% | 85.2% | 2517 |
| CTRN@2005-05-18 | CTRN | 0.030% | 78.9% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.030% | 78.8% | 1574 |
| TGH@2007-10-10 | TGH | 0.030% | 78.3% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.029% | 74.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00230 | 108.0% | -0.2485% | -64.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00074 | 295.4% | -0.2190% | -57.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00227 | -91.8% | 0.2087% | 54.5% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00221 | -87.3% | 0.1932% | 50.5% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00204 | 92.6% | -0.1890% | -49.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00063 | 281.1% | 0.1782% | 46.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1764% | -46.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00121 | 145.0% | -0.1759% | -46.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00075 | 230.9% | 0.1726% | 45.1% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00215 | 79.9% | -0.1715% | -44.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.03 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **34,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
