# r2_xs21_ea_insider_contra_response__ctr1_mild

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, only reactions |EAR2| / sigma63 < 2.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.65 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 50% / 58% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0027 / -0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.54 |
| residual Sharpe after momentum and reversal | 0.76 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.54 |
| rank IC x 100 | 0.33 | 0.06 |
| IC t-stat | 1.28 | 0.28 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.74 |
| Sharpe, gross, best-net half-life | 0.65 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.33 |
| best-net half-life | 20 | 5 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.69 | **0.76** | 0.06 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.56 | 0.05 | -0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | 0.06 | 0.05 | -0.02 | 0.04 | 0.16 | 0.04 | 0.10 | 0.03 | -0.13 | -0.11 | -0.11 | -0.11 | 0.07 | 0.05 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.48 | 0.08% | 1.05% | 8.3% |
| 2 | 0.21 | 0.57 | 0.56% | 0.84% | 6.6% |
| 5 | 0.36 | 0.69 | 1.01% | 0.76% | 6.0% |
| 10 | 0.33 | 0.63 | 1.02% | 0.69% | 5.5% |
| 20 | 0.39 | 0.65 | 1.06% | 0.47% | 3.7% |
| 40 | 0.25 | 0.51 | 0.59% | 0.37% | 2.9% |
| 60 | 0.20 | 0.46 | 0.45% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.31 | 0.33 | 0.30 | 0.33 | 0.31 | 0.24 | 0.25 | 0.29 | 0.31 | 0.37 | 0.41 | 0.41 | 0.52 | 0.66 | 0.64 | 0.72 | 0.73 | 0.79 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | 0.54 | 0.06 | 0.17 | -0.42 | -0.06 | -0.44 |
| 2013 | 1.15 | 0.26 | -0.12 | -0.40 | -0.93 | 0.48 | 0.21 |
| 2014 | 1.93 | -0.76 | -1.11 | -0.18 | -0.66 | -0.35 | -0.61 |
| 2015 | 0.21 | 1.58 | 1.17 | 1.61 | 0.98 | 1.44 | 1.15 |
| 2016 | -0.59 | -0.16 | -0.48 | -0.87 | -1.28 | -0.50 | -0.74 |
| 2017 | -0.36 | 0.97 | 0.62 | 0.64 | 0.21 | 1.09 | 0.84 |
| 2018 | 0.14 | 1.14 | 0.77 | 0.62 | 0.14 | 1.41 | 1.13 |
| 2019 | 0.15 | 0.13 | -0.21 | 0.77 | 0.21 | 0.41 | 0.17 |
| 2020 | -0.50 | 1.13 | 0.89 | 0.92 | 0.61 | 1.29 | 1.07 |
| 2021 | 2.13 | 2.12 | 1.78 | 1.84 | 1.43 | 0.97 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.69

- Top 1% of name-days: 11% of the gross P&L (50% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.73% against 1.96%).
- Against the market: long side 1.30% a year (Sharpe 0.47), short side 0.68% (Sharpe 0.23; positive = its names lagged the market); long share 66%. Raw: long 7.87%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.28% | 0.59 | 0.25 |
| mid | 10% | 0.20% | 0.11 | 0.24 |
| high | 25% | 0.49% | 0.29 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.446% | 22.7% | 399 |
| SPN@2004-01-02 | SPN | 0.237% | 12.1% | 1380 |
| BCRX@2004-01-02 | BCRX | -0.172% | -8.7% | 777 |
| HTI@2004-11-01 | HALO | 0.150% | 7.7% | 1956 |
| LPI@2011-12-15 | LPI | 0.142% | 7.2% | 1265 |
| CWH@2016-10-07 | CWH | 0.119% | 6.0% | 825 |
| DPLO@2014-10-10 | DPLO | -0.112% | -5.7% | 724 |
| ROSE@2006-02-13 |  | 0.110% | 5.6% | 701 |
| PENN@2004-01-02 | PENN | 0.108% | 5.5% | 1956 |
| MTDR@2012-02-02 | MTDR | 0.106% | 5.4% | 1540 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.02726 | 95.1% | 2.5910% | 13.2% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01685 | -58.3% | 0.9824% | 5.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.01252 | 66.2% | -0.8286% | -4.2% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | 0.02012 | 38.2% | 0.7680% | 3.9% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.02712 | 27.2% | 0.7373% | 3.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01670 | -44.1% | -0.7365% | -3.8% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | 0.02146 | -34.2% | -0.7347% | -3.7% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.01222 | 59.1% | -0.7225% | -3.7% |  |
| 2020-03-09 | CLB@2004-01-02 | CLB | -0.01556 | -43.3% | 0.6735% | 3.4% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | 0.02286 | -29.2% | -0.6683% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 13% of the gross P&L (51% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.10% against 1.29%).
- Against the market: long side 1.12% a year (Sharpe 0.43), short side 0.19% (Sharpe 0.07; positive = its names lagged the market); long share 86%. Raw: long 6.95%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 1.35% | 0.65 | 0.21 |
| mid | -25% | -0.32% | -0.18 | 0.20 |
| high | 20% | 0.26% | 0.16 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.403% | 31.2% | 329 |
| SPN@2004-01-02 | SPN | 0.213% | 16.5% | 1120 |
| SM@2004-01-02 | SM | -0.212% | -16.4% | 1441 |
| MTDR@2012-02-02 | MTDR | 0.161% | 12.4% | 1247 |
| LPI@2011-12-15 | LPI | 0.148% | 11.5% | 1036 |
| CWH@2016-10-07 | CWH | 0.143% | 11.1% | 673 |
| OPK@2007-06-13 | OPK | 0.137% | 10.6% | 854 |
| HTI@2004-11-01 | HALO | 0.136% | 10.6% | 1584 |
| APC@2004-01-02 |  | 0.118% | 9.2% | 1219 |
| EXXI@2007-08-01 | EXXI | -0.115% | -8.9% | 425 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.02573 | 95.1% | 2.4460% | 18.9% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01757 | -58.3% | 1.0244% | 7.9% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.02055 | -44.1% | -0.9059% | -7.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01217 | -64.1% | 0.7802% | 6.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.02111 | 35.7% | 0.7528% | 5.8% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | 0.01961 | 38.2% | 0.7485% | 5.8% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.02006 | -36.7% | -0.7353% | -5.7% |  |
| 2016-05-10 | CROX@2006-02-08 | CROX | 0.02071 | 32.7% | 0.6778% | 5.2% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.01023 | 66.2% | -0.6768% | -5.2% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.02489 | 27.2% | 0.6767% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.10 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **44,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
