# r2_pr46_lottery_x_cgo__cgo_ctrl

Control: xr(CGO) alone (the capital-gains overhang).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 13% / 19% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.23 |
| residual Sharpe after momentum and reversal | 0.20 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.27 |
| rank IC x 100 | 0.59 | 0.82 |
| IC t-stat | 2.65 | 2.97 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.70 |
| Sharpe, gross, best-net half-life | 0.37 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.20** | 0.90 | -0.07 | 0.90 |
| unsmoothed (h0) | -0.31 | -0.36 | 0.68 | -0.59 | 0.74 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.20 | 0.09 | 0.04 | -0.02 | -0.16 | 0.87 | 0.04 | 0.39 | 0.27 | -0.37 | -0.36 | -0.26 | -0.26 | 0.25 | 0.87 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | -0.31 | -3.20% | 1.58% | 12.6% |
| 2 | -0.41 | -0.18 | -1.78% | 0.74% | 5.9% |
| 5 | -0.24 | -0.06 | -1.03% | 0.54% | 4.3% |
| 10 | -0.10 | 0.06 | -0.43% | 0.44% | 3.5% |
| 20 | 0.04 | 0.19 | 0.19% | 0.37% | 2.9% |
| 40 | 0.17 | 0.31 | 0.75% | 0.33% | 2.6% |
| 60 | 0.24 | 0.37 | 1.04% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.62 | 0.64 | 0.69 | 0.69 | 0.69 | 0.72 | 0.75 | 0.75 | 0.74 | 0.73 | 0.77 | 0.79 | 0.82 | 0.80 | 0.80 | 0.81 | 0.83 | 0.85 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.07 | -0.25 | -1.33 | -1.94 | -0.07 | -0.25 |
| 2013 | 0.77 | 0.96 | 0.75 | 1.09 | 0.39 | 0.96 | 0.75 |
| 2014 | 0.21 | 0.17 | -0.06 | 0.36 | -0.31 | 0.17 | -0.06 |
| 2015 | 1.91 | 1.65 | 1.52 | 1.20 | 0.76 | 1.65 | 1.52 |
| 2016 | -0.21 | -1.36 | -1.51 | -1.34 | -1.94 | -1.36 | -1.51 |
| 2017 | 0.42 | 0.90 | 0.74 | 0.03 | -0.58 | 0.90 | 0.74 |
| 2018 | 1.10 | 1.18 | 1.02 | 0.68 | 0.12 | 1.18 | 1.02 |
| 2019 | -0.03 | -0.35 | -0.48 | -0.93 | -1.40 | -0.35 | -0.48 |
| 2020 | 0.63 | 0.27 | 0.18 | -1.08 | -1.31 | 0.27 | 0.18 |
| 2021 | 1.13 | 0.83 | 0.71 | -0.35 | -0.78 | 0.83 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -94% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.56% against 1.61%).
- Against the market: long side 1.17% a year (Sharpe 0.47), short side 0.44% (Sharpe 0.22; positive = its names lagged the market); long share 73%. Raw: long 9.04%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.61% | 0.35 | 0.37 |
| mid | 76% | 1.23% | 0.67 | 0.33 |
| high | -14% | -0.23% | -0.12 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.049% | 3.1% | 857 |
| AXSM@2015-11-19 | AXSM | 0.044% | 2.8% | 695 |
| ICPT@2012-10-11 | ICPT | 0.044% | 2.8% | 2014 |
| MGNX@2013-10-10 | MGNX | -0.042% | -2.6% | 1742 |
| CCw@2015-06-19 | CC | 0.039% | 2.4% | 1385 |
| SDRL@2010-04-15 | SDRL | 0.036% | 2.2% | 1151 |
| MRTX@2013-07-15 | MRTX | 0.035% | 2.2% | 1112 |
| STRP@2013-08-01 |  | 0.034% | 2.1% | 565 |
| TROX@2012-06-18 | TROX | 0.034% | 2.1% | 1658 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.0% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00139 | 281.1% | 0.3900% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00120 | 199.7% | 0.2406% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2367% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1426% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00105 | 130.0% | -0.1371% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00131 | 98.0% | 0.1281% | 0.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00146 | 83.4% | 0.1218% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1203% | -0.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00170 | 70.5% | 0.1201% | 0.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00117 | 101.1% | 0.1185% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 171% of the gross P&L (13% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.38% against -1.36%).
- Against the market: long side -0.48% a year (Sharpe -0.20), short side -0.89% (Sharpe -0.41; positive = its names lagged the market); long share 35%. Raw: long 7.41%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | -0.13% | -0.07 | 0.37 |
| mid | 21% | -0.29% | -0.17 | 0.33 |
| high | 69% | -0.94% | -0.48 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.041% | -3.0% | 2013 |
| INSM@2004-01-02 | INSM | -0.039% | 2.8% | 2054 |
| PCYC@2004-01-02 |  | 0.038% | -2.8% | 854 |
| MGNX@2013-10-10 | MGNX | -0.036% | 2.6% | 1742 |
| TREE@2008-08-21 | TREE | 0.030% | -2.2% | 1742 |
| MRTX@2013-07-15 | MRTX | 0.030% | -2.2% | 1112 |
| MED@2004-01-02 | MED | 0.029% | -2.2% | 2517 |
| SODA@2010-11-03 |  | 0.029% | -2.1% | 1745 |
| SDRL@2010-04-15 | SDRL | 0.029% | -2.1% | 1151 |
| TRGP@2010-12-07 | TRGP | 0.029% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00117 | 281.1% | 0.3292% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00101 | 199.7% | 0.2011% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1718% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00097 | 170.8% | -0.1661% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1641% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00126 | 130.0% | -0.1637% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1585% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1433% | 1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00194 | 68.6% | 0.1328% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00109 | 119.6% | -0.1307% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.59 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **27,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
