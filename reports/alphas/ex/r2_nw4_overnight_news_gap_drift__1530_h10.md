# r2_nw4_overnight_news_gap_drift__1530_h10

As __1530, held 10 sessions.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -443% / 29% / -64% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.06 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.09 |
| residual Sharpe after momentum and reversal | -0.04 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.05 |
| rank IC x 100 | -0.03 | 0.04 |
| IC t-stat | -0.64 | 0.83 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.28 |
| Sharpe, gross, best-net half-life | 0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.06 | **-0.04** | 0.16 | 0.00 | 0.07 |
| unsmoothed (h0) | -0.17 | -0.08 | 0.09 | -0.29 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.04 | 0.03 | -0.01 | 0.04 | 0.27 | -0.04 | 0.09 | 0.08 | -0.08 | -0.08 | -0.04 | -0.04 | 0.10 | 0.10 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.17 | -7.28% | 5.65% | 44.9% |
| 2 | -0.69 | -0.14 | -4.31% | 3.22% | 25.6% |
| 5 | -0.57 | -0.07 | -2.73% | 2.14% | 17.0% |
| 10 | -0.51 | -0.08 | -1.97% | 1.42% | 11.3% |
| 20 | -0.41 | -0.05 | -1.32% | 0.92% | 7.3% |
| 40 | -0.26 | 0.06 | -0.71% | 0.63% | 5.0% |
| 60 | -0.25 | 0.05 | -0.66% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.00 | -0.01 | -0.01 | 0.02 | 0.04 | 0.05 | 0.04 | 0.04 | 0.07 | 0.02 | 0.01 | 0.02 | -0.00 | 0.05 | 0.03 | 0.04 | 0.07 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.35 | -0.05 | -0.39 | -1.42 | 0.28 | -0.09 |
| 2013 | 0.20 | 1.32 | 0.94 | 3.11 | 2.08 | 1.30 | 0.96 |
| 2014 | -0.30 | -0.99 | -1.28 | -1.92 | -2.96 | -0.82 | -1.09 |
| 2015 | -0.04 | -0.57 | -0.93 | -1.79 | -2.66 | -0.74 | -1.07 |
| 2016 | -0.35 | -1.04 | -1.38 | -1.73 | -2.39 | -1.25 | -1.58 |
| 2017 | -0.10 | 1.83 | 1.48 | 0.14 | -0.51 | 2.08 | 1.75 |
| 2018 | -0.01 | 1.35 | 1.04 | -0.44 | -1.26 | 1.41 | 1.11 |
| 2019 | -0.07 | 0.06 | -0.23 | 0.29 | -0.36 | 0.21 | -0.07 |
| 2020 | 0.17 | -0.88 | -1.13 | 0.49 | -0.10 | -1.09 | -1.32 |
| 2021 | 0.21 | -0.03 | -0.33 | 0.39 | -0.17 | -0.01 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.06

- Top 1% of name-days: -443% of the gross P&L (29% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.06% against 0.16%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side 0.14% (Sharpe 0.05; positive = its names lagged the market); long share 29%. Raw: long 7.90%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 357% | 0.59% | 0.37 | 0.27 |
| mid | -196% | -0.32% | -0.17 | 0.34 |
| high | -61% | -0.10% | -0.07 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.202% | -122.9% | 1924 |
| PTCT@2013-06-20 | PTCT | -0.118% | -71.5% | 1820 |
| SRNE@2013-10-25 | SRNE | -0.116% | -70.8% | 873 |
| SAGE@2014-07-18 | SAGE | 0.110% | 66.7% | 1582 |
| ADPT@2014-06-25 | ADPT | 0.109% | 66.5% | 422 |
| IMMU@2004-01-02 |  | 0.109% | 66.0% | 880 |
| ICPT@2012-10-11 | ICPT | 0.099% | 60.4% | 2009 |
| PRTA@2012-12-21 | PRTA | 0.098% | 59.4% | 1895 |
| HRTX@2014-01-23 | HRTX | -0.097% | -59.0% | 1580 |
| ARWR@2004-09-03 | ARWR | -0.096% | -58.5% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00650 | 295.4% | -1.9190% | -116.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00608 | 130.4% | -0.7926% | -48.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01043 | 64.4% | 0.6716% | 40.9% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00900 | 70.0% | 0.6304% | 38.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00847 | 72.9% | 0.6171% | 37.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00957 | 63.2% | -0.6051% | -36.9% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | -0.02764 | 20.6% | -0.5695% | -34.7% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01872 | -30.0% | -0.5614% | -34.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00627 | 88.3% | -0.5536% | -33.7% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01035 | 51.7% | -0.5353% | -32.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 263% of the gross P&L (15% of the absolute contributions); top 10 names: -82%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.80% against -1.38%).
- Against the market: long side -2.98% a year (Sharpe -0.47), short side 1.58% (Sharpe 0.24; positive = its names lagged the market); long share 213%. Raw: long 4.98%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -97% | 1.34% | 0.26 | 0.27 |
| mid | 19% | -0.27% | -0.05 | 0.34 |
| high | 178% | -2.45% | -0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.927% | -67.4% | 83 |
| SLDB@2018-01-26 | SLDB | -0.368% | 26.7% | 10 |
| CLVS@2011-11-16 | CLVS | 0.349% | -25.3% | 258 |
| HRTX@2014-01-23 | HRTX | -0.344% | 25.0% | 231 |
| TCDA@2018-06-28 | TCDA | -0.334% | 24.3% | 34 |
| PRTA@2012-12-21 | PRTA | 0.325% | -23.6% | 151 |
| EPZM@2013-05-31 | EPZM | 0.320% | -23.3% | 204 |
| ALNY@2004-05-28 | ALNY | -0.302% | 22.0% | 313 |
| SGMS@2004-01-02 | SGMS | 0.279% | -20.3% | 230 |
| AMHC@2004-01-02 | TVTY | 0.275% | -20.0% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05715 | 57.0% | 3.2572% | -23.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.05804 | 45.5% | 2.6433% | -19.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03627 | 72.0% | 2.6127% | -19.0% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | 0.06554 | -39.0% | -2.5589% | 18.6% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.08232 | 28.8% | -2.3734% | 17.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.04525 | 51.7% | -2.3397% | 17.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.04944 | 45.9% | -2.2694% | 16.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03225 | 68.1% | 2.1951% | -16.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.05681 | 35.7% | -2.0260% | 14.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03248 | 61.6% | 2.0011% | -14.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.01 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **41,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
