# r2_al1_fda_decision_reaction_drift__ap_few

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, companies with at most 3 earlier material approval days in the trailing 1,008 sessions, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.37 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 45% / 155% |
| rank IC (1 session ahead), mean | 0.0516 |
| IC information ratio, annualised | 3.81 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 1.80% |
| daily turnover | 1.1% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.38 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.01 | -0.24 |
| residual Sharpe after momentum and reversal | 0.37 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.37 |
| rank IC x 100 | 5.16 | 4.87 |
| IC t-stat | 1.75 | 1.72 |
| P&L t-stat, gross, unsmoothed | 0.03 | -0.59 |
| Sharpe, gross, best-net half-life | 0.38 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.36 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.38 | **0.37** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.01 | 0.03 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.01 | 0.02 | 0.00 | -0.05 | 0.03 | -0.01 | 0.04 | 0.01 | -0.00 | 0.01 | -0.04 | -0.02 | -0.02 | 0.01 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.01 | -0.08% | 0.10% | 0.8% |
| 2 | 0.07 | 0.12 | 0.17% | 0.10% | 0.8% |
| 5 | -0.14 | -0.10 | -0.43% | 0.11% | 0.9% |
| 10 | 0.13 | 0.16 | 0.50% | 0.12% | 0.9% |
| 20 | 0.34 | 0.38 | 1.80% | 0.14% | 1.1% |
| 40 | 0.06 | 0.10 | 0.43% | 0.19% | 1.5% |
| 60 | -0.21 | -0.17 | -1.43% | 0.21% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 5.16 | 4.76 | 6.02 | 5.37 | 4.22 | 4.22 | 2.81 | 1.57 | 1.11 | -0.52 | 0.70 | -0.38 | -1.47 | -1.14 | -0.22 | 1.85 | 1.51 | -0.25 | 0.23 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 1.21 | 1.17 | n/a | n/a | 1.21 | 1.17 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 16.67 | 2.21 | 2.17 | 2.88 | 2.86 | 2.21 | 2.17 |
| 2017 | 1.22 | -1.19 | -1.22 | -0.45 | -0.53 | -1.19 | -1.22 |
| 2018 | -2.04 | 0.11 | 0.07 | -0.77 | -0.81 | 0.11 | 0.07 |
| 2019 | 1.62 | -0.44 | -0.47 | -0.48 | -0.53 | -0.44 | -0.47 |
| 2020 | 25.49 | -0.06 | -0.12 | 0.18 | 0.07 | -0.06 | -0.12 |
| 2021 | -1.80 | 0.97 | 0.91 | -1.37 | -1.46 | 0.97 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.38

- Top 1% of name-days: 130% of the gross P&L (45% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.76% against 1.98%).
- Against the market: long side 1.05% a year (Sharpe 0.23), short side 0.92% (Sharpe 0.21; positive = its names lagged the market); long share 53%. Raw: long 3.12%, short -1.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.08% | 0.03 | 0.04 |
| mid | 96% | 1.90% | 0.53 | 0.05 |
| high | -0% | -0.00% | -0.00 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.952% | 48.2% | 360 |
| RDUS@2014-06-06 | RDUS | 0.911% | 46.1% | 326 |
| VNDA@2006-04-12 | VNDA | 0.813% | 41.1% | 326 |
| VRX@2004-01-02 | BHC | -0.591% | -29.9% | 360 |
| EXEL@2004-01-02 | EXEL | 0.584% | 29.5% | 326 |
| ALKS@2004-01-02 | ALKS | 0.479% | 24.2% | 360 |
| KPTI@2013-11-06 | KPTI | -0.271% | -13.7% | 326 |
| HRTX@2014-01-23 | HRTX | -0.264% | -13.3% | 326 |
| ICPT@2012-10-11 | ICPT | 0.227% | 11.5% | 326 |
| XENT@2014-07-24 | XENT | 0.224% | 11.4% | 326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.15290 | -44.3% | 6.7729% | 34.3% |  |
| 2021-02-11 | VNDA@2006-04-12 | VNDA | 0.14489 | 21.2% | 3.0651% | 15.5% |  |
| 2017-12-08 | VRX@2004-01-02 | VRX | -0.22587 | 11.7% | -2.6520% | -13.4% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17469 | 14.3% | 2.5000% | 12.7% |  |
| 2021-10-20 | RDUS@2014-06-06 | RDUS | -0.15007 | 16.4% | -2.4558% | -12.4% |  |
| 2017-12-14 | VRX@2004-01-02 | VRX | -0.22593 | -10.7% | 2.4284% | 12.3% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.13170 | 17.9% | 2.3563% | 11.9% |  |
| 2017-12-05 | HRTX@2014-01-23 | HRTX | -0.23352 | -9.6% | 2.2467% | 11.4% |  |
| 2017-12-18 | HRTX@2014-01-23 | HRTX | -0.23054 | 9.3% | -2.1498% | -10.9% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.15671 | 13.7% | 2.1444% | 10.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -1502% of the gross P&L (46% of the absolute contributions); top 10 names: -2867%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.03% against 0.02%).
- Against the market: long side 0.19% a year (Sharpe 0.09), short side -0.17% (Sharpe -0.09; positive = its names lagged the market); long share 893%. Raw: long 0.83%, short -0.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 0.06% | 0.04 | 0.01 |
| mid | 1415% | 0.29% | 0.36 | 0.01 |
| high | -1609% | -0.33% | -0.26 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRTX@2014-01-23 | HRTX | -0.416% | -1996.7% | 66 |
| EXEL@2004-01-02 | EXEL | 0.333% | 1599.6% | 66 |
| APLS@2017-11-09 | APLS | 0.333% | 1598.2% | 25 |
| RDUS@2014-06-06 | RDUS | -0.300% | -1442.9% | 66 |
| VRX@2004-01-02 | BHC | -0.265% | -1273.0% | 66 |
| KPTI@2013-11-06 | KPTI | -0.212% | -1017.2% | 66 |
| CCXI@2012-02-08 | CCXI | -0.189% | -906.0% | 8 |
| ALKS@2004-01-02 | ALKS | 0.140% | 670.6% | 66 |
| LJPC@2004-01-02 | LJPC | -0.110% | -527.6% | 26 |
| SRNE@2013-10-25 | SRNE | 0.089% | 428.4% | 35 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-20 | RDUS@2014-06-06 | RDUS | -0.15270 | 16.4% | -2.4989% | -1201.6% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.13415 | -11.1% | -1.4905% | -716.7% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.13206 | 11.2% | 1.4829% | 713.0% |  |
| 2016-06-02 | ICPT@2012-10-11 | ICPT | 0.17090 | 8.1% | 1.3803% | 663.7% |  |
| 2021-06-09 | HRTX@2014-01-23 | HRTX | -0.22275 | 5.3% | -1.1916% | -573.0% |  |
| 2018-01-05 | LJPC@2004-01-02 | LJPC | 0.15289 | -7.4% | -1.1271% | -541.9% |  |
| 2019-12-23 | AVII@2004-01-02 | SRPT | 0.14065 | 7.5% | 1.0490% | 504.4% |  |
| 2018-01-09 | LJPC@2004-01-02 | LJPC | 0.15317 | 6.8% | 1.0386% | 499.4% |  |
| 2021-10-15 | CCXI@2012-02-08 | CCXI | 0.14178 | -7.0% | -0.9980% | -479.8% |  |
| 2021-06-14 | APLS@2017-11-09 | APLS | 0.22292 | 4.5% | 0.9976% | 479.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 4.26 | 3.32 | 1.89 |

## Trials

Trials in this window, every evaluation counted: **17,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
