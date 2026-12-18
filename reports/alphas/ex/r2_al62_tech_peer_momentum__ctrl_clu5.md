# r2_al62_tech_peer_momentum__ctrl_clu5

AL62 control: PA5 statistical-cluster momentum, the leave-one-out cluster mean of the PCA residual summed over rows t-5 .. t-1, on AL62's E.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 16% / 13% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.48 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.17% / -1.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | -0.30 |
| residual Sharpe after momentum and reversal | 0.04 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.08 |
| rank IC x 100 | -0.14 | -0.18 |
| IC t-stat | -1.48 | -1.84 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.94 |
| Sharpe, gross, best-net half-life | 0.10 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **0.04** | 0.15 | -0.03 | 0.06 |
| unsmoothed (h0) | -0.08 | 0.02 | -0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.03 | 0.05 | -0.07 | -0.04 | 0.23 | 0.04 | 0.10 | 0.10 | -0.11 | -0.11 | -0.08 | -0.05 | 0.12 | 0.07 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.83 | -0.08 | -7.79% | 7.38% | 58.6% |
| 2 | -2.41 | -0.32 | -5.09% | 4.17% | 33.1% |
| 5 | -1.78 | -0.28 | -3.87% | 3.01% | 23.9% |
| 10 | -1.33 | -0.21 | -3.00% | 2.28% | 18.1% |
| 20 | -0.91 | -0.09 | -2.16% | 1.71% | 13.5% |
| 40 | -0.57 | 0.03 | -1.48% | 1.31% | 10.4% |
| 60 | -0.40 | 0.10 | -1.12% | 1.14% | 9.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.21 | -0.16 | -0.19 | -0.11 | -0.10 | -0.06 | -0.01 | -0.02 | -0.04 | 0.01 | 0.04 | -0.03 | 0.05 | 0.00 | -0.04 | -0.07 | -0.10 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.37 | -0.33 | -0.73 | -5.32 | 0.37 | -0.33 |
| 2013 | -0.96 | 0.08 | -0.63 | -2.76 | -7.59 | 0.08 | -0.63 |
| 2014 | 0.30 | -0.88 | -1.17 | 0.43 | -3.41 | -0.88 | -1.17 |
| 2015 | 0.38 | 2.31 | 1.62 | 2.80 | -1.67 | 2.31 | 1.62 |
| 2016 | -0.25 | 0.73 | 0.07 | -1.03 | -4.94 | 0.73 | 0.07 |
| 2017 | -0.07 | 0.63 | 0.00 | 0.18 | -3.79 | 0.63 | 0.00 |
| 2018 | 0.14 | -0.38 | -0.97 | 0.35 | -3.35 | -0.38 | -0.97 |
| 2019 | -0.15 | -0.17 | -0.76 | -0.06 | -3.98 | -0.17 | -0.76 |
| 2020 | -0.16 | 0.41 | 0.03 | 0.39 | -2.37 | 0.41 | 0.03 |
| 2021 | -0.47 | -0.63 | -1.14 | -0.76 | -3.99 | -0.63 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 121% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.40% against 0.27%).
- Against the market: long side 2.17% a year (Sharpe 0.69), short side -1.92% (Sharpe -0.62; positive = its names lagged the market); long share 864%. Raw: long 10.02%, short -9.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 260% | 0.71% | 0.50 | 0.27 |
| mid | -96% | -0.26% | -0.13 | 0.31 |
| high | -64% | -0.17% | -0.12 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.489% | -179.7% | 2010 |
| SPWRA@2008-09-30 | SPWR | 0.146% | 53.7% | 2327 |
| TNDM@2013-11-14 | TNDM | -0.142% | -52.1% | 897 |
| NVAX@2004-01-02 | NVAX | 0.128% | 46.9% | 892 |
| ROKU@2017-09-28 | ROKU | 0.099% | 36.6% | 813 |
| INGN@2014-02-14 | INGN | 0.098% | 36.0% | 1040 |
| CARA@2014-01-31 | CARA | 0.097% | 35.5% | 793 |
| ARCT@2017-11-16 | ARCT | 0.095% | 34.9% | 351 |
| WFR@2004-01-02 | SUNE | 0.094% | 34.5% | 665 |
| PACB@2010-10-27 | PACB | -0.091% | -33.6% | 867 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.01467 | 281.1% | -4.1227% | -151.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.01614 | 61.6% | -0.9942% | -36.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00477 | 168.1% | 0.8012% | 29.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00857 | 86.9% | 0.7448% | 27.4% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00975 | -69.4% | 0.6764% | 24.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00224 | 295.4% | -0.6606% | -24.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00481 | 130.0% | 0.6254% | 23.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00527 | 87.3% | 0.4601% | 16.9% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.00886 | 50.7% | 0.4491% | 16.5% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01163 | 37.5% | 0.4358% | 16.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -340% of the gross P&L (12% of the absolute contributions); top 10 names: 95%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.14% against -0.16%).
- Against the market: long side 1.18% a year (Sharpe 0.42), short side -1.35% (Sharpe -0.49; positive = its names lagged the market); long share -698%. Raw: long 9.06%, short -9.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.12% | -0.10 | 0.26 |
| mid | 62% | -0.10% | -0.08 | 0.31 |
| high | -34% | 0.05% | 0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.123% | 76.7% | 2010 |
| NVAX@2004-01-02 | NVAX | 0.109% | -67.9% | 886 |
| GEB@2004-01-02 | INO | 0.090% | -56.3% | 1068 |
| SGMO@2004-01-02 | SGMO | -0.085% | 53.3% | 1880 |
| OII@2004-01-02 | OII | -0.074% | 46.2% | 2075 |
| OSTK@2004-01-02 | OSTK | 0.074% | -46.1% | 1772 |
| CCMP@2004-01-02 | CCMP | -0.073% | 45.7% | 2517 |
| CORT@2004-04-14 | CORT | -0.070% | 43.6% | 1067 |
| OMER@2009-10-08 | OMER | -0.068% | 42.6% | 1674 |
| WATT@2014-03-28 | WATT | 0.068% | -42.4% | 665 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00275 | 281.1% | -0.7719% | 48.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00266 | 230.9% | 0.6133% | -38.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00323 | 170.8% | 0.5516% | -34.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00270 | 168.1% | 0.4539% | -28.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00115 | 295.4% | -0.3395% | 21.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00343 | 97.6% | -0.3351% | 20.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00333 | 92.4% | 0.3074% | -19.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00300 | 98.0% | -0.2939% | 18.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00191 | 145.0% | 0.2765% | -17.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00321 | -85.4% | -0.2736% | 17.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.07 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **56,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
