# r2_ps31_ats_signed_move__k1

PS31 main with k = 1 (t-1 only).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.42 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.28 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 13% / 43% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.33 |
| Sharpe, net, traded one session later | -1.49 |
| Sharpe, net of the cost model ($100M) | -3.30 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 18.1% |
| cost-model cost a year | 7.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.47 | 0.29 |
| residual Sharpe after momentum and reversal | 0.42 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.22 |
| rank IC x 100 | 0.00 | -0.05 |
| IC t-stat | 0.06 | -0.90 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.89 |
| Sharpe, gross, best-net half-life | 0.48 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.49 | **0.42** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.47 | 0.43 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.34 | -0.04 | -0.07 | 0.19 | 0.31 | -0.08 | 0.10 | 0.07 | -0.14 | -0.09 | -0.21 | -0.11 | 0.17 | 0.23 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.61 | 0.47 | -16.30% | 16.61% | 131.9% |
| 2 | -7.33 | 0.49 | -9.61% | 10.01% | 79.4% |
| 5 | -4.69 | 0.44 | -6.46% | 6.82% | 54.1% |
| 10 | -3.24 | 0.39 | -4.66% | 4.97% | 39.4% |
| 20 | -2.08 | 0.39 | -3.25% | 3.61% | 28.6% |
| 40 | -1.22 | 0.42 | -2.17% | 2.67% | 21.2% |
| 60 | -0.81 | 0.48 | -1.58% | 2.28% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.05 | -0.02 | -0.06 | -0.02 | -0.03 | -0.01 | -0.01 | -0.09 | 0.01 | -0.07 | -0.02 | -0.08 | -0.02 | -0.08 | -0.03 | 0.05 | 0.04 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.39 | -0.57 | -9.68 | -0.80 | -20.09 | -0.30 | -1.18 |
| 2013 | 0.11 | 0.61 | -11.05 | 0.55 | -19.18 | -0.13 | -2.10 |
| 2014 | -0.14 | -0.85 | -9.82 | -1.47 | -17.64 | 0.04 | -1.40 |
| 2015 | -0.16 | 0.45 | -8.58 | -1.04 | -16.38 | -0.11 | -1.95 |
| 2016 | 0.28 | 1.03 | -6.83 | 2.08 | -12.01 | 0.93 | -0.62 |
| 2017 | 0.31 | 1.29 | -9.16 | 2.46 | -17.58 | 1.02 | -0.78 |
| 2018 | 0.18 | 0.88 | -9.25 | 1.63 | -16.32 | 1.01 | -0.62 |
| 2019 | -0.10 | -0.81 | -9.82 | 0.54 | -16.71 | 0.67 | -0.49 |
| 2020 | -0.04 | 1.42 | -3.04 | 0.68 | -7.01 | 0.81 | -0.28 |
| 2021 | -0.02 | 0.72 | -6.17 | 0.31 | -12.57 | 1.03 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.49

- Top 1% of name-days: 151% of the gross P&L (13% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.34% against 0.64%).
- Against the market: long side 0.49% a year (Sharpe 0.53), short side 0.16% (Sharpe 0.24; positive = its names lagged the market); long share 76%. Raw: long 8.36%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.13% | 0.16 | 0.35 |
| mid | 48% | 0.31% | 0.39 | 0.34 |
| high | 31% | 0.20% | 0.30 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.042% | 6.6% | 2283 |
| ALLK@2018-07-19 | ALLK | 0.041% | 6.3% | 609 |
| AVII@2004-01-02 | SRPT | 0.040% | 6.2% | 2327 |
| FLXN@2014-02-12 |  | 0.032% | 4.9% | 1234 |
| ICPT@2012-10-11 | ICPT | 0.031% | 4.9% | 2013 |
| RETA@2016-05-26 | RETA | 0.031% | 4.8% | 837 |
| OSTK@2004-01-02 | OSTK | 0.030% | 4.7% | 2179 |
| PBYI@2012-10-19 | PBYI | 0.030% | 4.7% | 1950 |
| ESPR@2013-06-26 | ESPR | 0.029% | 4.5% | 1761 |
| APOG@2004-01-02 | APOG | -0.028% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00231 | 199.7% | 0.4607% | 7.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00180 | 146.0% | 0.2632% | 4.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00235 | 110.5% | 0.2593% | 4.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2303% | 3.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00157 | 140.1% | -0.2197% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00139 | 134.8% | 0.1878% | 2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00061 | 295.4% | 0.1804% | 2.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00155 | -91.8% | 0.1427% | 2.2% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00112 | 124.5% | 0.1397% | 2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00151 | -87.3% | 0.1315% | 2.1% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 105% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.37% against 0.56%).
- Against the market: long side 0.25% a year (Sharpe 0.32), short side 0.31% (Sharpe 0.45; positive = its names lagged the market); long share 45%. Raw: long 8.14%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.02% | -0.02 | 0.35 |
| mid | 81% | 0.45% | 0.62 | 0.33 |
| high | 23% | 0.13% | 0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.036% | -6.4% | 1594 |
| PTCT@2013-06-20 | PTCT | -0.035% | -6.3% | 1824 |
| BLUE@2013-06-19 | BLUE | 0.032% | 5.6% | 1867 |
| HTI@2004-11-01 | HALO | 0.031% | 5.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.031% | -5.5% | 980 |
| ICPT@2012-10-11 | ICPT | 0.029% | 5.2% | 2012 |
| GEB@2004-01-02 | INO | 0.029% | 5.2% | 1303 |
| PCR@2004-01-02 | TPC | 0.029% | 5.1% | 2517 |
| CHEF@2011-07-28 | CHEF | -0.028% | -5.0% | 795 |
| RRC@2004-01-02 | RRC | -0.025% | -4.4% | 2329 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00089 | 281.1% | 0.2513% | 4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2268% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2007% | -3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1792% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00099 | 172.2% | 0.1698% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1468% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00101 | 134.8% | 0.1360% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1209% | 2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00095 | 110.5% | 0.1054% | 1.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00084 | 124.5% | 0.1041% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.03 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **27,176**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
