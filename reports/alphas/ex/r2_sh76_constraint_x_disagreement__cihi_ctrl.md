# r2_sh76_constraint_x_disagreement__cihi_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: -max(xr(CI), 0) alone (the constraint hinge, no DIS).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0063 / -3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.18 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.13 |
| residual Sharpe after momentum and reversal | 0.58 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.27 |
| rank IC x 100 | 0.19 | 0.59 |
| IC t-stat | 1.72 | 3.55 |
| P&L t-stat, gross, unsmoothed | 1.03 | 0.36 |
| Sharpe, gross, best-net half-life | 0.45 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.45 | **0.58** | -0.09 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.35 | 0.40 | -0.09 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.03 | -0.42 | -0.07 | 0.20 | -0.68 | -0.17 | 0.00 | -0.12 | 0.12 | 0.20 | 0.22 | 0.33 | 0.17 | -0.29 | 0.65 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.35 | -0.24% | 0.72% | 5.7% |
| 2 | -0.02 | 0.34 | -0.05% | 0.52% | 4.1% |
| 5 | 0.02 | 0.35 | 0.05% | 0.44% | 3.5% |
| 10 | 0.07 | 0.36 | 0.14% | 0.38% | 3.0% |
| 20 | 0.12 | 0.39 | 0.25% | 0.34% | 2.7% |
| 40 | 0.17 | 0.42 | 0.36% | 0.32% | 2.5% |
| 60 | 0.19 | 0.45 | 0.43% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 | 0.19 | 0.20 | 0.21 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 1.32 | 0.98 | 1.80 | 1.19 | 1.32 | 0.98 |
| 2013 | 0.03 | -0.30 | -0.67 | -0.43 | -1.17 | -0.30 | -0.67 |
| 2014 | 0.01 | 1.46 | 1.12 | 1.18 | 0.49 | 1.46 | 1.12 |
| 2015 | 0.17 | 1.83 | 1.49 | 1.21 | 0.58 | 1.83 | 1.49 |
| 2016 | 0.86 | 3.09 | 2.79 | 3.09 | 2.52 | 3.09 | 2.79 |
| 2017 | 0.05 | 0.26 | -0.06 | 0.34 | -0.21 | 0.26 | -0.06 |
| 2018 | -0.15 | -0.55 | -0.86 | 0.09 | -0.52 | -0.55 | -0.86 |
| 2019 | 0.25 | 1.03 | 0.70 | 1.19 | 0.60 | 1.03 | 0.70 |
| 2020 | -0.86 | -2.15 | -2.32 | -2.47 | -2.76 | -2.15 | -2.32 |
| 2021 | 0.94 | 1.49 | 1.31 | 1.01 | 0.69 | 1.49 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.45

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.99% against 0.99%).
- Against the market: long side 0.90% a year (Sharpe 0.74), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 93%. Raw: long 8.77%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 282% | 2.80% | 0.93 | 0.37 |
| mid | -101% | -1.00% | -0.56 | 0.33 |
| high | -81% | -0.81% | -0.64 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.080% | -8.1% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.055% | 5.5% | 1911 |
| CD@2004-01-02 | CAR | -0.038% | -3.8% | 2517 |
| CDIS@2004-01-02 | HLX | -0.036% | -3.6% | 1968 |
| TWP@2004-01-02 | TREX | -0.036% | -3.6% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.035% | -3.6% | 1449 |
| CTRN@2005-05-18 | CTRN | 0.035% | 3.5% | 2517 |
| AMD@2004-01-02 | AMD | -0.034% | -3.4% | 1532 |
| SZI@2004-05-12 | XPO | -0.034% | -3.4% | 2370 |
| GME@2004-01-02 | GME | 0.033% | 3.3% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2000% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1710% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1524% | 1.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00205 | 68.7% | 0.1408% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00121 | 101.1% | 0.1225% | 1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00142 | 84.2% | 0.1193% | 1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00200 | 55.7% | 0.1115% | 1.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00148 | 74.6% | 0.1103% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00075 | 145.0% | 0.1091% | 1.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00129 | 83.0% | 0.1070% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -38% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.76% against 0.73%).
- Against the market: long side 0.85% a year (Sharpe 0.71), short side -0.16% (Sharpe -0.14; positive = its names lagged the market); long share 123%. Raw: long 8.72%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 354% | 2.58% | 0.92 | 0.35 |
| mid | -139% | -1.01% | -0.66 | 0.33 |
| high | -116% | -0.84% | -0.67 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.073% | -10.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.041% | 5.7% | 1911 |
| MGNX@2013-10-10 | MGNX | 0.035% | 4.9% | 1742 |
| CTRN@2005-05-18 | CTRN | 0.034% | 4.6% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.033% | -4.5% | 1449 |
| CD@2004-01-02 | CAR | -0.031% | -4.3% | 2517 |
| CDIS@2004-01-02 | HLX | -0.030% | -4.1% | 1968 |
| ITCI@2014-01-31 | ITCI | -0.030% | -4.1% | 1595 |
| SQ@2015-11-19 | SQ | -0.029% | -4.0% | 1279 |
| AVII@2004-01-02 | SRPT | -0.029% | -3.9% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2762% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1554% | -2.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1416% | 1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00123 | 101.1% | 0.1244% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00062 | 193.5% | -0.1192% | -1.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00155 | 74.6% | 0.1156% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00038 | 281.1% | 0.1082% | 1.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00154 | 68.7% | 0.1058% | 1.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00125 | -82.8% | -0.1031% | -1.4% | yes |
| 2018-04-19 | ACET@2004-01-02 | ACET | 0.00158 | -64.1% | -0.1010% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.19 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **79,095**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
