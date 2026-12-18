# r2_xs21_ea_insider_contra_response__ctr1_h20

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, DEC(x, 20) (short hold).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.90 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.75 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 39% / 32% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0031 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.40.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.78 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.74 | 0.77 |
| residual Sharpe after momentum and reversal | 0.90 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.69 |
| rank IC x 100 | 0.31 | 0.05 |
| IC t-stat | 1.41 | 0.29 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.50 |
| Sharpe, gross, best-net half-life | 0.58 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.27 |
| best-net half-life | 60 | 5 |
| style R² | 0.13 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.80 | **0.90** | 0.07 | -0.10 | 0.05 |
| unsmoothed (h0) | 0.74 | 0.81 | 0.06 | -0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.14 | 0.00 | -0.01 | -0.02 | 0.25 | 0.06 | 0.18 | -0.01 | -0.18 | -0.18 | -0.23 | -0.18 | 0.17 | 0.13 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.74 | -0.20% | 1.66% | 13.2% |
| 2 | 0.12 | 0.76 | 0.26% | 1.21% | 9.6% |
| 5 | 0.22 | 0.80 | 0.48% | 1.04% | 8.2% |
| 10 | 0.13 | 0.64 | 0.30% | 0.89% | 7.1% |
| 20 | 0.22 | 0.57 | 0.46% | 0.48% | 3.8% |
| 40 | 0.22 | 0.56 | 0.40% | 0.38% | 3.0% |
| 60 | 0.24 | 0.58 | 0.43% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.25 | 0.27 | 0.33 | 0.24 | 0.27 | 0.22 | 0.27 | 0.29 | 0.43 | 0.40 | 0.30 | 0.33 | 0.35 | 0.44 | 0.52 | 0.47 | 0.49 | 0.55 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.34 | 0.59 | 0.07 | -1.09 | 0.33 | -0.11 |
| 2013 | 0.70 | 0.44 | -0.25 | 0.75 | -0.22 | 0.08 | -0.29 |
| 2014 | 0.71 | 1.10 | 0.44 | -0.12 | -1.23 | 0.08 | -0.31 |
| 2015 | 0.71 | 1.85 | 1.24 | 2.65 | 1.71 | 0.51 | 0.18 |
| 2016 | -1.11 | -0.31 | -0.88 | 0.47 | -0.46 | -0.97 | -1.36 |
| 2017 | 0.11 | 0.66 | -0.02 | 0.61 | -0.34 | 1.59 | 1.26 |
| 2018 | -0.55 | 0.15 | -0.56 | -1.11 | -2.37 | 0.62 | 0.27 |
| 2019 | 0.56 | 1.03 | 0.32 | 1.44 | 0.45 | 0.86 | 0.53 |
| 2020 | -0.12 | 0.87 | 0.52 | 0.98 | 0.53 | 1.22 | 0.94 |
| 2021 | 2.40 | 1.11 | 0.60 | 0.98 | 0.23 | 0.88 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.80

- Top 1% of name-days: 56% of the gross P&L (39% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.50% against 1.69%).
- Against the market: long side 1.18% a year (Sharpe 0.56), short side 0.51% (Sharpe 0.20; positive = its names lagged the market); long share 70%. Raw: long 7.28%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.16% | 0.70 | 0.24 |
| mid | 18% | 0.30% | 0.16 | 0.22 |
| high | 14% | 0.23% | 0.19 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.239% | 14.1% | 367 |
| CRR@2004-01-02 | CRR | 0.123% | 7.3% | 1234 |
| MTSC@2004-01-02 |  | 0.094% | 5.6% | 1704 |
| BAS@2005-12-09 | BAS | -0.089% | -5.2% | 1008 |
| OPK@2007-06-13 | OPK | 0.086% | 5.1% | 987 |
| FCEL@2004-01-02 | FCEL | 0.086% | 5.1% | 179 |
| CLB@2004-01-02 | CLB | 0.086% | 5.1% | 1818 |
| THO@2004-01-02 | THO | -0.085% | -5.0% | 1818 |
| CCL@2004-01-02 | CCL | -0.084% | -4.9% | 1818 |
| ASPS@2009-08-10 | ASPS | 0.080% | 4.7% | 1621 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01609 | 95.1% | 1.5293% | 9.1% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01924 | 39.3% | -0.7559% | -4.5% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01095 | 67.6% | 0.7402% | 4.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.02135 | -34.4% | 0.7351% | 4.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01092 | -58.3% | 0.6362% | 3.8% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02197 | 28.4% | -0.6239% | -3.7% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.01711 | 28.3% | 0.4839% | 2.9% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.01111 | 43.2% | -0.4798% | -2.8% |  |
| 2020-11-09 | BOH@2004-01-02 | BOH | -0.02171 | 20.6% | -0.4466% | -2.6% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.01608 | 27.2% | 0.4372% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 86% of the gross P&L (43% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.38% against 1.60%).
- Against the market: long side 1.24% a year (Sharpe 0.55), short side 0.37% (Sharpe 0.15; positive = its names lagged the market); long share 77%. Raw: long 5.81%, short -4.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 1.13% | 0.65 | 0.19 |
| mid | 6% | 0.10% | 0.06 | 0.18 |
| high | 23% | 0.37% | 0.30 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.274% | 17.1% | 287 |
| OAS@2010-06-17 | OAS | 0.112% | 7.0% | 1086 |
| AXK@2004-01-02 | AXDX | 0.110% | 6.9% | 757 |
| PLCE@2004-01-02 | PLCE | 0.105% | 6.5% | 1428 |
| AVII@2004-01-02 | SRPT | 0.097% | 6.1% | 1330 |
| SCTY@2012-12-13 |  | 0.093% | 5.8% | 439 |
| GTT@2013-06-17 | GTT | 0.080% | 5.0% | 499 |
| WFR@2004-01-02 | SUNE | 0.080% | 5.0% | 379 |
| THO@2004-01-02 | THO | -0.079% | -5.0% | 1428 |
| HIBB@2004-01-02 | HIBB | 0.077% | 4.8% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.02570 | 95.1% | 2.4430% | 15.3% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01824 | 39.3% | -0.7165% | -4.5% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.02054 | -34.4% | 0.7071% | 4.4% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02089 | 28.4% | -0.5931% | -3.7% |  |
| 2019-09-26 | GTT@2013-06-17 | GTT | -0.02474 | -21.0% | 0.5189% | 3.2% |  |
| 2016-04-06 | AVII@2004-01-02 | SRPT | 0.02417 | 19.3% | 0.4665% | 2.9% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01323 | 34.1% | 0.4506% | 2.8% |  |
| 2014-12-17 | SM@2004-01-02 | SM | -0.02112 | 21.1% | -0.4457% | -2.8% |  |
| 2020-11-09 | BOH@2004-01-02 | BOH | -0.02046 | 20.6% | -0.4208% | -2.6% |  |
| 2020-11-09 | RL@2004-01-02 | RL | -0.01950 | 19.8% | -0.3862% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.17 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **44,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
