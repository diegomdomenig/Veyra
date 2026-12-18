# r2_xs51_insider_vs_short__ctr_bear_z_small

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; IN1's signed purchase size DEC(ln((1 + bps of mcap) / 2), H) minus w 1[IABS >= k, build > 0] (1 + max(SHT, 0)), z-scored; w = 1, k = 2, H = 40; position inputs where at least half the universe has u (2018 on), flow inputs before; traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.87 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.76 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 26% / 27% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.58% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.67 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.65 | 0.63 |
| residual Sharpe after momentum and reversal | 0.87 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.68 |
| rank IC x 100 | 0.24 | -0.10 |
| IC t-stat | 2.32 | -0.84 |
| P&L t-stat, gross, unsmoothed | 2.12 | 2.03 |
| Sharpe, gross, best-net half-life | 0.65 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.31 |
| best-net half-life | 20 | 10 |
| style R² | 0.11 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.69 | **0.87** | -0.14 | -0.03 | 0.08 |
| unsmoothed (h0) | 0.65 | 0.81 | -0.13 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.08 | 0.01 | 0.03 | -0.05 | 0.06 | -0.28 | 0.02 | -0.10 | -0.08 | 0.11 | 0.13 | -0.01 | 0.10 | -0.04 | 0.11 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.65 | -0.71% | 2.12% | 16.9% |
| 2 | -0.04 | 0.60 | -0.10% | 1.32% | 10.5% |
| 5 | 0.14 | 0.66 | 0.32% | 0.99% | 7.9% |
| 10 | 0.24 | 0.69 | 0.55% | 0.77% | 6.1% |
| 20 | 0.27 | 0.65 | 0.59% | 0.58% | 4.6% |
| 40 | 0.18 | 0.51 | 0.39% | 0.45% | 3.6% |
| 60 | 0.11 | 0.42 | 0.23% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.26 | 0.26 | 0.27 | 0.24 | 0.26 | 0.30 | 0.31 | 0.31 | 0.39 | 0.32 | 0.36 | 0.34 | 0.31 | 0.32 | 0.33 | 0.35 | 0.36 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.81 | 0.37 | 1.19 | 0.11 | 0.70 | 0.33 |
| 2013 | 0.71 | 0.26 | -0.27 | 0.17 | -1.20 | 0.09 | -0.34 |
| 2014 | -0.05 | -0.59 | -1.10 | 1.13 | -0.02 | -0.99 | -1.43 |
| 2015 | 0.81 | -0.04 | -0.43 | -0.51 | -1.35 | 0.27 | -0.06 |
| 2016 | 0.44 | 1.53 | 1.10 | 0.85 | -0.04 | 1.68 | 1.31 |
| 2017 | -0.22 | 1.14 | 0.72 | 0.88 | -0.12 | 0.58 | 0.22 |
| 2018 | 0.25 | -0.36 | -0.88 | 0.22 | -0.74 | -0.54 | -0.97 |
| 2019 | 0.28 | 2.78 | 2.34 | 2.51 | 1.62 | 2.96 | 2.61 |
| 2020 | -0.04 | 1.09 | 0.69 | 0.15 | -0.52 | 1.30 | 0.95 |
| 2021 | 0.07 | -0.26 | -0.76 | 0.33 | -0.49 | -0.51 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.69

- Top 1% of name-days: 121% of the gross P&L (26% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.68% against 1.57%).
- Against the market: long side 0.81% a year (Sharpe 0.31), short side 0.77% (Sharpe 0.30; positive = its names lagged the market); long share 51%. Raw: long 8.68%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.30% | 0.63 | 0.65 |
| mid | 18% | 0.29% | 0.20 | 0.35 |
| high | -2% | -0.02% | -0.46 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOD@2018-10-04 | KOD | 0.128% | 8.2% | 459 |
| AXK@2004-01-02 | AXDX | 0.128% | 8.2% | 1301 |
| FMI@2013-09-25 |  | -0.127% | -8.1% | 861 |
| ARVN@2018-09-27 | ARVN | 0.111% | 7.1% | 524 |
| AIR@2004-01-02 | AIR | 0.095% | 6.1% | 2517 |
| AAOI@2013-09-26 | AAOI | 0.093% | 5.9% | 1552 |
| REXX@2007-07-25 | REXX | -0.092% | -5.9% | 838 |
| TROX@2012-06-18 | TROX | 0.088% | 5.6% | 1654 |
| MTDR@2012-02-02 | MTDR | -0.087% | -5.5% | 1936 |
| GTT@2013-06-17 | GTT | 0.086% | 5.5% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01400 | -48.4% | 0.6784% | 4.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00501 | 95.1% | 0.4761% | 3.0% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01275 | -36.0% | -0.4590% | -2.9% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00943 | 48.2% | -0.4542% | -2.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00872 | -49.8% | -0.4340% | -2.8% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01142 | -37.9% | -0.4331% | -2.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00906 | 45.9% | 0.4160% | 2.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00930 | 43.1% | -0.4004% | -2.6% |  |
| 2013-08-08 | OWW@2007-07-20 | OWW | -0.01054 | 36.7% | -0.3873% | -2.5% |  |
| 2012-03-01 | HGO@2006-07-26 | HUSA | 0.01093 | -35.4% | -0.3872% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 102% of the gross P&L (26% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.76% against 1.66%).
- Against the market: long side 0.99% a year (Sharpe 0.36), short side 0.70% (Sharpe 0.24; positive = its names lagged the market); long share 59%. Raw: long 8.86%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 1.67% | 0.74 | 0.65 |
| mid | -1% | -0.01% | -0.01 | 0.35 |
| high | 0% | 0.00% | 0.21 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.193% | 11.6% | 1301 |
| REXX@2007-07-25 | REXX | -0.156% | -9.4% | 838 |
| FMI@2013-09-25 | FMI | -0.155% | -9.4% | 832 |
| AAOI@2013-09-26 | AAOI | 0.128% | 7.7% | 1121 |
| ASPS@2009-08-10 | ASPS | 0.119% | 7.1% | 1886 |
| AIR@2004-01-02 | AIR | 0.113% | 6.8% | 2517 |
| GTT@2013-06-17 | GTT | 0.112% | 6.7% | 818 |
| KOD@2018-10-04 | KOD | 0.108% | 6.5% | 394 |
| LPSN@2004-01-02 | LPSN | -0.102% | -6.2% | 2211 |
| RUBI@2014-04-02 | MGNI | -0.100% | -6.0% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01212 | -48.4% | 0.5870% | 3.5% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | -0.00979 | 48.2% | -0.4716% | -2.8% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01430 | -32.9% | 0.4698% | 2.8% |  |
| 2012-08-27 | KNXA@2005-06-24 | KNXA | -0.01087 | 41.4% | -0.4496% | -2.7% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | -0.01181 | 37.7% | -0.4449% | -2.7% |  |
| 2019-12-09 | FATE@2013-10-01 | FATE | -0.01067 | 41.3% | -0.4409% | -2.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00717 | -61.3% | 0.4389% | 2.6% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00931 | 46.6% | 0.4333% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00286 | 146.0% | -0.4182% | -2.5% |  |
| 2015-10-30 | YELL@2004-01-02 | YRCW | -0.01311 | 31.8% | -0.4173% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.20 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **67,125**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
