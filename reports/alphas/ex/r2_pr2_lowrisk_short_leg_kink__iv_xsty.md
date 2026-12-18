# r2_pr2_lowrisk_short_leg_kink__iv_xsty

iv63 hinge, neutral also to residual volatility and turnover (liquidity).

Family PX-R, catalogue idea PR2; neutralisation: industry+style:beta,vol,size,resvol,liquidity; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.72 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -176% / 13% / -25% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.19 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 4.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,resvol,liquidity** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style:beta,vol,size,resvol,liquidity** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | -0.01 |
| residual Sharpe after momentum and reversal | 0.57 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.12 |
| rank IC x 100 | 0.31 | 0.72 |
| IC t-stat | 4.19 | 4.96 |
| P&L t-stat, gross, unsmoothed | 1.73 | -0.02 |
| Sharpe, gross, best-net half-life | 0.60 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,resvol,liquidity): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.57** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.56 | 0.51 | 0.04 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.07 | -0.42 | 0.19 | -0.03 | -0.29 | -0.01 | -0.04 | 0.08 | 0.14 | 0.01 | 0.05 | 0.29 | 0.13 | -0.12 | 0.33 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.56 | -0.54% | 1.15% | 9.1% |
| 2 | -0.09 | 0.53 | -0.14% | 0.72% | 5.7% |
| 5 | 0.02 | 0.54 | 0.03% | 0.58% | 4.6% |
| 10 | 0.09 | 0.55 | 0.14% | 0.50% | 4.0% |
| 20 | 0.16 | 0.57 | 0.26% | 0.43% | 3.4% |
| 40 | 0.23 | 0.59 | 0.39% | 0.38% | 3.1% |
| 60 | 0.25 | 0.60 | 0.43% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.32 | 0.30 | 0.30 | 0.31 | 0.32 | 0.32 | 0.31 | 0.32 | 0.33 | 0.32 | 0.33 | 0.33 | 0.32 | 0.31 | 0.33 | 0.32 | 0.31 | 0.30 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.12 | 1.65 | 2.40 | 1.21 | 2.12 | 1.65 |
| 2013 | 0.28 | 1.02 | 0.58 | 0.49 | -0.69 | 1.02 | 0.58 |
| 2014 | 0.20 | 0.99 | 0.60 | 0.59 | -0.57 | 0.99 | 0.60 |
| 2015 | 0.27 | 1.01 | 0.68 | 1.77 | 0.91 | 1.01 | 0.68 |
| 2016 | 0.11 | 0.10 | -0.24 | -0.74 | -1.55 | 0.10 | -0.24 |
| 2017 | 0.26 | 0.54 | 0.13 | -0.69 | -1.80 | 0.54 | 0.13 |
| 2018 | 0.29 | 1.08 | 0.69 | 1.62 | 0.49 | 1.08 | 0.69 |
| 2019 | 0.36 | -0.49 | -0.87 | 0.34 | -0.69 | -0.49 | -0.87 |
| 2020 | 0.19 | -0.72 | -1.04 | -0.53 | -1.25 | -0.72 | -1.04 |
| 2021 | 0.63 | 1.29 | 1.03 | 1.20 | 0.55 | 1.29 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: -176% of the gross P&L (13% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.23% against 1.05%).
- Against the market: long side 0.91% a year (Sharpe 0.90), short side 0.11% (Sharpe 0.07; positive = its names lagged the market); long share 89%. Raw: long 8.78%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.48% | 0.38 | 0.33 |
| mid | 25% | 0.26% | 0.27 | 0.33 |
| high | 29% | 0.31% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.051% | -4.9% | 857 |
| TSLA@2010-06-29 | TSLA | -0.047% | -4.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.042% | 4.1% | 985 |
| SM@2004-01-02 | SM | -0.042% | -4.1% | 2307 |
| SEDG@2015-03-26 | SEDG | -0.042% | -4.0% | 1403 |
| CD@2004-01-02 | CAR | -0.039% | -3.8% | 1059 |
| EXAS@2004-01-02 | EXAS | -0.039% | -3.7% | 2517 |
| RRC@2004-01-02 | RRC | -0.039% | -3.7% | 2330 |
| DALw@2007-04-26 | DAL | 0.038% | 3.6% | 2517 |
| PCR@2004-01-02 | TPC | -0.037% | -3.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2361% | -2.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00263 | -81.4% | -0.2144% | -2.1% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00175 | 119.6% | 0.2095% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1888% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1784% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00097 | 172.2% | -0.1664% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00140 | 112.4% | -0.1569% | -1.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00137 | 108.3% | -0.1489% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00087 | 171.6% | 0.1486% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00083 | 170.8% | -0.1416% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -142% of the gross P&L (13% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 0.99% against 0.86%).
- Against the market: long side 0.73% a year (Sharpe 0.58), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 8.60%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.44% | 0.42 | 0.35 |
| mid | 20% | 0.17% | 0.19 | 0.34 |
| high | 29% | 0.25% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKYW@2004-01-02 | SKYW | -0.044% | -5.1% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.042% | -4.9% | 1696 |
| SM@2004-01-02 | SM | -0.042% | -4.9% | 2307 |
| EXAS@2004-01-02 | EXAS | -0.040% | -4.7% | 2517 |
| PTLA@2013-05-22 |  | -0.038% | -4.4% | 1399 |
| ANAB@2017-01-26 | ANAB | 0.037% | 4.3% | 940 |
| VECO@2004-01-02 | VECO | 0.036% | 4.1% | 2517 |
| CUTR@2004-03-31 | CUTR | -0.035% | -4.1% | 1007 |
| TSLA@2010-06-29 | TSLA | -0.034% | -4.0% | 2517 |
| BLI@2004-01-02 | BIG | -0.034% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2649% | -3.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00190 | 112.2% | 0.2136% | 2.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00156 | 120.1% | 0.1876% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1708% | 2.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00143 | 106.0% | 0.1518% | 1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1341% | -1.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00144 | 89.7% | 0.1291% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00077 | 168.1% | -0.1286% | -1.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00157 | -81.4% | -0.1280% | -1.5% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00113 | 112.4% | -0.1273% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.34 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **8,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
