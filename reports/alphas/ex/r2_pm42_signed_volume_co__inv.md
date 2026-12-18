# r2_pm42_signed_volume_co__inv

Quiet months weigh more: sum w sign / TO_j over sum w / TO_j, blocks 2-13.

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.10 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -144% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 4.80 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 4.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.16 |
| residual Sharpe after momentum and reversal | -0.10 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.26 |
| rank IC x 100 | 0.71 | 0.80 |
| IC t-stat | 4.80 | 4.22 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.54 |
| Sharpe, gross, best-net half-life | 0.33 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.84 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.10** | 0.76 | 0.03 | 0.86 |
| unsmoothed (h0) | 0.26 | -0.24 | 0.65 | -0.00 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.13 | 0.12 | 0.02 | -0.03 | -0.05 | 0.87 | -0.05 | 0.46 | 0.16 | -0.37 | -0.38 | -0.23 | -0.28 | 0.33 | 0.84 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.26 | -6.38% | 6.94% | 55.1% |
| 2 | -0.52 | 0.23 | -1.86% | 2.43% | 19.3% |
| 5 | -0.16 | 0.24 | -0.61% | 1.26% | 10.0% |
| 10 | -0.00 | 0.26 | -0.02% | 0.76% | 6.0% |
| 20 | 0.09 | 0.28 | 0.32% | 0.50% | 4.0% |
| 40 | 0.14 | 0.31 | 0.52% | 0.38% | 3.0% |
| 60 | 0.17 | 0.33 | 0.65% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.67 | 0.69 | 0.69 | 0.64 | 0.66 | 0.63 | 0.64 | 0.71 | 0.69 | 0.73 | 0.73 | 0.67 | 0.68 | 0.70 | 0.67 | 0.76 | 0.76 | 0.76 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.10 | -0.12 | -1.04 | -4.25 | 0.10 | -0.12 |
| 2013 | 0.44 | 0.62 | 0.34 | 0.53 | -3.51 | 0.62 | 0.34 |
| 2014 | 0.53 | -0.33 | -0.60 | 0.19 | -3.67 | -0.33 | -0.60 |
| 2015 | 1.61 | 1.64 | 1.49 | 1.24 | -0.69 | 1.64 | 1.49 |
| 2016 | 0.01 | -1.32 | -1.49 | -0.92 | -3.66 | -1.32 | -1.49 |
| 2017 | 0.97 | 0.93 | 0.73 | 1.41 | -1.36 | 0.93 | 0.73 |
| 2018 | 0.99 | 1.14 | 0.96 | 0.91 | -1.64 | 1.14 | 0.96 |
| 2019 | 0.43 | -0.41 | -0.57 | -0.39 | -2.74 | -0.41 | -0.57 |
| 2020 | 0.84 | 0.18 | 0.07 | -0.14 | -1.41 | 0.18 | 0.07 |
| 2021 | 1.16 | 0.92 | 0.78 | 0.87 | -1.14 | 0.92 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -144% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.32% against 1.24%).
- Against the market: long side 1.00% a year (Sharpe 0.52), short side 0.23% (Sharpe 0.12; positive = its names lagged the market); long share 81%. Raw: long 8.87%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.09% | -0.08 | 0.31 |
| mid | 70% | 0.87% | 0.54 | 0.33 |
| high | 38% | 0.47% | 0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.067% | 5.4% | 762 |
| NVAX@2004-01-02 | NVAX | -0.063% | -5.0% | 985 |
| AMC@2013-12-18 | AMC | -0.046% | -3.7% | 1264 |
| NVDA@2004-01-02 | NVDA | 0.045% | 3.6% | 2517 |
| GME@2004-01-02 | GME | -0.044% | -3.6% | 2285 |
| AVII@2004-01-02 | SRPT | 0.044% | 3.6% | 2101 |
| EHTH@2006-10-13 | EHTH | 0.043% | 3.5% | 1824 |
| MPWR@2004-11-19 | MPWR | 0.039% | 3.1% | 2517 |
| ERI@2014-09-22 | CZR | 0.037% | 3.0% | 950 |
| PDC@2004-01-05 | PES | -0.036% | -2.9% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2446% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00143 | 145.0% | 0.2067% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00112 | 170.8% | -0.1910% | -1.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00246 | 73.9% | 0.1813% | 1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00179 | 95.2% | -0.1708% | -1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00171 | 92.4% | -0.1585% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00090 | 172.2% | 0.1543% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00152 | 97.6% | -0.1483% | -1.2% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00256 | 55.9% | 0.1432% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00113 | 124.5% | 0.1402% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -212% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.79% against 0.81%).
- Against the market: long side 0.87% a year (Sharpe 0.54), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 109%. Raw: long 8.74%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.22% | -0.20 | 0.32 |
| mid | 80% | 0.65% | 0.49 | 0.33 |
| high | 47% | 0.38% | 0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -5.6% | 2285 |
| PENN@2004-01-02 | PENN | 0.037% | 4.6% | 2517 |
| OMER@2009-10-08 | OMER | -0.037% | -4.6% | 1515 |
| ENPH@2012-03-30 | ENPH | 0.036% | 4.4% | 762 |
| CLVS@2011-11-16 | CLVS | 0.036% | 4.4% | 1686 |
| TUP@2004-01-02 | TUP | 0.036% | 4.4% | 2368 |
| AVII@2004-01-02 | SRPT | 0.035% | 4.4% | 2101 |
| NVDA@2004-01-02 | NVDA | 0.035% | 4.3% | 2517 |
| WFR@2004-01-02 | SUNE | -0.035% | -4.3% | 671 |
| ABFS@2004-01-02 | ARCB | 0.034% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00155 | 145.0% | 0.2243% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00103 | 193.5% | 0.1992% | 2.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00220 | 77.5% | 0.1702% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00129 | 124.5% | 0.1603% | 2.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00133 | 108.3% | 0.1441% | 1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00121 | 114.4% | -0.1385% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00076 | 168.1% | -0.1284% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1239% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00082 | 146.0% | -0.1191% | -1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00141 | 83.0% | -0.1170% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.73 | 0.92 |

## Trials

Trials in this window, every evaluation counted: **37,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
