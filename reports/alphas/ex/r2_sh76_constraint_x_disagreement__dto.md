# r2_sh76_constraint_x_disagreement__dto

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); DIS from turnover only (catalogue variant).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -115% / 12% / -40% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | -0.0094 / -4.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.01 |
| residual Sharpe after momentum and reversal | 0.35 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.13 |
| rank IC x 100 | 0.15 | 0.53 |
| IC t-stat | 1.41 | 3.37 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.03 |
| Sharpe, gross, best-net half-life | 0.21 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.21 | **0.35** | -0.09 | -0.06 | 0.04 |
| unsmoothed (h0) | 0.14 | 0.23 | -0.09 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.06 | -0.37 | -0.10 | 0.20 | -0.79 | -0.16 | 0.04 | -0.10 | 0.12 | 0.19 | 0.17 | 0.25 | 0.12 | -0.27 | 0.73 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.14 | -0.62% | 0.70% | 5.6% |
| 2 | -0.20 | 0.12 | -0.47% | 0.49% | 3.9% |
| 5 | -0.17 | 0.11 | -0.41% | 0.42% | 3.4% |
| 10 | -0.15 | 0.12 | -0.35% | 0.38% | 3.0% |
| 20 | -0.11 | 0.14 | -0.26% | 0.35% | 2.7% |
| 40 | -0.06 | 0.18 | -0.14% | 0.33% | 2.6% |
| 60 | -0.03 | 0.21 | -0.07% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.17 | 0.15 | 0.14 | 0.14 | 0.15 | 0.16 | 0.15 | 0.16 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.55 | 0.28 | 0.96 | 0.48 | 0.55 | 0.28 |
| 2013 | 0.14 | -0.58 | -0.88 | -0.34 | -0.90 | -0.58 | -0.88 |
| 2014 | -0.17 | 1.35 | 1.07 | 1.07 | 0.52 | 1.35 | 1.07 |
| 2015 | 0.24 | 1.96 | 1.66 | 1.35 | 0.83 | 1.96 | 1.66 |
| 2016 | 0.65 | 1.99 | 1.70 | 1.93 | 1.42 | 1.99 | 1.70 |
| 2017 | -0.01 | 0.21 | -0.09 | 0.30 | -0.21 | 0.21 | -0.09 |
| 2018 | -0.15 | -0.23 | -0.52 | 0.15 | -0.37 | -0.23 | -0.52 |
| 2019 | 0.35 | 1.01 | 0.69 | 1.00 | 0.47 | 1.01 | 0.69 |
| 2020 | -0.66 | -2.38 | -2.55 | -2.47 | -2.74 | -2.38 | -2.55 |
| 2021 | 0.77 | 1.13 | 0.94 | 0.56 | 0.25 | 1.13 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.21

- Top 1% of name-days: -115% of the gross P&L (12% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.53% against 0.50%).
- Against the market: long side 0.57% a year (Sharpe 0.48), short side -0.10% (Sharpe -0.06; positive = its names lagged the market); long share 122%. Raw: long 8.44%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 648% | 3.24% | 0.83 | 0.34 |
| mid | -284% | -1.42% | -0.63 | 0.34 |
| high | -264% | -1.32% | -0.73 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.079% | -15.8% | 2517 |
| GME@2004-01-02 | GME | 0.047% | 9.5% | 2285 |
| CD@2004-01-02 | CAR | -0.047% | -9.4% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.046% | 9.1% | 1911 |
| UBNT@2011-10-14 | UI | 0.044% | 8.9% | 2307 |
| SYNA@2004-01-02 | SYNA | -0.043% | -8.7% | 2517 |
| CDIS@2004-01-02 | HLX | -0.042% | -8.5% | 1968 |
| SQ@2015-11-19 | SQ | -0.042% | -8.4% | 1279 |
| AMD@2004-01-02 | AMD | -0.042% | -8.3% | 1532 |
| EXAS@2004-01-02 | EXAS | -0.040% | -8.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00140 | 171.6% | -0.2406% | -4.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00128 | 121.7% | 0.1553% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00126 | 119.6% | 0.1501% | 3.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00217 | 68.7% | 0.1489% | 3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1411% | 2.8% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00173 | 81.1% | 0.1406% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00118 | 112.4% | -0.1329% | -2.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00150 | 79.9% | 0.1199% | 2.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00143 | -82.8% | -0.1188% | -2.4% | yes |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00154 | -73.9% | -0.1141% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -190% of the gross P&L (12% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.40% against 0.33%).
- Against the market: long side 0.46% a year (Sharpe 0.40), short side -0.19% (Sharpe -0.11; positive = its names lagged the market); long share 170%. Raw: long 8.33%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 937% | 3.05% | 0.82 | 0.32 |
| mid | -417% | -1.35% | -0.67 | 0.34 |
| high | -420% | -1.37% | -0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.077% | -23.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.043% | -13.1% | 2328 |
| CD@2004-01-02 | CAR | -0.041% | -12.5% | 2517 |
| TTWO@2004-01-02 | TTWO | -0.040% | -12.2% | 2517 |
| AMD@2004-01-02 | AMD | -0.037% | -11.3% | 1532 |
| PRTA@2012-12-21 | PRTA | 0.036% | 11.2% | 1911 |
| SEDG@2015-03-26 | SEDG | -0.036% | -11.1% | 1449 |
| SQ@2015-11-19 | SQ | -0.036% | -11.1% | 1279 |
| ETSY@2015-04-16 | ETSY | -0.034% | -10.6% | 1449 |
| CDIS@2004-01-02 | HLX | -0.034% | -10.5% | 1968 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2164% | 6.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00121 | 171.6% | -0.2071% | -6.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1693% | -5.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00119 | 119.6% | 0.1419% | 4.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00169 | 74.6% | 0.1263% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1180% | -3.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00167 | 68.7% | 0.1145% | 3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00104 | 108.3% | -0.1126% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00097 | 112.4% | -0.1096% | -3.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00105 | 101.1% | 0.1066% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.30 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **78,843**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
