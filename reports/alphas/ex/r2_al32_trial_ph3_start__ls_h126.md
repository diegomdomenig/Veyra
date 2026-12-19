# r2_al32_trial_ph3_start__ls_h126

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 126 sessions; control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.84 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.84 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0064 / -1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 5.02% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.20% / 1.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.75 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.62 | 0.47 |
| residual Sharpe after momentum and reversal | 0.84 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.80 |
| rank IC x 100 | 0.41 | 0.73 |
| IC t-stat | 1.88 | 2.79 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.51 |
| Sharpe, gross, best-net half-life | 0.83 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.66 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.83 | **0.84** | 0.12 | -0.09 | 0.01 |
| unsmoothed (h0) | 0.62 | 0.60 | 0.11 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.00 | 0.03 | -0.02 | 0.03 | 0.07 | 0.08 | 0.06 | -0.01 | -0.06 | -0.07 | 0.01 | -0.09 | 0.03 | 0.02 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.62 | 3.19% | 0.67% | 5.3% |
| 2 | 0.51 | 0.63 | 3.41% | 0.55% | 4.4% |
| 5 | 0.54 | 0.65 | 3.57% | 0.51% | 4.1% |
| 10 | 0.61 | 0.72 | 4.08% | 0.49% | 3.9% |
| 20 | 0.69 | 0.80 | 4.68% | 0.48% | 3.8% |
| 40 | 0.73 | 0.83 | 5.02% | 0.46% | 3.7% |
| 60 | 0.65 | 0.75 | 4.55% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.45 | 0.47 | 0.46 | 0.42 | 0.39 | 0.38 | 0.32 | 0.31 | 0.33 | 0.31 | 0.33 | 0.32 | 0.28 | 0.31 | 0.28 | 0.28 | 0.24 | 0.21 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.89 | 1.21 | 1.10 | 0.81 | 0.65 | 1.21 | 1.10 |
| 2013 | 2.17 | 1.71 | 1.61 | 1.59 | 1.45 | 1.71 | 1.61 |
| 2014 | 0.17 | -1.02 | -1.12 | -0.68 | -0.81 | -1.02 | -1.12 |
| 2015 | 0.84 | 2.17 | 2.06 | 1.24 | 1.09 | 2.17 | 2.06 |
| 2016 | -0.32 | -0.17 | -0.29 | -0.62 | -0.77 | -0.17 | -0.29 |
| 2017 | -1.26 | -0.89 | -1.01 | -0.79 | -0.93 | -0.89 | -1.01 |
| 2018 | 1.01 | 2.74 | 2.62 | 2.33 | 2.17 | 2.74 | 2.62 |
| 2019 | 0.09 | 0.65 | 0.55 | 0.97 | 0.84 | 0.65 | 0.55 |
| 2020 | -0.10 | 0.56 | 0.47 | -0.08 | -0.20 | 0.56 | 0.47 |
| 2021 | 0.58 | 1.54 | 1.44 | 1.55 | 1.42 | 1.54 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.83

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 4.86% against 5.73%).
- Against the market: long side 4.20% a year (Sharpe 0.40), short side 1.58% (Sharpe 0.17; positive = its names lagged the market); long share 73%. Raw: long 12.02%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.84% | 0.38 | 0.28 |
| mid | 37% | 2.11% | 0.45 | 0.35 |
| high | 31% | 1.78% | 0.56 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.613% | 10.7% | 857 |
| INSY@2013-05-02 | INSY | 0.540% | 9.4% | 1166 |
| ARIA@2004-01-02 |  | 0.506% | 8.8% | 1113 |
| ACAD@2004-05-27 | ACAD | -0.471% | -8.2% | 1744 |
| AXSM@2015-11-19 | AXSM | 0.470% | 8.2% | 695 |
| KPTI@2013-11-06 | KPTI | -0.418% | -7.3% | 1455 |
| JAZZ@2007-06-01 | JAZZ | 0.378% | 6.6% | 2517 |
| MDV@2006-03-15 | MDVN | -0.373% | -6.5% | 708 |
| AVII@2004-01-02 | SRPT | -0.370% | -6.5% | 1824 |
| ACOR@2006-02-10 | ACOR | 0.353% | 6.1% | 1919 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.02074 | 230.9% | 4.7902% | 8.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01231 | 295.4% | -3.6362% | -6.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02980 | 101.1% | 3.0130% | 5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03002 | 97.6% | 2.9306% | 5.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.02165 | 121.7% | 2.6344% | 4.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02795 | 86.9% | 2.4282% | 4.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.01061 | 193.5% | -2.0532% | -3.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02676 | 76.3% | 2.0427% | 3.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.03162 | 64.4% | -2.0354% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01506 | 130.4% | -1.9642% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 101% of the gross P&L (12% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 4.03% against 4.11%).
- Against the market: long side 2.85% a year (Sharpe 0.27), short side 1.27% (Sharpe 0.13; positive = its names lagged the market); long share 69%. Raw: long 10.69%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.24% | 0.28 | 0.27 |
| mid | 27% | 1.12% | 0.24 | 0.35 |
| high | 43% | 1.75% | 0.52 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.799% | 19.5% | 783 |
| TSRO@2012-06-28 |  | 0.512% | 12.5% | 1407 |
| INSY@2013-05-02 | INSY | 0.435% | 10.6% | 1166 |
| CLVS@2011-11-16 | CLVS | 0.417% | 10.1% | 1124 |
| ESPR@2013-06-26 | ESPR | 0.407% | 9.9% | 1458 |
| AVII@2004-01-02 | SRPT | -0.401% | -9.8% | 1824 |
| WPI@2004-01-02 |  | 0.386% | 9.4% | 2116 |
| KPTI@2013-11-06 | KPTI | -0.384% | -9.3% | 1455 |
| AXSM@2015-11-19 | AXSM | 0.382% | 9.3% | 695 |
| MDV@2006-03-15 | MDVN | -0.363% | -8.8% | 628 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.01276 | 295.4% | -3.7708% | -9.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.03233 | 97.6% | 3.1566% | 7.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.02620 | 101.1% | 2.6492% | 6.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.03088 | 77.5% | -2.3945% | -5.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02508 | 86.9% | 2.1788% | 5.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01745 | 121.7% | 2.1223% | 5.2% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.02547 | -73.5% | -1.8720% | -4.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.01629 | 108.0% | 1.7594% | 4.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.02293 | -75.5% | -1.7314% | -4.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02223 | 76.3% | 1.6972% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **78,773**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
