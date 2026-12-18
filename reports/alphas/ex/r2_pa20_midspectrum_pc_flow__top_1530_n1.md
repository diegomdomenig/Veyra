# r2_pa20_midspectrum_pc_flow__top_1530_n1

Control: continuation of PCs 1-15 on the partial day t alone.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 16% / -11% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 16.1% |
| cost-model cost a year | 7.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 1.09% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.53 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.46 |
| residual Sharpe after momentum and reversal | 0.73 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.52 |
| rank IC x 100 | -0.07 | -0.13 |
| IC t-stat | -0.45 | -0.62 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.39 |
| Sharpe, gross, best-net half-life | 0.56 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.73** | 0.41 | -0.26 | 0.37 |
| unsmoothed (h0) | 0.42 | 0.48 | -0.03 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | -0.02 | 0.12 | -0.08 | -0.03 | 0.47 | 0.29 | 0.26 | 0.19 | -0.30 | -0.30 | -0.20 | -0.20 | 0.17 | 0.40 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.65 | 0.42 | -15.84% | 17.03% | 135.2% |
| 2 | -2.48 | 0.50 | -8.39% | 9.82% | 77.9% |
| 5 | -1.56 | 0.48 | -5.20% | 6.54% | 51.9% |
| 10 | -0.97 | 0.51 | -3.23% | 4.67% | 37.0% |
| 20 | -0.51 | 0.55 | -1.71% | 3.32% | 26.3% |
| 40 | -0.22 | 0.55 | -0.75% | 2.40% | 19.1% |
| 60 | -0.09 | 0.56 | -0.32% | 2.03% | 16.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.15 | -0.15 | -0.12 | 0.19 | -0.06 | 0.13 | 0.15 | 0.03 | 0.15 | -0.04 | 0.03 | 0.06 | -0.07 | 0.29 | 0.08 | 0.08 | -0.07 | -0.11 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.41 | -0.64 | 0.32 | -8.09 | 0.41 | -0.64 |
| 2013 | 0.38 | 1.13 | 0.10 | 0.91 | -8.98 | 1.13 | 0.10 |
| 2014 | -0.22 | 1.36 | 0.67 | 0.65 | -6.06 | 1.36 | 0.67 |
| 2015 | -0.13 | 1.87 | 1.39 | -0.30 | -5.40 | 1.87 | 1.39 |
| 2016 | -0.48 | 0.08 | -0.80 | -0.05 | -5.00 | 0.08 | -0.80 |
| 2017 | -0.88 | 0.85 | 0.02 | -1.09 | -7.65 | 0.85 | 0.02 |
| 2018 | -0.49 | -0.89 | -1.80 | -1.02 | -7.56 | -0.89 | -1.80 |
| 2019 | 0.82 | -0.52 | -1.36 | 2.26 | -3.27 | -0.52 | -1.36 |
| 2020 | 0.39 | 1.01 | 0.65 | 1.60 | -1.16 | 1.01 | 0.65 |
| 2021 | -0.18 | -0.12 | -0.70 | 0.11 | -4.34 | -0.12 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -29% of the gross P&L (16% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.11% against 1.96%).
- Against the market: long side 0.87% a year (Sharpe 0.41), short side 1.09% (Sharpe 0.54; positive = its names lagged the market); long share 45%. Raw: long 8.74%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.51% | 0.32 | 0.35 |
| mid | 39% | 0.77% | 0.48 | 0.34 |
| high | 35% | 0.68% | 0.49 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.163% | -8.3% | 2013 |
| MWK@2019-06-12 | ATER | -0.057% | -2.9% | 165 |
| SNTA@2007-02-06 | MDGL | 0.056% | 2.8% | 1296 |
| GME@2004-01-02 | GME | 0.049% | 2.5% | 2283 |
| APPY@2007-08-28 | RIOT | -0.048% | -2.5% | 435 |
| BODY@2010-10-15 | BODY | -0.047% | -2.4% | 398 |
| ENPH@2012-03-30 | ENPH | -0.044% | -2.2% | 984 |
| RUBI@2014-04-02 | MGNI | 0.043% | 2.2% | 939 |
| BLNK@2018-02-14 | BLNK | -0.043% | -2.2% | 333 |
| NVAX@2004-01-02 | NVAX | 0.043% | 2.2% | 958 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00541 | 281.1% | -1.5193% | -7.8% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01629 | 25.0% | 0.4073% | 2.1% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01049 | 37.5% | 0.3931% | 2.0% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00854 | 43.1% | -0.3676% | -1.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00774 | 47.2% | 0.3649% | 1.9% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.00747 | -48.6% | -0.3625% | -1.9% |  |
| 2020-02-07 | SVM@2017-05-15 | SVM | -0.01408 | -23.7% | 0.3343% | 1.7% |  |
| 2016-10-05 | TOH@2007-10-08 | REN | 0.01646 | 19.5% | 0.3219% | 1.6% |  |
| 2018-11-05 | DMN@2004-01-02 | PYX | -0.02027 | 14.9% | -0.3024% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00194 | 145.0% | 0.2806% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.39% against 1.44%).
- Against the market: long side 0.79% a year (Sharpe 0.43), short side 0.65% (Sharpe 0.34; positive = its names lagged the market); long share 55%. Raw: long 8.67%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.15% | 0.10 | 0.35 |
| mid | 47% | 0.68% | 0.47 | 0.34 |
| high | 43% | 0.61% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AG@2010-12-15 | AG | -0.046% | -3.2% | 2238 |
| MOV@2004-01-02 | MOV | 0.037% | 2.5% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.036% | 2.5% | 900 |
| FEYE@2013-09-20 | MNDT | 0.033% | 2.3% | 1824 |
| LXU@2004-01-02 | LXU | -0.033% | -2.3% | 1592 |
| AIMT@2015-08-06 | AIMT | 0.033% | 2.3% | 907 |
| NBIX@2004-01-02 | NBIX | 0.031% | 2.1% | 2433 |
| AIR@2004-01-02 | AIR | -0.030% | -2.1% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.0% | 2008 |
| COHU@2004-01-02 | COHU | -0.029% | -2.0% | 1046 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00141 | 170.8% | -0.2407% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2269% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2002% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00161 | 98.0% | -0.1578% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1561% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00053 | 281.1% | 0.1499% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00225 | 65.2% | 0.1469% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1371% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00089 | 151.2% | -0.1347% | -0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00130 | 91.1% | 0.1182% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.06 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **37,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
