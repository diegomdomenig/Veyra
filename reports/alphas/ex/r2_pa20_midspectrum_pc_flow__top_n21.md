# r2_pa20_midspectrum_pc_flow__top_n21

Control: 21-session factor momentum of PCs 1-15.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 15% / 29% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.05 |
| residual Sharpe after momentum and reversal | 0.32 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.14 |
| rank IC x 100 | -0.02 | 0.00 |
| IC t-stat | -0.13 | 0.02 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.17 |
| Sharpe, gross, best-net half-life | 0.35 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.32** | 0.46 | -0.15 | 0.40 |
| unsmoothed (h0) | -0.05 | 0.36 | 0.05 | -0.44 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.20 | 0.04 | 0.11 | -0.03 | -0.08 | 0.53 | 0.16 | 0.27 | 0.22 | -0.29 | -0.30 | -0.28 | -0.25 | 0.17 | 0.43 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | -0.05 | -4.65% | 4.22% | 33.5% |
| 2 | -0.85 | -0.17 | -2.77% | 1.97% | 15.6% |
| 5 | -0.68 | -0.17 | -2.21% | 1.40% | 11.1% |
| 10 | -0.50 | -0.09 | -1.63% | 1.09% | 8.7% |
| 20 | -0.28 | 0.05 | -0.95% | 0.85% | 6.8% |
| 40 | -0.04 | 0.23 | -0.14% | 0.68% | 5.4% |
| 60 | 0.10 | 0.35 | 0.36% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.08 | -0.07 | -0.05 | -0.12 | -0.07 | -0.04 | -0.07 | -0.09 | -0.08 | -0.11 | -0.07 | 0.02 | 0.02 | -0.01 | 0.01 | 0.02 | 0.06 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.61 | -1.00 | 0.83 | -1.38 | -0.61 | -1.00 |
| 2013 | 0.25 | 0.91 | 0.51 | 0.67 | -1.72 | 0.91 | 0.51 |
| 2014 | 0.60 | 1.79 | 1.54 | 2.49 | 0.82 | 1.79 | 1.54 |
| 2015 | -0.13 | 1.20 | 1.01 | -0.63 | -2.06 | 1.20 | 1.01 |
| 2016 | -0.68 | -0.35 | -0.65 | -1.14 | -2.62 | -0.35 | -0.65 |
| 2017 | -0.36 | 0.16 | -0.13 | -0.29 | -1.90 | 0.16 | -0.13 |
| 2018 | 0.16 | -0.25 | -0.53 | 0.41 | -1.39 | -0.25 | -0.53 |
| 2019 | -0.68 | -0.21 | -0.50 | -1.84 | -3.30 | -0.21 | -0.50 |
| 2020 | -0.10 | 0.74 | 0.58 | -0.31 | -1.14 | 0.74 | 0.58 |
| 2021 | 0.31 | -0.53 | -0.77 | 0.34 | -0.70 | -0.53 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: -27% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.10% against 1.21%).
- Against the market: long side 0.52% a year (Sharpe 0.24), short side 0.69% (Sharpe 0.39; positive = its names lagged the market); long share 43%. Raw: long 8.38%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.24% | 0.17 | 0.35 |
| mid | 28% | 0.34% | 0.22 | 0.34 |
| high | 52% | 0.63% | 0.45 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.150% | 12.5% | 2013 |
| NVAX@2004-01-02 | NVAX | 0.067% | 5.6% | 958 |
| BODY@2010-10-15 | BODY | -0.048% | -4.0% | 398 |
| FTCH@2018-09-21 | FTCH | 0.042% | 3.5% | 564 |
| GME@2004-01-02 | GME | 0.039% | 3.2% | 2283 |
| BLNK@2018-02-14 | BLNK | -0.039% | -3.2% | 333 |
| KOSS@2004-01-02 | KOSS | 0.036% | 3.0% | 165 |
| CCw@2015-06-19 | CC | 0.035% | 2.9% | 1383 |
| GLOB@2014-07-18 | GLOB | 0.035% | 2.9% | 1509 |
| RUBI@2014-04-02 | MGNI | 0.034% | 2.8% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00467 | 281.1% | 1.3130% | 10.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00413 | 68.6% | 0.2836% | 2.4% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00569 | -48.6% | -0.2762% | -2.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00443 | 61.6% | 0.2729% | 2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00293 | 86.9% | 0.2542% | 2.1% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00512 | -48.6% | -0.2487% | -2.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00182 | 109.7% | -0.1997% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00067 | 295.4% | -0.1967% | -1.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00284 | -62.9% | -0.1789% | -1.5% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00371 | 47.2% | 0.1750% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -22% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.23% against -0.18%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 31%. Raw: long 7.83%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -114% | 0.20% | 0.15 | 0.35 |
| mid | 8% | -0.01% | -0.01 | 0.34 |
| high | 207% | -0.37% | -0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.043% | 23.8% | 2203 |
| CRR@2004-01-02 | CRR | -0.034% | 18.9% | 1721 |
| IRBT@2005-11-09 | IRBT | 0.034% | -18.8% | 2517 |
| AG@2010-12-15 | AG | 0.034% | -18.7% | 2238 |
| ICPT@2012-10-11 | ICPT | 0.033% | -18.3% | 2008 |
| VRX@2004-01-02 | BHC | -0.032% | 18.0% | 2517 |
| SIG@2004-11-16 | SIG | -0.032% | 17.9% | 2517 |
| TASR@2004-01-02 | AXON | 0.029% | -16.1% | 2265 |
| GLNG@2004-01-02 | GLNG | 0.028% | -15.4% | 2517 |
| YELL@2004-01-02 | YRCW | 0.027% | -14.9% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00108 | 281.1% | 0.3024% | -16.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1891% | -10.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00107 | 172.2% | -0.1841% | 10.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00200 | 91.1% | 0.1826% | -10.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00153 | 112.4% | -0.1715% | 9.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00258 | 65.2% | 0.1679% | -9.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00241 | 60.8% | 0.1465% | -8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1397% | -7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1363% | 7.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00150 | 87.7% | -0.1318% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.08 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **38,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
