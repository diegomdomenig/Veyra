# r2_pa20_midspectrum_pc_flow__loo

PA20 minus the stock's own contribution to the factor returns (leave-self-out: sum_k B_ik w_k H_ik y_i per day).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.08 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4600% / 17% / 1405% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.10 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -3.27 |
| annual return, net of 5 bps | -1.93% |
| daily turnover | 13.4% |
| cost-model cost a year | 5.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.53 | -0.57 |
| residual Sharpe after momentum and reversal | 0.02 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.10 |
| rank IC x 100 | -0.04 | -0.04 |
| IC t-stat | -0.67 | -0.73 |
| P&L t-stat, gross, unsmoothed | -1.83 | -2.00 |
| Sharpe, gross, best-net half-life | 0.01 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.10 | -0.95 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.02** | 0.09 | -0.06 | 0.06 |
| unsmoothed (h0) | -0.53 | -0.38 | -0.03 | -0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.03 | -0.02 | -0.05 | -0.01 | 0.21 | 0.10 | 0.01 | 0.11 | -0.04 | -0.11 | -0.05 | -0.04 | 0.02 | 0.07 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.79 | -0.53 | -12.74% | 11.72% | 93.0% |
| 2 | -4.93 | -0.46 | -8.18% | 7.16% | 56.8% |
| 5 | -3.52 | -0.40 | -5.87% | 4.96% | 39.3% |
| 10 | -2.77 | -0.36 | -4.47% | 3.63% | 28.8% |
| 20 | -2.03 | -0.23 | -3.27% | 2.65% | 21.0% |
| 40 | -1.42 | -0.10 | -2.39% | 1.97% | 15.6% |
| 60 | -1.10 | 0.01 | -1.93% | 1.69% | 13.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.00 | -0.07 | -0.07 | 0.03 | -0.00 | -0.07 | -0.02 | 0.04 | 0.04 | 0.00 | -0.02 | 0.07 | 0.10 | 0.05 | 0.06 | 0.08 | -0.05 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.07 | -1.23 | -0.65 | -12.39 | 0.07 | -1.23 |
| 2013 | -0.11 | 0.67 | -0.71 | -0.83 | -13.03 | 0.67 | -0.71 |
| 2014 | 0.18 | 0.69 | -0.49 | 0.55 | -9.97 | 0.69 | -0.49 |
| 2015 | 0.11 | 0.26 | -0.98 | 0.59 | -8.47 | 0.26 | -0.98 |
| 2016 | -0.10 | -1.40 | -2.79 | -1.42 | -9.99 | -1.40 | -2.79 |
| 2017 | -0.03 | 0.38 | -1.03 | -0.34 | -10.26 | 0.38 | -1.03 |
| 2018 | -0.21 | 1.88 | 0.68 | -1.20 | -10.93 | 1.88 | 0.68 |
| 2019 | 0.11 | -0.22 | -1.36 | 1.24 | -7.92 | -0.22 | -1.36 |
| 2020 | -0.30 | -1.27 | -2.02 | -1.38 | -6.12 | -1.27 | -2.02 |
| 2021 | -0.01 | -0.07 | -0.97 | -1.08 | -8.30 | -0.07 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -4600% of the gross P&L (17% of the absolute contributions); top 10 names: 1405%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.14% against 0.01%).
- Against the market: long side -0.21% a year (Sharpe -0.14), short side 0.23% (Sharpe 0.16; positive = its names lagged the market); long share -1219%. Raw: long 7.66%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2136% | 0.25% | 0.24 | 0.36 |
| mid | 867% | 0.10% | 0.09 | 0.34 |
| high | -2904% | -0.34% | -0.37 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.097% | 829.0% | 2012 |
| DVAX@2004-02-19 | DVAX | 0.062% | 529.6% | 996 |
| SRNE@2013-10-25 | SRNE | -0.053% | -453.1% | 875 |
| CLN@2004-01-02 | CLSN | -0.052% | -447.2% | 19 |
| GME@2004-01-02 | GME | 0.051% | 439.9% | 2283 |
| SDRL@2010-04-15 | SDRL | 0.051% | 436.4% | 1149 |
| MRTX@2013-07-15 | MRTX | 0.049% | 418.6% | 1106 |
| ENDP@2004-01-02 | ENDP | 0.042% | 363.0% | 1942 |
| TWST@2018-10-31 | TWST | -0.042% | -359.4% | 459 |
| CVNA@2017-04-28 | CVNA | -0.041% | -351.9% | 900 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00281 | 281.1% | 0.7886% | 678.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00528 | -81.2% | -0.4287% | -368.7% | yes |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00607 | 68.6% | 0.4168% | 358.4% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00778 | 47.2% | -0.3669% | -315.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3661% | -314.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00732 | 43.1% | -0.3153% | -271.1% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00704 | -42.5% | 0.2991% | 257.2% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00740 | 37.8% | 0.2796% | 240.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00185 | 145.0% | -0.2679% | -230.4% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01128 | -23.6% | -0.2662% | -228.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.63% against -0.77%).
- Against the market: long side -0.54% a year (Sharpe -0.51), short side -0.22% (Sharpe -0.20; positive = its names lagged the market); long share 71%. Raw: long 7.34%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | 0.30% | 0.34 | 0.35 |
| mid | 61% | -0.47% | -0.54 | 0.34 |
| high | 78% | -0.60% | -0.80 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.046% | 6.0% | 1501 |
| ICPT@2012-10-11 | ICPT | -0.044% | 5.7% | 2007 |
| PBYI@2012-10-19 | PBYI | -0.037% | 4.8% | 1949 |
| RAD@2004-01-02 | RAD | -0.034% | 4.5% | 1442 |
| CVNA@2017-04-28 | CVNA | -0.034% | 4.4% | 900 |
| TSRO@2012-06-28 | TSRO | 0.033% | -4.3% | 1363 |
| AERI@2013-10-25 | AERI | -0.032% | 4.2% | 1719 |
| WATT@2014-03-28 | WATT | -0.032% | 4.2% | 667 |
| RVNC@2014-02-06 | RVNC | -0.032% | 4.2% | 1508 |
| CVM@2004-01-02 | CVM | -0.032% | 4.2% | 585 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00092 | 281.1% | -0.2576% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2006% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00101 | 170.8% | -0.1732% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00098 | 168.1% | -0.1652% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00103 | 151.2% | -0.1555% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 130.4% | -0.1277% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1258% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00093 | 134.8% | -0.1254% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00071 | 172.2% | -0.1219% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00088 | 124.5% | -0.1099% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.01 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **36,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
