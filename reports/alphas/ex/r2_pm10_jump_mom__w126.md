# r2_pm10_jump_mom__w126

Jumps of the last six months (t-126..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 14% / 88% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.10 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | -0.11 |
| residual Sharpe after momentum and reversal | -0.11 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.04 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 0.74 | 1.07 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.34 |
| Sharpe, gross, best-net half-life | 0.22 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **-0.11** | 0.43 | -0.02 | 0.66 |
| unsmoothed (h0) | -0.03 | -0.01 | 0.31 | -0.21 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.23 | -0.03 | -0.01 | 0.05 | 0.79 | 0.01 | 0.24 | 0.13 | -0.24 | -0.31 | -0.33 | -0.18 | 0.19 | 0.69 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.03 | -1.04% | 0.72% | 5.7% |
| 2 | -0.35 | -0.01 | -0.79% | 0.53% | 4.2% |
| 5 | -0.30 | 0.02 | -0.67% | 0.46% | 3.6% |
| 10 | -0.22 | 0.08 | -0.49% | 0.41% | 3.2% |
| 20 | -0.12 | 0.15 | -0.28% | 0.37% | 2.9% |
| 40 | -0.04 | 0.21 | -0.10% | 0.33% | 2.7% |
| 60 | -0.02 | 0.22 | -0.05% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.09 | 0.07 | 0.06 | 0.06 | 0.07 | 0.09 | 0.07 | 0.07 | 0.08 | 0.10 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.12 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.26 | -0.00 | 0.03 | -0.48 | 0.26 | -0.00 |
| 2013 | 0.30 | 1.19 | 0.86 | 1.44 | 0.83 | 1.19 | 0.86 |
| 2014 | 0.08 | 0.98 | 0.67 | 0.73 | 0.25 | 0.98 | 0.67 |
| 2015 | 0.49 | 0.32 | 0.12 | 0.20 | -0.21 | 0.32 | 0.12 |
| 2016 | -0.52 | -1.94 | -2.22 | -2.00 | -2.56 | -1.94 | -2.22 |
| 2017 | 0.28 | 0.60 | 0.36 | 1.10 | 0.65 | 0.60 | 0.36 |
| 2018 | 0.40 | 0.18 | -0.06 | 0.94 | 0.47 | 0.18 | -0.06 |
| 2019 | -0.18 | -0.46 | -0.69 | -0.63 | -1.10 | -0.46 | -0.69 |
| 2020 | -0.25 | 0.08 | -0.12 | -1.01 | -1.28 | 0.08 | -0.12 |
| 2021 | 0.14 | 1.17 | 0.94 | 0.25 | -0.15 | 1.17 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -12% of the gross P&L (14% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.30% against 0.52%).
- Against the market: long side 0.30% a year (Sharpe 0.20), short side 0.26% (Sharpe 0.21; positive = its names lagged the market); long share 54%. Raw: long 8.11%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.03% | -0.03 | 0.34 |
| mid | 63% | 0.33% | 0.27 | 0.34 |
| high | 43% | 0.22% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.092% | 17.6% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.055% | 10.6% | 336 |
| PRTA@2012-12-21 | PRTA | 0.050% | 9.6% | 1932 |
| OMI@2004-01-02 | OMI | 0.047% | 9.0% | 2367 |
| AMD@2004-01-02 | AMD | 0.037% | 7.2% | 1532 |
| NVAX@2004-01-02 | NVAX | 0.036% | 7.0% | 985 |
| INHX@2004-06-04 |  | 0.036% | 7.0% | 40 |
| OCN@2004-01-02 | OCN | 0.034% | 6.5% | 1125 |
| ACAD@2004-05-27 | ACAD | 0.034% | 6.5% | 2245 |
| AVII@2004-01-02 | SRPT | 0.034% | 6.5% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00194 | 199.7% | 0.3869% | 7.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00246 | 140.1% | 0.3449% | 6.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00181 | 145.0% | 0.2629% | 5.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00260 | 85.8% | 0.2230% | 4.3% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | 0.00075 | 281.1% | 0.2100% | 4.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00184 | 103.9% | 0.1915% | 3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00139 | 134.8% | 0.1879% | 3.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00165 | 109.7% | 0.1812% | 3.5% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00286 | 61.9% | 0.1771% | 3.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00184 | 96.0% | -0.1768% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 562% of the gross P&L (13% of the absolute contributions); top 10 names: -408%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.26% against -0.07%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share -98%. Raw: long 7.85%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.00% | -0.00 | 0.33 |
| mid | -38% | 0.03% | 0.02 | 0.34 |
| high | 137% | -0.10% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.096% | -137.1% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.050% | -71.7% | 1932 |
| ICPT@2004-01-02 | ICPT | 0.042% | -59.6% | 2014 |
| OMI@2004-01-02 | OMI | 0.039% | -55.3% | 2367 |
| PBYI@2012-10-19 | PBYI | -0.038% | 54.6% | 1972 |
| YELL@2004-01-02 | YRCW | -0.038% | 54.0% | 1386 |
| IRTC@2016-10-20 | IRTC | 0.036% | -51.6% | 1048 |
| ESPR@2004-01-02 | ESPR | 0.035% | -49.2% | 1762 |
| BLNK@2018-02-14 | BLNK | 0.034% | -48.7% | 336 |
| CVNA@2017-04-28 | CVNA | 0.030% | -43.2% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00163 | 199.7% | 0.3255% | -46.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3081% | 43.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00174 | 140.1% | 0.2442% | -34.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00173 | 134.8% | 0.2334% | -33.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00222 | 103.9% | 0.2309% | -32.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00135 | 170.8% | -0.2300% | 32.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2018% | 28.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1630% | -23.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00190 | 85.8% | 0.1629% | -23.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00167 | 96.0% | -0.1603% | 22.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.03 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
