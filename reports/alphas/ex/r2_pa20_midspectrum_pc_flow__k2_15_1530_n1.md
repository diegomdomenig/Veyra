# r2_pa20_midspectrum_pc_flow__k2_15_1530_n1

__k2_15_1530 on the partial day t alone (window plateau).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.74 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 16% / -6% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 16.2% |
| cost-model cost a year | 7.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 1.10% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.56 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.43 |
| residual Sharpe after momentum and reversal | 0.74 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.55 |
| rank IC x 100 | -0.07 | -0.12 |
| IC t-stat | -0.44 | -0.60 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.26 |
| Sharpe, gross, best-net half-life | 0.57 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.74** | 0.41 | -0.26 | 0.37 |
| unsmoothed (h0) | 0.44 | 0.49 | -0.03 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | -0.01 | 0.12 | -0.07 | -0.03 | 0.47 | 0.29 | 0.26 | 0.18 | -0.30 | -0.30 | -0.20 | -0.21 | 0.17 | 0.40 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.65 | 0.44 | -15.77% | 17.01% | 135.0% |
| 2 | -2.48 | 0.50 | -8.40% | 9.84% | 78.1% |
| 5 | -1.57 | 0.47 | -5.23% | 6.56% | 52.1% |
| 10 | -0.98 | 0.50 | -3.26% | 4.68% | 37.2% |
| 20 | -0.51 | 0.55 | -1.73% | 3.33% | 26.4% |
| 40 | -0.22 | 0.56 | -0.76% | 2.41% | 19.2% |
| 60 | -0.09 | 0.57 | -0.32% | 2.04% | 16.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.16 | -0.14 | -0.12 | 0.19 | -0.08 | 0.12 | 0.16 | 0.02 | 0.15 | -0.06 | 0.02 | 0.07 | -0.06 | 0.31 | 0.07 | 0.08 | -0.07 | -0.10 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.39 | -0.65 | 0.33 | -8.11 | 0.39 | -0.65 |
| 2013 | 0.37 | 1.09 | 0.05 | 0.98 | -8.93 | 1.09 | 0.05 |
| 2014 | -0.21 | 1.40 | 0.70 | 0.68 | -5.99 | 1.40 | 0.70 |
| 2015 | -0.12 | 1.86 | 1.38 | -0.27 | -5.35 | 1.86 | 1.38 |
| 2016 | -0.46 | 0.11 | -0.77 | 0.02 | -4.96 | 0.11 | -0.77 |
| 2017 | -0.85 | 0.89 | 0.05 | -1.00 | -7.59 | 0.89 | 0.05 |
| 2018 | -0.49 | -1.00 | -1.93 | -1.02 | -7.56 | -1.00 | -1.93 |
| 2019 | 0.82 | -0.49 | -1.34 | 2.25 | -3.32 | -0.49 | -1.34 |
| 2020 | 0.36 | 1.07 | 0.70 | 1.61 | -1.15 | 1.07 | 0.70 |
| 2021 | -0.16 | -0.15 | -0.74 | 0.06 | -4.43 | -0.15 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -21% of the gross P&L (16% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.12% against 1.97%).
- Against the market: long side 0.87% a year (Sharpe 0.41), short side 1.10% (Sharpe 0.55; positive = its names lagged the market); long share 44%. Raw: long 8.74%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.53% | 0.34 | 0.35 |
| mid | 38% | 0.74% | 0.47 | 0.34 |
| high | 35% | 0.69% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.162% | -8.2% | 2013 |
| SNTA@2007-02-06 | MDGL | 0.060% | 3.0% | 1296 |
| MWK@2019-06-12 | ATER | -0.058% | -3.0% | 165 |
| APPY@2007-08-28 | RIOT | -0.050% | -2.5% | 435 |
| GME@2004-01-02 | GME | 0.046% | 2.3% | 2283 |
| BODY@2010-10-15 | BODY | -0.045% | -2.3% | 398 |
| ARWR@2004-09-03 | ARWR | 0.045% | 2.3% | 1422 |
| BLNK@2018-02-14 | BLNK | -0.043% | -2.2% | 333 |
| NVAX@2004-01-02 | NVAX | 0.042% | 2.1% | 958 |
| RUBI@2014-04-02 | MGNI | 0.042% | 2.1% | 939 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00538 | 281.1% | -1.5128% | -7.7% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01699 | 25.0% | 0.4247% | 2.2% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01101 | 37.5% | 0.4127% | 2.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00920 | 43.1% | -0.3964% | -2.0% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00728 | -48.6% | -0.3536% | -1.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00723 | 47.2% | 0.3411% | 1.7% |  |
| 2016-10-05 | TOH@2007-10-08 | REN | 0.01641 | 19.5% | 0.3207% | 1.6% |  |
| 2018-11-05 | DMN@2004-01-02 | PYX | -0.01984 | 14.9% | -0.2959% | -1.5% |  |
| 2020-02-07 | SVM@2017-05-15 | SVM | -0.01219 | -23.7% | 0.2893% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00198 | 145.0% | 0.2876% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 84% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.45% against 1.49%).
- Against the market: long side 0.84% a year (Sharpe 0.46), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 56%. Raw: long 8.72%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.18% | 0.12 | 0.35 |
| mid | 48% | 0.71% | 0.49 | 0.34 |
| high | 40% | 0.60% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AG@2010-12-15 | AG | -0.047% | -3.1% | 2238 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.4% | 900 |
| MOV@2004-01-02 | MOV | 0.036% | 2.4% | 2517 |
| FEYE@2013-09-20 | MNDT | 0.034% | 2.3% | 1824 |
| AIMT@2015-08-06 | AIMT | 0.032% | 2.2% | 907 |
| LXU@2004-01-02 | LXU | -0.032% | -2.1% | 1592 |
| AIR@2004-01-02 | AIR | -0.031% | -2.1% | 2517 |
| RDFN@2017-07-28 | RDFN | 0.030% | 2.0% | 858 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.0% | 2008 |
| COHU@2004-01-02 | COHU | -0.029% | -2.0% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00132 | 170.8% | -0.2253% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00130 | 171.6% | 0.2235% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2000% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1632% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00164 | 98.0% | -0.1611% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1605% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1511% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00226 | 65.2% | 0.1473% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1360% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00134 | 91.1% | 0.1218% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.06 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **38,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
