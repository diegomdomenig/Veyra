# r2_ps14_liq_matched_horizon_rev__int

Interaction alone: (Z_2 - Z_10) * (slow - 0.5) to t-1 (the main minus the 50/50 blend).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -84% / 16% / 37% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.48% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.53 | -0.32 |
| residual Sharpe after momentum and reversal | 0.51 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.67 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.55 | -0.17 |
| P&L t-stat, gross, unsmoothed | -1.63 | -0.99 |
| Sharpe, gross, best-net half-life | 0.58 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.51** | 0.31 | -0.04 | 0.37 |
| unsmoothed (h0) | -0.53 | -0.45 | 0.02 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.06 | 0.04 | -0.02 | -0.06 | 0.58 | 0.04 | 0.20 | 0.28 | -0.22 | -0.29 | -0.18 | -0.21 | 0.14 | 0.44 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.78 | -0.53 | -9.97% | 8.95% | 71.0% |
| 2 | -3.92 | -0.35 | -6.21% | 5.40% | 42.9% |
| 5 | -2.79 | -0.28 | -4.67% | 3.96% | 31.4% |
| 10 | -1.93 | -0.08 | -3.43% | 3.03% | 24.0% |
| 20 | -1.10 | 0.21 | -2.12% | 2.28% | 18.1% |
| 40 | -0.46 | 0.46 | -0.99% | 1.72% | 13.6% |
| 60 | -0.17 | 0.58 | -0.39% | 1.48% | 11.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | 0.01 | -0.00 | 0.05 | 0.04 | 0.05 | 0.11 | 0.11 | 0.00 | 0.01 | 0.06 | -0.01 | -0.03 | -0.02 | 0.00 | 0.04 | 0.14 | 0.17 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -1.38 | -2.39 | -1.20 | -9.73 | -1.38 | -2.39 |
| 2013 | -0.11 | 1.71 | 0.73 | 0.08 | -9.42 | 1.71 | 0.73 |
| 2014 | -0.21 | 1.89 | 1.22 | -0.90 | -7.73 | 1.89 | 1.22 |
| 2015 | 0.21 | 1.13 | 0.48 | 0.01 | -6.27 | 1.13 | 0.48 |
| 2016 | -0.13 | -1.59 | -2.46 | -1.85 | -8.18 | -1.59 | -2.46 |
| 2017 | -0.03 | 0.37 | -0.55 | -0.25 | -9.06 | 0.37 | -0.55 |
| 2018 | 0.20 | 1.51 | 0.62 | -0.11 | -7.93 | 1.51 | 0.62 |
| 2019 | 0.08 | 1.03 | 0.23 | 0.58 | -6.66 | 1.03 | 0.23 |
| 2020 | 0.06 | 0.47 | -0.10 | 0.08 | -3.98 | 0.47 | -0.10 |
| 2021 | -0.21 | 0.43 | -0.20 | -1.59 | -6.20 | 0.43 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -84% of the gross P&L (16% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.24% against 1.33%).
- Against the market: long side 0.88% a year (Sharpe 0.55), short side 0.48% (Sharpe 0.35; positive = its names lagged the market); long share 65%. Raw: long 8.73%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.36% | 0.31 | 0.33 |
| mid | 27% | 0.36% | 0.28 | 0.34 |
| high | 46% | 0.61% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.171% | 12.8% | 2014 |
| ALLK@2018-07-19 | ALLK | 0.075% | 5.6% | 610 |
| AVII@2004-01-02 | SRPT | -0.071% | -5.3% | 2328 |
| TNDM@2013-11-14 | TNDM | 0.066% | 4.9% | 903 |
| MOXC@2016-11-15 | MOXC | 0.065% | 4.8% | 85 |
| STRP@2013-08-01 |  | 0.064% | 4.8% | 565 |
| APPY@2007-08-28 | RIOT | 0.063% | 4.7% | 439 |
| TSLA@2010-06-29 | TSLA | 0.062% | 4.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.055% | 4.1% | 989 |
| CRBP@2015-04-16 | CRBP | -0.052% | -3.9% | 859 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00538 | 281.1% | 1.5109% | 11.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00462 | 199.7% | -0.9221% | -6.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00564 | 110.5% | 0.6230% | 4.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00680 | 51.3% | -0.3490% | -2.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00368 | 85.8% | -0.3160% | -2.4% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00842 | -35.6% | 0.3002% | 2.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00461 | 61.6% | 0.2841% | 2.1% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00862 | 30.7% | 0.2644% | 2.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00520 | 47.2% | -0.2454% | -1.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00509 | 46.8% | -0.2381% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: 122% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -0.76% against -0.77%).
- Against the market: long side -0.39% a year (Sharpe -0.46), short side -0.39% (Sharpe -0.45; positive = its names lagged the market); long share 50%. Raw: long 7.49%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -0.45% | -0.56 | 0.33 |
| mid | 31% | -0.24% | -0.29 | 0.33 |
| high | 11% | -0.08% | -0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.033% | 4.3% | 2327 |
| GEB@2004-01-02 | INO | -0.030% | 3.9% | 1305 |
| HEES@2006-01-31 | HEES | -0.030% | 3.8% | 2412 |
| RAD@2004-01-02 | RAD | -0.028% | 3.6% | 1488 |
| AAVL@2014-07-31 | ADVM | -0.026% | 3.4% | 650 |
| WRLD@2004-01-02 | WRLD | -0.026% | 3.4% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.026% | -3.4% | 1740 |
| TKMR@2010-11-15 | ABUS | 0.026% | -3.3% | 443 |
| FL@2004-01-02 | FL | -0.024% | 3.2% | 2517 |
| OMER@2009-10-08 | OMER | -0.023% | 3.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00111 | 172.2% | -0.1907% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1873% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1473% | -1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00134 | 103.9% | -0.1394% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00068 | 199.7% | -0.1357% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00088 | 145.0% | 0.1281% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00044 | 281.1% | 0.1248% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1216% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00103 | 112.4% | 0.1155% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00067 | 168.1% | 0.1131% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.02 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **4,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
