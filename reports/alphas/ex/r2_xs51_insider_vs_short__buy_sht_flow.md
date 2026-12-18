# r2_xs51_insider_vs_short__buy_sht_flow

Doubt test: Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; among names with IB >= 1 only, score SHT; flow inputs throughout (PSI, M_21(a)).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.05 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2621% / 22% / 311% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.52 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | 0.07 |
| residual Sharpe after momentum and reversal | 0.10 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | 0.07 |
| rank IC x 100 | -0.08 | -0.11 |
| IC t-stat | -1.52 | -1.62 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.21 |
| Sharpe, gross, best-net half-life | 0.01 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **0.10** | -0.14 | 0.01 | 0.07 |
| unsmoothed (h0) | -0.04 | 0.05 | -0.12 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.11 | -0.02 | 0.10 | -0.10 | 0.32 | -0.23 | 0.01 | -0.08 | -0.00 | 0.10 | 0.11 | 0.12 | 0.17 | -0.05 | 0.20 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.04 | -1.67% | 1.29% | 10.2% |
| 2 | -0.39 | -0.05 | -1.28% | 0.87% | 6.9% |
| 5 | -0.33 | -0.02 | -1.04% | 0.72% | 5.7% |
| 10 | -0.30 | -0.02 | -0.93% | 0.60% | 4.8% |
| 20 | -0.29 | -0.03 | -0.83% | 0.50% | 3.9% |
| 40 | -0.26 | -0.01 | -0.67% | 0.40% | 3.2% |
| 60 | -0.25 | 0.01 | -0.60% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.11 | -0.09 | -0.08 | -0.09 | -0.08 | -0.10 | -0.10 | -0.08 | -0.09 | -0.09 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.09 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.08 | -1.36 | -0.85 | -1.42 | -1.08 | -1.36 |
| 2013 | 0.02 | 0.77 | 0.49 | 0.97 | 0.38 | 0.77 | 0.49 |
| 2014 | -0.19 | -1.01 | -1.32 | -0.86 | -1.51 | -1.01 | -1.32 |
| 2015 | -0.39 | -1.89 | -2.12 | -1.39 | -1.86 | -1.89 | -2.12 |
| 2016 | -0.05 | 0.26 | -0.01 | -0.57 | -1.01 | 0.26 | -0.01 |
| 2017 | -0.08 | -1.47 | -1.69 | -1.34 | -1.84 | -1.47 | -1.69 |
| 2018 | -0.21 | -0.66 | -0.92 | -0.92 | -1.37 | -0.66 | -0.92 |
| 2019 | 0.10 | 1.32 | 1.06 | 0.81 | 0.32 | 1.32 | 1.06 |
| 2020 | 0.02 | 1.59 | 1.35 | 1.24 | 0.86 | 1.59 | 1.35 |
| 2021 | 0.08 | 2.01 | 1.74 | 1.56 | 1.19 | 2.01 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -2621% of the gross P&L (22% of the absolute contributions); top 10 names: 311%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against 0.02%).
- Against the market: long side 0.04% a year (Sharpe 0.02), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 322%. Raw: long 7.92%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11250% | -2.08% | -0.72 | 0.31 |
| mid | 6761% | 1.25% | 0.52 | 0.33 |
| high | 4589% | 0.85% | 0.53 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.223% | -1208.7% | 1500 |
| CRC@2014-12-01 | CRC | -0.117% | -635.4% | 724 |
| WHR@2004-01-02 | WHR | 0.108% | 584.9% | 2517 |
| FOSL@2004-01-02 | FOSL | 0.106% | 574.8% | 2053 |
| AAVL@2014-07-31 | ADVM | 0.100% | 542.8% | 304 |
| PETD@2004-01-02 | PDCE | -0.100% | -540.1% | 665 |
| MDCO@2004-01-02 |  | 0.094% | 510.5% | 1948 |
| AXSM@2015-11-19 | AXSM | 0.088% | 477.5% | 569 |
| TDSC@2004-01-02 | DDD | 0.083% | 447.4% | 1710 |
| LOGI@2004-01-02 | LOGI | -0.082% | -442.8% | 2404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.01171 | 74.1% | -0.8683% | -470.8% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01207 | -62.3% | 0.7520% | 407.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00388 | 193.5% | 0.7501% | 406.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00753 | -81.4% | 0.6125% | 332.1% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00342 | 170.8% | -0.5836% | -316.5% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00777 | 72.5% | -0.5636% | -305.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00307 | 171.6% | 0.5263% | 285.4% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | -0.01022 | 49.4% | -0.5044% | -273.5% |  |
| 2017-02-03 | ESPR@2013-06-26 | ESPR | -0.01474 | 29.2% | -0.4310% | -233.7% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | -0.00740 | 53.6% | -0.3968% | -215.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 455% of the gross P&L (12% of the absolute contributions); top 10 names: -366%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.24% against -0.13%).
- Against the market: long side 0.73% a year (Sharpe 0.23), short side -0.87% (Sharpe -0.30; positive = its names lagged the market); long share -556%. Raw: long 8.62%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2193% | -2.86% | -0.84 | 0.31 |
| mid | -1582% | 2.06% | 0.81 | 0.33 |
| high | -511% | 0.67% | 0.29 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.270% | -207.2% | 763 |
| AXSM@2015-11-19 | AXSM | 0.222% | -170.8% | 217 |
| CVM@2004-01-02 | CVM | -0.191% | 146.8% | 190 |
| CLR@2007-05-15 | CLR | 0.179% | -137.5% | 1257 |
| ESPR@2013-06-26 | ESPR | -0.168% | 129.1% | 608 |
| AAVL@2014-07-31 | ADVM | 0.161% | -123.8% | 197 |
| TEX@2004-01-02 | TEX | 0.158% | -121.2% | 1557 |
| MAXR@2017-10-10 | MAXR | -0.156% | 120.2% | 291 |
| ENPH@2012-03-30 | ENPH | 0.147% | -112.6% | 63 |
| NVAX@2004-01-02 | NVAX | -0.144% | 110.7% | 116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.02116 | 72.5% | -1.5348% | 118.0% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01831 | -62.3% | 1.1409% | -87.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01001 | 95.1% | 0.9516% | -73.2% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.01748 | -46.8% | 0.8182% | -62.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.01086 | 70.5% | 0.7660% | -58.9% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.01776 | -40.3% | 0.7156% | -55.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00827 | 81.4% | 0.6727% | -51.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01583 | 42.4% | 0.6720% | -51.7% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.01425 | 46.3% | 0.6605% | -50.8% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | -0.01616 | -37.1% | 0.5999% | -46.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.02 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **66,789**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
