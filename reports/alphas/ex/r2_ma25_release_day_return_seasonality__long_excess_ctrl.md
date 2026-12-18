# r2_ma25_release_day_return_seasonality__long_excess_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (``__long`` as an excess: the event mean of the industry-relative return minus its mean over all of the last 1,000 sessions, over the event mean's standard error).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.05 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 437% / 12% / 155% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.98 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.22 |
| residual Sharpe after momentum and reversal | -0.19 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.01 |
| rank IC x 100 | -0.08 | -0.16 |
| IC t-stat | -0.98 | -1.26 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.71 |
| Sharpe, gross, best-net half-life | -0.06 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.06 | **-0.19** | 0.04 | 0.04 | 0.03 |
| unsmoothed (h0) | -0.22 | -0.37 | 0.03 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.20 | 0.12 | -0.12 | 0.11 | 0.08 | -0.12 | 0.03 | 0.08 | -0.14 | 0.00 | -0.11 | -0.02 | 0.16 | 0.14 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.71 | -0.22 | -5.19% | 4.71% | 37.3% |
| 2 | -0.48 | -0.09 | -0.71% | 0.33% | 2.6% |
| 5 | -0.46 | -0.10 | -0.69% | 0.29% | 2.3% |
| 10 | -0.46 | -0.10 | -0.67% | 0.27% | 2.1% |
| 20 | -0.44 | -0.10 | -0.65% | 0.25% | 2.0% |
| 40 | -0.42 | -0.07 | -0.60% | 0.25% | 2.0% |
| 60 | -0.40 | -0.06 | -0.58% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | 0.00 | -0.02 | -0.05 | -0.04 | -0.06 | -0.04 | -0.05 | -0.04 | 0.04 | -0.05 | -0.08 | -0.09 | -0.08 | -0.12 | -0.10 | -0.02 | -0.08 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.51 | 1.06 | 0.71 | -4.00 | 1.51 | 1.06 |
| 2013 | -0.42 | -1.07 | -1.54 | -1.83 | -6.47 | -1.07 | -1.54 |
| 2014 | -0.09 | -1.34 | -1.71 | -1.57 | -5.20 | -1.34 | -1.71 |
| 2015 | -0.80 | -1.91 | -2.20 | -1.58 | -4.77 | -1.91 | -2.20 |
| 2016 | -0.10 | 0.89 | 0.55 | -0.64 | -4.22 | 0.89 | 0.55 |
| 2017 | -0.29 | -1.41 | -1.86 | -1.58 | -5.62 | -1.41 | -1.86 |
| 2018 | -0.10 | -0.55 | -0.96 | -0.52 | -4.62 | -0.55 | -0.96 |
| 2019 | 0.11 | 1.40 | 1.04 | 0.76 | -2.88 | 1.40 | 1.04 |
| 2020 | 0.80 | 1.13 | 0.88 | 2.10 | -0.14 | 1.13 | 0.88 |
| 2021 | -0.08 | -0.23 | -0.60 | -0.13 | -4.59 | -0.23 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.06

- Top 1% of name-days: 437% of the gross P&L (12% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.07% against -0.08%).
- Against the market: long side -0.02% a year (Sharpe -0.02), short side -0.06% (Sharpe -0.08; positive = its names lagged the market); long share 21%. Raw: long 7.85%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.06% | -0.08 | 0.34 |
| mid | 308% | -0.25% | -0.30 | 0.33 |
| high | -280% | 0.23% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABFS@2004-01-02 | ARCB | -0.035% | 43.0% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.034% | 41.2% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.032% | -38.4% | 2517 |
| CROX@2006-02-08 | CROX | -0.031% | 37.3% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.030% | -36.3% | 290 |
| NFLX@2004-01-02 | NFLX | -0.029% | 35.7% | 2517 |
| CGNX@2004-01-02 | CGNX | -0.029% | 35.7% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.029% | 34.8% | 1296 |
| QDEL@2004-01-02 | QDEL | -0.028% | 34.5% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.027% | -32.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1572% | -19.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1235% | 15.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1173% | 14.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1136% | -13.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1110% | -13.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00118 | -92.8% | -0.1098% | 13.4% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00159 | 68.6% | -0.1092% | 13.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 130.4% | 0.0995% | -12.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00034 | 295.4% | 0.0991% | -12.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00068 | 134.8% | -0.0913% | 11.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.30% against -0.29%).
- Against the market: long side -0.12% a year (Sharpe -0.18), short side -0.16% (Sharpe -0.21; positive = its names lagged the market); long share 44%. Raw: long 5.21%, short -5.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | -0.24% | -0.36 | 0.26 |
| mid | 107% | -0.31% | -0.39 | 0.26 |
| high | -91% | 0.26% | 0.39 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABFS@2004-01-02 | ARCB | -0.031% | 10.6% | 1916 |
| SGMS@2004-01-02 | SGMS | -0.029% | 10.0% | 1916 |
| NIHD@2004-01-02 | NIHD | -0.028% | 9.6% | 323 |
| BLNK@2018-02-14 | BLNK | 0.027% | -9.4% | 254 |
| ITCI@2014-01-31 | ITCI | 0.026% | -9.1% | 1212 |
| PBYI@2012-10-19 | PBYI | 0.025% | -8.6% | 1402 |
| FOLD@2007-05-31 | FOLD | -0.025% | 8.5% | 1358 |
| CGNX@2004-01-02 | CGNX | -0.024% | 8.1% | 1916 |
| CROX@2006-02-08 | CROX | -0.023% | 8.1% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.023% | -7.9% | 335 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2193% | -7.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00054 | 230.9% | 0.1236% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1225% | -4.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1221% | 4.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1206% | 4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1159% | -4.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1094% | -3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00059 | 170.8% | 0.1009% | -3.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00099 | -89.9% | 0.0894% | -3.1% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00094 | -92.8% | -0.0869% | 3.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.02 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **55,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
