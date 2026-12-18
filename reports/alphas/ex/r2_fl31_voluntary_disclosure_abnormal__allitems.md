# r2_fl31_voluntary_disclosure_abnormal__allitems

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of non-earnings 8-Ks of any item (an item other than 9.01, no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63 (is it voluntary items or any filing?).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.68 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.30 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.28 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 13% / -19% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.68 | -0.68 |
| residual Sharpe after momentum and reversal | -0.30 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.27 |
| rank IC x 100 | -0.04 | -0.08 |
| IC t-stat | -0.90 | -1.72 |
| P&L t-stat, gross, unsmoothed | -2.21 | -2.27 |
| Sharpe, gross, best-net half-life | -0.26 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.26 | **-0.30** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.68 | -0.63 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.05 | -0.04 | 0.07 | -0.04 | 0.03 | -0.05 | 0.02 | 0.00 | 0.01 | -0.06 | -0.07 | -0.10 | -0.02 | 0.03 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | -0.68 | -1.88% | 1.00% | 8.0% |
| 2 | -1.73 | -0.71 | -1.62% | 0.71% | 5.6% |
| 5 | -1.59 | -0.70 | -1.49% | 0.59% | 4.7% |
| 10 | -1.46 | -0.66 | -1.39% | 0.51% | 4.1% |
| 20 | -1.30 | -0.59 | -1.27% | 0.45% | 3.6% |
| 40 | -1.07 | -0.44 | -1.08% | 0.39% | 3.1% |
| 60 | -0.85 | -0.26 | -0.89% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.05 | -0.03 | -0.02 | -0.03 | -0.03 | -0.04 | -0.03 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.07 | -0.05 | -0.04 | -0.05 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.53 | -1.13 | -0.66 | -2.12 | -0.53 | -1.13 |
| 2013 | -0.36 | -0.65 | -1.35 | -2.87 | -4.55 | -0.65 | -1.35 |
| 2014 | 0.14 | 0.36 | -0.27 | 0.37 | -1.16 | 0.36 | -0.27 |
| 2015 | 0.15 | 1.05 | 0.39 | -0.46 | -1.90 | 1.05 | 0.39 |
| 2016 | -0.04 | -1.19 | -1.82 | -0.09 | -1.48 | -1.19 | -1.82 |
| 2017 | -0.04 | -0.89 | -1.56 | -1.48 | -2.93 | -0.89 | -1.56 |
| 2018 | -0.06 | -0.39 | -0.97 | -1.15 | -2.51 | -0.39 | -0.97 |
| 2019 | -0.17 | 0.45 | -0.20 | -0.66 | -1.98 | 0.45 | -0.20 |
| 2020 | -0.05 | -0.66 | -1.11 | -0.57 | -1.59 | -0.66 | -1.11 |
| 2021 | 0.08 | -0.01 | -0.56 | 0.20 | -1.08 | -0.01 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.26

- Top 1% of name-days: 47% of the gross P&L (13% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.27% against -0.28%).
- Against the market: long side -0.17% a year (Sharpe -0.24), short side -0.10% (Sharpe -0.15; positive = its names lagged the market); long share 63%. Raw: long 7.69%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.12% | -0.18 | 0.33 |
| mid | 77% | -0.21% | -0.28 | 0.33 |
| high | -20% | 0.06% | 0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | 19.3% | 2285 |
| ACAD@2004-05-27 | ACAD | 0.045% | -16.0% | 2245 |
| TNDM@2013-11-14 | TNDM | -0.033% | 11.9% | 903 |
| MARA@2014-07-28 | MARA | 0.032% | -11.5% | 251 |
| CWEI@2004-01-02 |  | 0.030% | -10.9% | 1340 |
| X@2004-01-02 | X | 0.030% | -10.9% | 2517 |
| IPOA@2017-09-29 | SPCE | 0.029% | -10.3% | 545 |
| PACB@2010-10-27 | PACB | 0.029% | -10.3% | 881 |
| NNBR@2004-02-06 | NNBR | -0.028% | 10.0% | 1153 |
| OSTK@2004-01-02 | OSTK | -0.027% | 9.8% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3981% | -14.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2374% | -8.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00122 | 145.0% | -0.1771% | 6.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1764% | 6.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00190 | 86.9% | 0.1646% | -5.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00189 | -81.2% | 0.1535% | -5.5% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00136 | 108.0% | 0.1469% | -5.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00158 | 92.5% | -0.1462% | 5.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00083 | 172.2% | -0.1424% | 5.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00160 | 85.3% | -0.1369% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.68

- Top 1% of name-days: 97% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -0.55% against -0.63%).
- Against the market: long side -0.22% a year (Sharpe -0.39), short side -0.39% (Sharpe -0.65; positive = its names lagged the market); long share 36%. Raw: long 7.63%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.30% | -0.49 | 0.32 |
| mid | 58% | -0.37% | -0.58 | 0.33 |
| high | -5% | 0.03% | 0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.039% | -6.2% | 1951 |
| MGNX@2013-10-10 | MGNX | 0.036% | -5.6% | 1742 |
| RRC@2004-01-02 | RRC | -0.028% | 4.4% | 2330 |
| CONN@2004-01-02 | CONN | -0.027% | 4.3% | 1970 |
| KPTI@2013-11-06 | KPTI | -0.027% | 4.3% | 1699 |
| ALNY@2004-05-28 | ALNY | -0.027% | 4.2% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.027% | -4.2% | 674 |
| CRC@2014-12-01 | CRC | -0.027% | 4.2% | 943 |
| AGIO@2013-07-24 | AGIO | 0.026% | -4.2% | 1868 |
| AIMT@2015-08-06 |  | -0.026% | 4.2% | 945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2257% | -3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00108 | 199.7% | 0.2164% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1794% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1725% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1521% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1507% | -2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00095 | 151.2% | 0.1442% | -2.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00097 | 124.5% | -0.1207% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1156% | 1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1059% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.07 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **31,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
