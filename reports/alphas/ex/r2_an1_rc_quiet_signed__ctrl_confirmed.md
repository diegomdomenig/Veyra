# r2_an1_rc_quiet_signed__ctrl_confirmed

Contrast: quiet rating changes with sign(x) * z1530[k] >= 2 (already confirmed by the tape), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 26% / -116% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / -0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.12 |
| residual Sharpe after momentum and reversal | 0.18 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.20 |
| rank IC x 100 | 0.06 | 0.02 |
| IC t-stat | 1.01 | 0.29 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.38 |
| Sharpe, gross, best-net half-life | 0.26 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.18** | 0.09 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.11 | -0.01 | -0.05 | -0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.02 | -0.07 | 0.02 | 0.06 | -0.08 | 0.13 | -0.03 | 0.03 | 0.03 | -0.10 | -0.04 | -0.00 | 0.02 | 0.06 | 0.05 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.11 | -5.48% | 4.60% | 36.5% |
| 2 | -0.28 | 0.14 | -2.03% | 2.88% | 22.9% |
| 5 | -0.18 | 0.16 | -1.16% | 1.96% | 15.5% |
| 10 | -0.31 | -0.02 | -1.57% | 1.25% | 10.0% |
| 20 | -0.23 | 0.02 | -0.96% | 0.80% | 6.4% |
| 40 | -0.24 | 0.01 | -0.74% | 0.53% | 4.2% |
| 60 | -0.00 | 0.26 | -0.00% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.09 | 0.13 | 0.07 | 0.02 | 0.03 | 0.03 | -0.05 | -0.06 | -0.03 | -0.04 | -0.01 | -0.06 | 0.04 | 0.01 | -0.02 | 0.01 | -0.07 | -0.05 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.64 | 2.40 | 1.89 | 1.11 | 2.64 | 2.40 |
| 2013 | 0.03 | 1.26 | 0.92 | -0.25 | -1.19 | 1.26 | 0.92 |
| 2014 | 0.30 | 0.32 | 0.08 | 0.81 | -0.03 | 0.32 | 0.08 |
| 2015 | 0.16 | -0.75 | -1.02 | 0.36 | -0.40 | -0.75 | -1.02 |
| 2016 | 0.00 | -0.12 | -0.40 | -1.26 | -2.07 | -0.12 | -0.40 |
| 2017 | -0.02 | 0.52 | 0.16 | -1.13 | -1.83 | 0.52 | 0.16 |
| 2018 | -0.30 | -2.01 | -2.31 | -0.81 | -1.53 | -2.01 | -2.31 |
| 2019 | 0.11 | 1.69 | 1.45 | 1.02 | 0.41 | 1.69 | 1.45 |
| 2020 | 0.03 | -1.31 | -1.51 | -1.13 | -1.41 | -1.31 | -1.51 |
| 2021 | -0.01 | 0.68 | 0.45 | 0.58 | 0.11 | 0.68 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -112% of the gross P&L (26% of the absolute contributions); top 10 names: -116%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.58% against 0.69%).
- Against the market: long side 1.00% a year (Sharpe 0.49), short side -0.32% (Sharpe -0.15; positive = its names lagged the market); long share 147%. Raw: long 8.88%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.25% | 0.16 | 0.26 |
| mid | 75% | 0.52% | 0.27 | 0.37 |
| high | -12% | -0.08% | -0.06 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DTIL@2019-03-28 | DTIL | -0.274% | -39.8% | 440 |
| ETSY@2015-04-16 | ETSY | -0.245% | -35.5% | 999 |
| DVN@2004-01-02 | DVN | -0.178% | -25.8% | 443 |
| CARSw@2017-05-18 | CARS | -0.165% | -24.0% | 189 |
| CSTM@2013-05-23 | CSTM | 0.160% | 23.3% | 1483 |
| SEAS@2013-04-19 | SEAS | 0.144% | 20.8% | 449 |
| SOLR@2008-07-24 |  | 0.138% | 20.0% | 84 |
| PTCT@2013-06-20 | PTCT | -0.129% | -18.7% | 1691 |
| SIX@2010-06-21 | SIX | -0.127% | -18.5% | 449 |
| JELD@2017-01-27 | JELD | -0.123% | -17.8% | 454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-25 | YEXT@2017-04-13 | YEXT | -0.04490 | 19.6% | -0.8819% | -12.8% |  |
| 2020-04-06 | DTIL@2019-03-28 | DTIL | -0.03742 | 21.7% | -0.8109% | -11.8% |  |
| 2019-08-05 | CARSw@2017-05-18 | CARS | 0.01954 | -34.5% | -0.6736% | -9.8% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.01165 | -52.9% | 0.6164% | 9.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00648 | -92.8% | 0.6008% | 8.7% | yes |
| 2020-04-14 | DTIL@2019-03-28 | DTIL | -0.04513 | 13.0% | -0.5859% | -8.5% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00830 | 69.6% | -0.5777% | -8.4% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | -0.01689 | -33.6% | 0.5671% | 8.2% |  |
| 2014-10-06 | ENPH@2012-03-30 | ENPH | -0.05986 | -9.3% | 0.5551% | 8.1% |  |
| 2020-03-13 | AVYA@2018-01-17 | AVYA | 0.01211 | 39.2% | 0.4749% | 6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 201% of the gross P&L (14% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -1.03% against -0.76%).
- Against the market: long side 1.52% a year (Sharpe 0.28), short side -2.28% (Sharpe -0.43; positive = its names lagged the market); long share -200%. Raw: long 6.48%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -141% | 1.07% | 0.24 | 0.13 |
| mid | 230% | -1.74% | -0.34 | 0.20 |
| high | 11% | -0.09% | -0.02 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVN@2004-01-02 | DVN | -0.449% | 59.3% | 6 |
| OMER@2009-10-08 | OMER | -0.434% | 57.3% | 10 |
| GLUU@2007-03-22 | GLUU | -0.370% | 49.0% | 10 |
| VECO@2004-01-02 | VECO | 0.367% | -48.5% | 87 |
| ACIA@2016-05-13 | ACIA | 0.357% | -47.2% | 19 |
| LEAP@2005-06-29 | LEAP | 0.350% | -46.3% | 6 |
| AUDC@2004-01-02 | AUDC | 0.343% | -45.3% | 5 |
| PSXw@2012-04-12 | PSX | -0.339% | 44.8% | 12 |
| MDP@2004-01-02 | MDP | -0.315% | 41.6% | 26 |
| BLOX@2012-04-20 | BLOX | -0.313% | 41.4% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-09 | ACIA@2016-05-13 | ACIA | 0.11370 | 35.1% | 3.9862% | -52.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.02887 | 112.4% | 3.2449% | -42.9% |  |
| 2020-03-16 | SNAP@2017-03-02 | SNAP | 0.13591 | -20.2% | -2.7422% | 36.3% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.11852 | 22.0% | -2.6085% | 34.5% |  |
| 2020-04-06 | DTIL@2019-03-28 | DTIL | -0.11412 | 21.7% | -2.4734% | 32.7% |  |
| 2017-11-03 | OMER@2009-10-08 | OMER | -0.19100 | 12.6% | -2.4127% | 31.9% |  |
| 2020-03-18 | DOOR@2013-09-09 | DOOR | 0.10848 | -21.5% | -2.3337% | 30.9% |  |
| 2020-03-24 | SEAS@2013-04-19 | SEAS | 0.08304 | 27.2% | 2.2576% | -29.9% |  |
| 2017-04-28 | GIMO@2013-06-12 | GIMO | 0.18224 | -11.9% | -2.1768% | 28.8% |  |
| 2020-04-02 | DVN@2004-01-02 | DVN | -0.14765 | 14.7% | -2.1745% | 28.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.02 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **87,481**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
