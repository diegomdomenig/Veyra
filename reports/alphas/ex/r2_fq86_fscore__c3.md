# r2_fq86_fscore__c3

Control (one check alone): NI / A_lag above 4 quarters earlier.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -364% / 11% / 123% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.20 |
| residual Sharpe after momentum and reversal | -0.11 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | -0.02 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.84 | 2.20 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.66 |
| Sharpe, gross, best-net half-life | 0.11 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.11** | 0.18 | -0.00 | 0.31 |
| unsmoothed (h0) | -0.10 | -0.45 | 0.19 | 0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | 0.09 | 0.04 | -0.02 | -0.02 | 0.48 | -0.01 | 0.35 | 0.14 | -0.27 | -0.27 | -0.11 | -0.20 | 0.39 | 0.39 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.10 | -0.79% | 0.40% | 3.2% |
| 2 | -0.57 | -0.14 | -0.81% | 0.36% | 2.9% |
| 5 | -0.54 | -0.12 | -0.76% | 0.35% | 2.8% |
| 10 | -0.51 | -0.10 | -0.73% | 0.34% | 2.7% |
| 20 | -0.47 | -0.07 | -0.68% | 0.33% | 2.6% |
| 40 | -0.32 | 0.05 | -0.47% | 0.30% | 2.4% |
| 60 | -0.26 | 0.11 | -0.38% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | -0.25 | -0.71 | 0.36 | -0.27 | -0.25 | -0.71 |
| 2013 | 0.30 | 0.34 | -0.16 | -0.18 | -0.84 | 0.34 | -0.16 |
| 2014 | 0.22 | 1.81 | 1.24 | 0.47 | -0.26 | 1.81 | 1.24 |
| 2015 | 0.57 | 0.98 | 0.64 | 0.95 | 0.53 | 0.98 | 0.64 |
| 2016 | 0.17 | -1.77 | -2.10 | -1.33 | -1.76 | -1.77 | -2.10 |
| 2017 | 0.04 | -0.39 | -0.78 | -0.04 | -0.52 | -0.39 | -0.78 |
| 2018 | -0.12 | 0.77 | 0.36 | -0.72 | -1.23 | 0.77 | 0.36 |
| 2019 | -0.34 | -0.49 | -0.89 | -0.36 | -0.87 | -0.49 | -0.89 |
| 2020 | -0.23 | -0.01 | -0.28 | -0.57 | -0.87 | -0.01 | -0.28 |
| 2021 | 0.44 | 0.87 | 0.53 | 0.72 | 0.30 | 0.87 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -364% of the gross P&L (11% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.26% against 0.16%).
- Against the market: long side 0.17% a year (Sharpe 0.11), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 110%. Raw: long 8.04%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -194% | -0.32% | -0.41 | 0.31 |
| mid | 300% | 0.49% | 0.62 | 0.33 |
| high | -6% | -0.01% | -0.01 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.064% | 39.2% | 2221 |
| SPWRA@2008-09-30 | SPWR | 0.055% | 33.6% | 2290 |
| AMC@2013-12-18 | AMC | -0.047% | -28.9% | 1255 |
| SIG@2004-11-16 | SIG | 0.046% | 28.5% | 2517 |
| GME@2004-01-02 | GME | 0.046% | 28.4% | 2265 |
| ALNY@2004-05-28 | ALNY | -0.046% | -28.3% | 2487 |
| TEX@2004-01-02 | TEX | -0.045% | -27.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.044% | 26.9% | 2225 |
| PBYI@2012-10-19 | PBYI | 0.044% | 26.8% | 1951 |
| CROX@2006-02-08 | CROX | 0.040% | 24.7% | 2229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2673% | 16.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00092 | 170.8% | -0.1565% | -9.6% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00611 | 23.8% | 0.1458% | 9.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00093 | 151.2% | -0.1409% | -8.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00081 | 172.2% | -0.1396% | -8.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00141 | 95.2% | -0.1347% | -8.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | 0.00262 | -47.8% | -0.1252% | -7.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00127 | 95.9% | 0.1223% | 7.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00247 | -48.4% | -0.1199% | -7.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1191% | -7.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 340% of the gross P&L (10% of the absolute contributions); top 10 names: -173%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against -0.14%).
- Against the market: long side -0.19% a year (Sharpe -0.13), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 130%. Raw: long 7.68%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | -0.27% | -0.37 | 0.29 |
| mid | -137% | 0.20% | 0.26 | 0.32 |
| high | 52% | -0.07% | -0.09 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.050% | -34.9% | 2158 |
| EXAS@2004-01-02 | EXAS | 0.047% | -33.0% | 2162 |
| TEX@2004-01-02 | TEX | -0.046% | 31.9% | 2517 |
| GME@2004-01-02 | GME | 0.042% | -29.5% | 2145 |
| SPWRA@2008-09-30 | SPWR | 0.042% | -29.3% | 2254 |
| SIG@2004-11-16 | SIG | 0.040% | -27.6% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.037% | 26.0% | 2420 |
| WFR@2004-01-02 | SUNE | 0.037% | -25.6% | 671 |
| PTCT@2013-06-20 | PTCT | 0.036% | -25.4% | 1661 |
| NVCR@2015-10-02 | NVCR | 0.036% | -25.1% | 1051 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2014% | -14.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1748% | -12.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1589% | -11.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1517% | 10.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1489% | -10.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1282% | 8.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00072 | 171.6% | -0.1230% | 8.6% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00410 | -29.8% | 0.1223% | -8.5% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00220 | 55.4% | 0.1220% | -8.5% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00482 | 23.8% | 0.1150% | -8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.28 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **83,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
