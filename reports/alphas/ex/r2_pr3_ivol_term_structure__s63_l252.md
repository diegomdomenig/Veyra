# r2_pr3_ivol_term_structure__s63_l252

Minus ln(iv_63 / iv_252 before it): a slow rise.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.25 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.17 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -478% / 13% / -340% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.04 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | -0.04 |
| residual Sharpe after momentum and reversal | -0.25 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.06 |
| rank IC x 100 | -0.09 | 0.17 |
| IC t-stat | -0.93 | 2.07 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.13 |
| Sharpe, gross, best-net half-life | -0.07 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.45 |
| best-net half-life | 40 | 20 |
| style R² | 0.55 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.06 | **-0.25** | 0.19 | 0.01 | 0.17 |
| unsmoothed (h0) | -0.07 | -0.25 | 0.17 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.47 | -0.09 | -0.00 | 0.38 | 0.42 | -0.03 | 0.25 | -0.21 | -0.36 | -0.34 | -0.45 | -0.35 | 0.34 | 0.55 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.07 | -1.45% | 1.04% | 8.3% |
| 2 | -0.49 | -0.07 | -1.04% | 0.63% | 5.0% |
| 5 | -0.44 | -0.07 | -0.92% | 0.51% | 4.1% |
| 10 | -0.40 | -0.06 | -0.83% | 0.45% | 3.6% |
| 20 | -0.37 | -0.06 | -0.78% | 0.41% | 3.2% |
| 40 | -0.36 | -0.07 | -0.79% | 0.38% | 3.0% |
| 60 | -0.36 | -0.08 | -0.82% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.12 | -0.12 | -0.11 | -0.11 | -0.11 | -0.11 | -0.11 | -0.11 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.04 | -1.53 | -0.41 | -1.39 | -0.97 | -1.45 |
| 2013 | -0.08 | 0.73 | 0.24 | 0.10 | -0.86 | 0.83 | 0.36 |
| 2014 | -0.27 | -0.66 | -1.14 | -0.80 | -1.68 | -0.61 | -1.06 |
| 2015 | 0.03 | -0.26 | -0.56 | -0.42 | -1.04 | -0.17 | -0.44 |
| 2016 | -0.21 | -1.87 | -2.22 | -1.76 | -2.48 | -1.96 | -2.26 |
| 2017 | -0.03 | -0.16 | -0.58 | -0.04 | -0.84 | -0.09 | -0.50 |
| 2018 | 0.32 | 0.17 | -0.15 | 0.26 | -0.37 | -0.00 | -0.30 |
| 2019 | -0.17 | -0.47 | -0.92 | -0.84 | -1.77 | -0.32 | -0.73 |
| 2020 | 0.55 | 1.60 | 1.40 | 1.55 | 1.18 | 1.51 | 1.33 |
| 2021 | -0.72 | -0.67 | -0.92 | -0.56 | -1.01 | -0.72 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.06

- Top 1% of name-days: -478% of the gross P&L (13% of the absolute contributions); top 10 names: -340%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.35% against -0.12%).
- Against the market: long side 0.29% a year (Sharpe 0.23), short side -0.39% (Sharpe -0.35; positive = its names lagged the market); long share -268%. Raw: long 8.14%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 432% | -0.53% | -0.58 | 0.33 |
| mid | 10% | -0.01% | -0.01 | 0.33 |
| high | -342% | 0.42% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.097% | -79.6% | 985 |
| TSLA@2010-06-29 | TSLA | 0.065% | -52.9% | 2402 |
| NFLX@2004-01-02 | NFLX | 0.048% | -39.6% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.045% | -37.2% | 2382 |
| OMI@2004-01-02 | OMI | 0.044% | -36.3% | 2367 |
| ALNY@2004-05-28 | ALNY | 0.040% | -33.1% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.039% | -31.8% | 758 |
| PBYI@2012-10-19 | PBYI | -0.037% | 30.2% | 1710 |
| DXCM@2005-04-14 | DXCM | 0.037% | -30.0% | 2402 |
| MRNA@2018-12-07 | MRNA | 0.036% | -29.7% | 284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00155 | 230.9% | 0.3589% | -29.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00190 | 145.0% | 0.2757% | -22.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00314 | -64.0% | -0.2013% | 16.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00305 | 64.9% | 0.1977% | -16.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00123 | 151.2% | 0.1862% | -15.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00157 | 112.4% | 0.1759% | -14.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00104 | 168.1% | 0.1746% | -14.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00222 | 68.1% | 0.1510% | -12.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00186 | 81.4% | 0.1510% | -12.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00175 | 84.4% | 0.1476% | -12.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -328% of the gross P&L (12% of the absolute contributions); top 10 names: -257%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.40% against -0.16%).
- Against the market: long side 0.27% a year (Sharpe 0.22), short side -0.42% (Sharpe -0.37; positive = its names lagged the market); long share -174%. Raw: long 8.14%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 370% | -0.57% | -0.62 | 0.33 |
| mid | 93% | -0.14% | -0.14 | 0.33 |
| high | -363% | 0.56% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.099% | -63.6% | 985 |
| TSLA@2010-06-29 | TSLA | 0.058% | -37.4% | 2402 |
| NFLX@2004-01-02 | NFLX | 0.046% | -29.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.046% | -29.6% | 1250 |
| ENPH@2012-03-30 | ENPH | 0.046% | -29.4% | 758 |
| OMI@2004-01-02 | OMI | 0.035% | -22.4% | 2367 |
| GDOT@2010-07-22 | GDOT | 0.034% | -22.2% | 2382 |
| ALNY@2004-05-28 | ALNY | 0.034% | -21.9% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.033% | -21.0% | 2454 |
| TKMR@2010-11-15 | ABUS | -0.032% | 20.5% | 202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00186 | 145.0% | 0.2697% | -17.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00147 | 168.1% | 0.2468% | -15.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 230.9% | 0.2307% | -14.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00235 | 95.2% | 0.2241% | -14.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00284 | 64.9% | 0.1845% | -11.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00283 | -64.0% | -0.1812% | 11.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1673% | -10.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00138 | 119.6% | -0.1654% | 10.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00197 | 81.4% | 0.1605% | -10.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00139 | 112.4% | 0.1564% | -10.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.02 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **6,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
