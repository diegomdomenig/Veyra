# r2_fl31_voluntary_disclosure_abnormal__w21

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 21.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -158% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | -0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.23 | -0.47 |
| residual Sharpe after momentum and reversal | 0.09 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | -0.06 |
| rank IC x 100 | 0.02 | -0.05 |
| IC t-stat | 0.50 | -1.11 |
| P&L t-stat, gross, unsmoothed | -0.78 | -1.57 |
| Sharpe, gross, best-net half-life | 0.21 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.09** | 0.10 | -0.00 | 0.12 |
| unsmoothed (h0) | -0.23 | -0.34 | 0.06 | -0.00 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.18 | 0.09 | -0.09 | -0.04 | 0.32 | -0.01 | 0.28 | 0.04 | -0.19 | -0.26 | -0.16 | -0.32 | 0.19 | 0.24 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.23 | -1.59% | 1.11% | 8.8% |
| 2 | -1.28 | -0.19 | -1.31% | 0.86% | 6.8% |
| 5 | -1.14 | -0.16 | -1.17% | 0.76% | 6.1% |
| 10 | -0.93 | -0.07 | -0.99% | 0.66% | 5.2% |
| 20 | -0.64 | 0.06 | -0.72% | 0.53% | 4.2% |
| 40 | -0.40 | 0.15 | -0.48% | 0.41% | 3.3% |
| 60 | -0.29 | 0.21 | -0.36% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.03 | 0.05 | 0.06 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.05 | 0.06 | 0.04 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -1.43 | -2.01 | -0.90 | -2.52 | -1.43 | -2.01 |
| 2013 | -0.14 | -0.77 | -1.42 | -0.89 | -2.72 | -0.77 | -1.42 |
| 2014 | -0.05 | 0.84 | 0.25 | -0.87 | -2.43 | 0.84 | 0.25 |
| 2015 | 0.02 | -0.27 | -0.82 | -0.48 | -1.89 | -0.27 | -0.82 |
| 2016 | -0.17 | -0.87 | -1.40 | -1.11 | -2.48 | -0.87 | -1.40 |
| 2017 | 0.14 | 0.90 | 0.33 | -0.49 | -2.10 | 0.90 | 0.33 |
| 2018 | 0.23 | 1.67 | 1.15 | 0.82 | -0.63 | 1.67 | 1.15 |
| 2019 | -0.00 | -0.06 | -0.58 | -0.42 | -1.72 | -0.06 | -0.58 |
| 2020 | 0.05 | 1.71 | 1.31 | 0.80 | -0.16 | 1.71 | 1.31 |
| 2021 | 0.11 | -0.40 | -0.77 | 0.20 | -0.89 | -0.40 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -158% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.31% against 0.26%).
- Against the market: long side 0.10% a year (Sharpe 0.13), short side 0.16% (Sharpe 0.21; positive = its names lagged the market); long share 38%. Raw: long 7.96%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.13% | 0.19 | 0.33 |
| mid | 107% | 0.27% | 0.38 | 0.34 |
| high | -58% | -0.15% | -0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -24.2% | 2285 |
| AMD@2004-01-02 | AMD | 0.042% | 16.3% | 1532 |
| ICPT@2012-10-11 | ICPT | 0.037% | 14.3% | 2014 |
| NVDA@2004-01-02 | NVDA | 0.035% | 13.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.033% | -13.0% | 1491 |
| RGEN@2004-01-02 | RGEN | 0.030% | 11.9% | 1911 |
| TNDM@2013-11-14 | TNDM | -0.030% | -11.6% | 903 |
| RUN@2015-08-05 | RUN | 0.030% | 11.6% | 1300 |
| MELI@2007-08-10 | MELI | -0.030% | -11.5% | 2517 |
| PCYC@2004-01-02 |  | -0.029% | -11.5% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3155% | 12.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00157 | 199.7% | 0.3145% | 12.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00181 | 140.1% | -0.2541% | -9.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2167% | -8.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00119 | 171.6% | -0.2048% | -8.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1817% | -7.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00105 | 146.0% | 0.1538% | 6.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00159 | 95.9% | -0.1522% | -6.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1461% | -5.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00155 | 92.5% | -0.1430% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.23

- Top 1% of name-days: 121% of the gross P&L (12% of the absolute contributions); top 10 names: 78%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.16% against -0.23%).
- Against the market: long side -0.36% a year (Sharpe -0.59), short side 0.13% (Sharpe 0.17; positive = its names lagged the market); long share 158%. Raw: long 7.50%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.03% | 0.05 | 0.32 |
| mid | 84% | -0.20% | -0.30 | 0.33 |
| high | 29% | -0.07% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.054% | -23.2% | 2014 |
| ITCI@2014-01-31 | ITCI | -0.042% | 18.3% | 1595 |
| NKTR@2004-01-02 | NKTR | -0.036% | 15.4% | 2517 |
| GME@2004-01-02 | GME | -0.036% | 15.3% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.034% | -14.5% | 1742 |
| VNDA@2006-04-12 | VNDA | -0.033% | 14.1% | 2098 |
| LCC@2005-09-27 | AAL | -0.033% | 14.0% | 2516 |
| NLNK@2011-11-11 | NLNK | -0.032% | 13.6% | 1049 |
| EVH@2015-06-05 | EVH | -0.030% | 12.7% | 1300 |
| MELI@2007-08-10 | MELI | -0.029% | 12.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2177% | -9.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00073 | 295.4% | -0.2148% | 9.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00091 | 199.7% | 0.1824% | -7.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00105 | 172.2% | -0.1809% | 7.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00063 | 281.1% | 0.1765% | -7.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1550% | 6.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00086 | 170.8% | -0.1469% | 6.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00101 | 140.1% | -0.1412% | 6.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00100 | 130.0% | 0.1296% | -5.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00137 | 92.6% | 0.1268% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.05 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **31,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
