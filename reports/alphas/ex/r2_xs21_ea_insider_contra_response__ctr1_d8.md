# r2_xs21_ea_insider_contra_response__ctr1_d8

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, only K - a in [8, 15] (late in the window).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.71 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 38% / -5% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.64 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.64 |
| residual Sharpe after momentum and reversal | 0.71 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.62 |
| rank IC x 100 | 0.21 | 0.00 |
| IC t-stat | 1.03 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.90 | 2.04 |
| Sharpe, gross, best-net half-life | 0.62 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.37 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.62 | **0.71** | 0.11 | -0.12 | 0.06 |
| unsmoothed (h0) | 0.60 | 0.69 | 0.07 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.04 | 0.06 | -0.06 | -0.03 | 0.17 | 0.17 | 0.08 | 0.01 | -0.09 | -0.11 | -0.16 | -0.09 | 0.05 | 0.08 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.60 | 0.15% | 1.23% | 9.7% |
| 2 | 0.13 | 0.55 | 0.36% | 0.93% | 7.4% |
| 5 | 0.14 | 0.51 | 0.40% | 0.82% | 6.5% |
| 10 | 0.26 | 0.56 | 0.80% | 0.68% | 5.4% |
| 20 | 0.37 | 0.62 | 1.02% | 0.47% | 3.7% |
| 40 | 0.29 | 0.56 | 0.70% | 0.38% | 3.0% |
| 60 | 0.29 | 0.56 | 0.64% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.16 | 0.26 | 0.22 | 0.18 | 0.33 | 0.35 | 0.48 | 0.41 | 0.48 | 0.45 | 0.58 | 0.61 | 0.62 | 0.61 | 0.71 | 0.70 | 0.68 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 0.98 | 0.64 | 0.84 | 0.09 | 0.98 | 0.64 |
| 2013 | 0.62 | -0.66 | -0.95 | -0.82 | -1.45 | -0.66 | -0.95 |
| 2014 | 1.12 | 1.19 | 0.86 | -0.01 | -0.70 | 1.19 | 0.86 |
| 2015 | 0.04 | 1.94 | 1.68 | 2.37 | 1.78 | 1.94 | 1.68 |
| 2016 | -0.44 | -0.94 | -1.19 | -0.29 | -0.78 | -0.94 | -1.19 |
| 2017 | 0.13 | 0.50 | 0.25 | -0.55 | -1.05 | 0.50 | 0.25 |
| 2018 | -0.07 | 0.93 | 0.69 | 1.17 | 0.59 | 0.93 | 0.69 |
| 2019 | 0.11 | 0.50 | 0.23 | 0.30 | -0.39 | 0.50 | 0.23 |
| 2020 | -0.39 | 0.60 | 0.38 | 0.97 | 0.57 | 0.60 | 0.38 |
| 2021 | 1.46 | 1.21 | 0.97 | 2.14 | 1.65 | 1.21 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.62

- Top 1% of name-days: 14% of the gross P&L (38% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.61% against 1.73%).
- Against the market: long side 0.56% a year (Sharpe 0.23), short side 1.18% (Sharpe 0.39; positive = its names lagged the market); long share 32%. Raw: long 8.43%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.84% | 0.41 | 0.33 |
| mid | -13% | -0.23% | -0.11 | 0.31 |
| high | 64% | 1.12% | 0.70 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.201% | -11.6% | 1979 |
| VRX@2004-01-02 | BHC | -0.173% | -10.0% | 2517 |
| CD@2004-01-02 | CAR | 0.161% | 9.3% | 2517 |
| FNKO@2017-11-02 | FNKO | -0.130% | -7.5% | 347 |
| HIBB@2004-01-02 | HIBB | 0.127% | 7.3% | 2517 |
| SIX@2010-06-21 | SIX | 0.123% | 7.1% | 2517 |
| RRC@2004-01-02 | RRC | 0.119% | 6.9% | 2330 |
| TUP@2004-01-02 | TUP | -0.118% | -6.8% | 2368 |
| BZH@2004-01-02 | BZH | 0.118% | 6.8% | 2299 |
| CAS@2004-01-02 | CAS | -0.115% | -6.6% | 794 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01729 | 87.7% | 1.5169% | 8.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.01276 | -64.0% | 0.8165% | 4.7% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.01466 | 47.2% | -0.6920% | -4.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01116 | -59.5% | -0.6643% | -3.8% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.01255 | -50.9% | -0.6388% | -3.7% |  |
| 2021-08-09 | MWK@2019-06-12 | ATER | -0.01877 | -33.3% | 0.6250% | 3.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00896 | 66.2% | -0.5928% | -3.4% |  |
| 2020-02-25 | TUP@2004-01-02 | TUP | 0.01255 | -45.6% | -0.5726% | -3.3% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.01211 | -46.8% | -0.5668% | -3.3% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01470 | -37.1% | -0.5460% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 13% of the gross P&L (47% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.53% against 1.55%).
- Against the market: long side 0.50% a year (Sharpe 0.21), short side 1.06% (Sharpe 0.36; positive = its names lagged the market); long share 32%. Raw: long 6.27%, short -4.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 1.57% | 0.84 | 0.23 |
| mid | -48% | -0.74% | -0.37 | 0.22 |
| high | 46% | 0.71% | 0.44 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | 0.173% | 11.2% | 1461 |
| VRX@2004-01-02 | BHC | -0.169% | -10.9% | 1777 |
| CLR@2007-05-15 | CLR | -0.167% | -10.8% | 1777 |
| CRR@2004-01-02 | CRR | 0.165% | 10.6% | 1224 |
| OSTK@2004-01-02 | OSTK | -0.122% | -7.9% | 1525 |
| OPK@2007-06-13 | OPK | 0.122% | 7.9% | 942 |
| HIBB@2004-01-02 | HIBB | 0.120% | 7.7% | 1777 |
| GPRE@2006-03-15 | GPRE | 0.112% | 7.3% | 1339 |
| OVAS@2013-04-30 | OVAS | -0.112% | -7.2% | 355 |
| AERI@2013-10-25 | AERI | -0.108% | -7.0% | 1262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01792 | -44.1% | -0.7899% | -5.1% |  |
| 2013-04-24 | VOCS@2005-12-07 | VOCS | 0.01914 | -37.1% | -0.7109% | -4.6% |  |
| 2016-05-10 | CROX@2006-02-08 | CROX | 0.02125 | 32.7% | 0.6955% | 4.5% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01844 | -36.7% | -0.6759% | -4.4% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01843 | 35.7% | 0.6572% | 4.3% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | 0.02445 | 26.3% | 0.6427% | 4.2% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | 0.01788 | -35.7% | -0.6375% | -4.1% |  |
| 2017-05-09 | VRX@2004-01-02 | VRX | -0.02427 | 24.1% | -0.5849% | -3.8% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00832 | 67.6% | 0.5622% | 3.6% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | 0.02115 | -26.3% | -0.5560% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.02 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **44,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
