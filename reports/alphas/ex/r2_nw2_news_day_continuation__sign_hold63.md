# r2_nw2_news_day_continuation__sign_hold63

sign(z[k]) on HARDF, non-earnings days with |z[k]| >= 0.5, held flat over k+1 .. k+63.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.21 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.29 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 15% / 14% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.17 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.13 |
| residual Sharpe after momentum and reversal | 0.21 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.18 |
| rank IC x 100 | 0.09 | 0.08 |
| IC t-stat | 2.09 | 1.73 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.40 |
| Sharpe, gross, best-net half-life | 0.24 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.26 | **0.21** | 0.11 | -0.03 | 0.16 |
| unsmoothed (h0) | 0.18 | 0.25 | 0.07 | -0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.05 | 0.03 | -0.02 | -0.03 | 0.39 | 0.08 | 0.14 | 0.10 | -0.15 | -0.13 | -0.07 | -0.04 | 0.09 | 0.18 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.18 | -0.98% | 0.99% | 7.9% |
| 2 | -0.52 | 0.17 | -0.76% | 0.75% | 6.0% |
| 5 | -0.46 | 0.17 | -0.66% | 0.66% | 5.2% |
| 10 | -0.37 | 0.21 | -0.53% | 0.58% | 4.6% |
| 20 | -0.29 | 0.25 | -0.40% | 0.49% | 3.9% |
| 40 | -0.24 | 0.26 | -0.31% | 0.41% | 3.3% |
| 60 | -0.23 | 0.24 | -0.30% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.07 | 0.06 | 0.06 | 0.06 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.08 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.61 | 0.03 | -1.24 | -2.27 | 0.69 | 0.15 |
| 2013 | 0.12 | -0.74 | -1.38 | -0.02 | -1.03 | -0.61 | -1.21 |
| 2014 | 0.08 | -0.04 | -0.57 | 0.45 | -0.48 | -0.25 | -0.73 |
| 2015 | 0.12 | -0.29 | -0.82 | -0.70 | -1.60 | -0.19 | -0.68 |
| 2016 | -0.10 | -0.07 | -0.59 | -0.80 | -1.64 | -0.20 | -0.69 |
| 2017 | 0.20 | 1.50 | 0.94 | 1.51 | 0.54 | 1.63 | 1.10 |
| 2018 | 0.23 | 1.42 | 0.87 | 0.83 | -0.04 | 1.57 | 1.05 |
| 2019 | 0.01 | 0.90 | 0.37 | 0.02 | -0.77 | 0.93 | 0.42 |
| 2020 | 0.20 | -0.35 | -0.71 | 0.97 | 0.39 | -0.58 | -0.93 |
| 2021 | 0.13 | 0.22 | -0.27 | 0.24 | -0.63 | 0.14 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.26

- Top 1% of name-days: -19% of the gross P&L (15% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.37% against 0.35%).
- Against the market: long side 0.27% a year (Sharpe 0.24), short side 0.08% (Sharpe 0.08; positive = its names lagged the market); long share 76%. Raw: long 8.14%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.23% | 0.29 | 0.28 |
| mid | 55% | 0.19% | 0.22 | 0.33 |
| high | -21% | -0.07% | -0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.070% | -19.9% | 2014 |
| NVAX@2004-01-02 | NVAX | 0.051% | 14.5% | 945 |
| PBYI@2012-10-19 | PBYI | -0.047% | -13.4% | 1847 |
| CCw@2015-06-19 | CC | 0.042% | 12.1% | 1385 |
| X@2004-01-02 | X | -0.042% | -12.0% | 2517 |
| NTRA@2015-07-02 | NTRA | -0.041% | -11.8% | 838 |
| IMMU@2004-01-02 |  | 0.041% | 11.8% | 926 |
| PRTA@2012-12-21 | PRTA | 0.040% | 11.3% | 1911 |
| BLNK@2018-02-14 | BLNK | 0.039% | 11.1% | 336 |
| HIBB@2004-01-02 | HIBB | 0.038% | 10.7% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00227 | 281.1% | -0.6393% | -18.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00119 | 295.4% | -0.3514% | -10.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00156 | 193.5% | -0.3025% | -8.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00142 | 199.7% | 0.2828% | 8.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00216 | 101.1% | -0.2185% | -6.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00237 | -91.8% | 0.2171% | 6.2% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00157 | 130.0% | -0.2044% | -5.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00152 | 124.5% | -0.1893% | -5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00129 | 146.0% | -0.1890% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00118 | 151.2% | 0.1788% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -116% of the gross P&L (10% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.28% against 0.26%).
- Against the market: long side 0.17% a year (Sharpe 0.13), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 65%. Raw: long 8.05%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 0.47% | 0.53 | 0.25 |
| mid | -43% | -0.11% | -0.12 | 0.32 |
| high | -35% | -0.09% | -0.11 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.072% | 27.3% | 1173 |
| TSLA@2010-06-29 | TSLA | 0.067% | 25.2% | 2483 |
| EROS@2013-11-13 | EROS | 0.065% | 24.7% | 652 |
| X@2004-01-02 | X | -0.051% | -19.3% | 1870 |
| PTLA@2013-05-22 | PTLA | 0.044% | 16.7% | 1220 |
| MDXG@2013-04-25 | MDXG | 0.044% | 16.7% | 791 |
| SPWRA@2008-09-30 | SPWR | -0.043% | -16.3% | 1448 |
| PBYI@2012-10-19 | PBYI | -0.042% | -15.9% | 1417 |
| IMMU@2004-01-02 |  | 0.041% | 15.4% | 619 |
| RETA@2016-05-26 | RETA | 0.041% | 15.4% | 495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00157 | 281.1% | -0.4423% | -16.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00142 | 295.4% | -0.4184% | -15.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00148 | 151.2% | 0.2235% | 8.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00214 | 101.1% | -0.2169% | -8.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2118% | 8.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00265 | -75.9% | 0.2012% | 7.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00153 | 130.4% | -0.1996% | -7.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00271 | -73.5% | 0.1995% | 7.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00197 | -91.8% | 0.1812% | 6.9% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00189 | 92.5% | -0.1752% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.07 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **25,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
