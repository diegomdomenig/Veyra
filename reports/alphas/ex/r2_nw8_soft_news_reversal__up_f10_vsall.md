# r2_nw8_soft_news_reversal__up_f10_vsall

__up_vsall live from 10 event names (read the soft-rise leg on most sessions; a negative result means soft rises continue).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.13 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.10 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3129% / 19% / 1144% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0042 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.03 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.43 | -0.30 |
| residual Sharpe after momentum and reversal | -0.13 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.02 |
| rank IC x 100 | 0.07 | -0.15 |
| IC t-stat | 0.33 | -0.99 |
| P&L t-stat, gross, unsmoothed | -1.34 | -0.94 |
| Sharpe, gross, best-net half-life | -0.03 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.03 | **-0.13** | -0.03 | 0.09 | 0.03 |
| unsmoothed (h0) | -0.43 | -0.64 | 0.01 | 0.26 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.04 | -0.27 | 0.16 | -0.15 | -0.19 | -0.09 | -0.16 | -0.02 | 0.05 | 0.04 | 0.13 | 0.26 | 0.17 | -0.08 | 0.21 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | -0.43 | -7.33% | 5.37% | 42.6% |
| 2 | -1.40 | -0.37 | -4.59% | 3.12% | 24.8% |
| 5 | -1.06 | -0.25 | -2.83% | 1.91% | 15.2% |
| 10 | -0.78 | -0.14 | -1.82% | 1.23% | 9.8% |
| 20 | -0.59 | -0.08 | -1.23% | 0.81% | 6.4% |
| 40 | -0.44 | -0.03 | -0.89% | 0.57% | 4.6% |
| 60 | -0.39 | -0.03 | -0.81% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.11 | 0.11 | 0.25 | 0.41 | 0.39 | 0.31 | 0.06 | -0.05 | 0.03 | 0.13 | 0.14 | 0.18 | 0.01 | -0.04 | -0.11 | -0.08 | 0.11 | 0.17 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.58 | 1.03 | 0.61 | 1.34 | -0.29 | 1.03 | 0.61 |
| 2013 | -0.59 | -2.51 | -2.97 | -0.25 | -2.32 | -2.51 | -2.97 |
| 2014 | 0.43 | 0.19 | -0.44 | -2.64 | -4.86 | 0.19 | -0.44 |
| 2015 | -0.51 | -0.16 | -0.57 | -1.07 | -2.71 | -0.16 | -0.57 |
| 2016 | 0.25 | 2.44 | 2.02 | 2.11 | 0.53 | 2.44 | 2.02 |
| 2017 | 1.46 | -0.29 | -0.75 | 0.09 | -1.53 | -0.29 | -0.75 |
| 2018 | -0.18 | 0.09 | -0.33 | -0.92 | -2.27 | 0.09 | -0.33 |
| 2019 | 1.18 | -1.09 | -1.50 | -1.14 | -2.47 | -1.09 | -1.50 |
| 2020 | -0.10 | -0.94 | -1.22 | -0.86 | -1.81 | -0.94 | -1.22 |
| 2021 | -0.64 | 0.80 | 0.56 | -0.95 | -1.90 | 0.80 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.03

- Top 1% of name-days: 3129% of the gross P&L (19% of the absolute contributions); top 10 names: 1144%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.19% against -0.06%).
- Against the market: long side -0.07% a year (Sharpe -0.06), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 128%. Raw: long 7.80%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1926% | -1.12% | -0.86 | 0.21 |
| mid | -1481% | 0.86% | 0.61 | 0.30 |
| high | -345% | 0.20% | 0.11 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.160% | 275.1% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.114% | 195.7% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.113% | 194.9% | 524 |
| MSFT@2004-01-02 | MSFT | -0.104% | 178.6% | 2517 |
| AMC@2013-12-18 | AMC | 0.101% | -173.5% | 1491 |
| AMZN@2004-01-02 | AMZN | -0.094% | 161.7% | 2517 |
| FB@2012-05-18 | FB | -0.092% | 158.8% | 2162 |
| ZM@2019-04-18 | ZM | -0.089% | 152.8% | 442 |
| CLN@2004-01-02 | CLSN | 0.085% | -145.8% | 20 |
| NVAX@2004-01-02 | NVAX | -0.085% | 145.4% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00914 | -81.2% | 0.7422% | -127.9% | yes |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01774 | -41.2% | 0.7310% | -125.9% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.01737 | 37.5% | -0.6510% | 112.1% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.02840 | -19.7% | 0.5597% | -96.4% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | -0.02312 | 21.1% | -0.4868% | 83.9% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.02243 | -21.1% | 0.4722% | -81.3% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.03613 | 12.7% | -0.4595% | 79.2% |  |
| 2020-03-05 | NVAX@2004-01-02 | NVAX | -0.03115 | 13.7% | -0.4265% | 73.5% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.01043 | 36.0% | -0.3759% | 64.8% |  |
| 2020-08-05 | LVGO@2019-07-25 | LVGO | -0.03122 | -11.4% | 0.3557% | -61.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 374% of the gross P&L (44% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -1.70% against -1.72%).
- Against the market: long side -0.39% a year (Sharpe -0.23), short side -1.33% (Sharpe -0.30; positive = its names lagged the market); long share 23%. Raw: long 6.99%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.40% | -0.19 | 0.21 |
| mid | 44% | -0.76% | -0.32 | 0.27 |
| high | 33% | -0.57% | -0.19 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.231% | -13.4% | 975 |
| RARX@2016-10-26 |  | -0.224% | 13.0% | 269 |
| PAY@2005-04-29 |  | -0.186% | 10.8% | 1641 |
| AMC@2013-12-18 | AMC | -0.146% | 8.5% | 1449 |
| IPOA@2017-09-29 | SPCE | -0.145% | 8.4% | 540 |
| SRNE@2013-10-25 | SRNE | -0.132% | 7.7% | 866 |
| XON@2013-08-08 |  | 0.125% | -7.3% | 1301 |
| MGNX@2013-10-10 | MGNX | 0.124% | -7.2% | 1700 |
| ISIS@2004-01-02 | IONS | -0.124% | 7.2% | 2460 |
| BBBY@2004-01-02 | BBBY | -0.118% | 6.9% | 2439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.02295 | 101.1% | -2.3198% | 13.5% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.03892 | 51.9% | -2.0187% | 11.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01764 | -84.5% | 1.4910% | -8.7% | yes |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.03384 | -38.4% | 1.2992% | -7.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01108 | 95.2% | -1.0554% | 6.1% |  |
| 2020-10-08 | CYTK@2004-04-29 | CYTK | -0.02201 | -42.1% | 0.9276% | -5.4% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.02055 | 44.0% | -0.9050% | 5.3% |  |
| 2019-03-20 | CYTK@2004-04-29 | CYTK | -0.04566 | 19.0% | -0.8694% | 5.1% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02417 | 35.5% | -0.8581% | 5.0% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01686 | -47.8% | 0.8053% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.31 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **66,677**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
