# r2_al1_fda_decision_reaction_drift__ap_univ_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the control group, decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.27 / -0.59 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.32 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 57% / 233% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0636 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.00 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.23 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.45 |
| residual Sharpe after momentum and reversal | 0.27 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.18 |
| rank IC x 100 | -0.00 | -0.20 |
| IC t-stat | -0.01 | -0.95 |
| P&L t-stat, gross, unsmoothed | -1.55 | -1.46 |
| Sharpe, gross, best-net half-life | 0.32 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.27** | 0.08 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.51 | -0.59 | 0.12 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.06 | 0.06 | -0.02 | -0.03 | 0.05 | -0.03 | 0.08 | 0.02 | -0.04 | -0.04 | 0.00 | -0.03 | 0.06 | 0.02 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.51 | -4.49% | 1.24% | 9.8% |
| 2 | -0.66 | -0.47 | -3.97% | 0.96% | 7.6% |
| 5 | -0.45 | -0.28 | -2.64% | 0.80% | 6.4% |
| 10 | -0.36 | -0.20 | -2.15% | 0.71% | 5.6% |
| 20 | 0.06 | 0.19 | 0.37% | 0.62% | 4.9% |
| 40 | 0.19 | 0.32 | 1.17% | 0.52% | 4.1% |
| 60 | 0.16 | 0.29 | 0.96% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.06 | -0.06 | -0.02 | 0.19 | 0.13 | 0.36 | 0.44 | 0.45 | 0.47 | 0.51 | 0.43 | 0.46 | 0.42 | 0.50 | 0.53 | 0.66 | 0.61 | 0.48 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.67 | 1.17 | 1.07 | 1.41 | 1.24 | 1.17 | 1.07 |
| 2013 | 0.04 | 0.78 | 0.65 | -0.05 | -0.27 | 0.78 | 0.65 |
| 2014 | -0.03 | 0.74 | 0.57 | -0.64 | -0.91 | 0.74 | 0.57 |
| 2015 | 0.78 | 0.02 | -0.14 | 0.37 | 0.11 | 0.02 | -0.14 |
| 2016 | -0.18 | 0.54 | 0.43 | -0.65 | -0.90 | 0.54 | 0.43 |
| 2017 | 0.46 | -0.08 | -0.25 | -1.55 | -1.80 | -0.08 | -0.25 |
| 2018 | -1.08 | -1.84 | -1.98 | -1.65 | -1.87 | -1.84 | -1.98 |
| 2019 | 0.14 | -0.53 | -0.65 | 1.76 | 1.41 | -0.53 | -0.65 |
| 2020 | -0.97 | 1.54 | 1.42 | -0.89 | -1.08 | 1.54 | 1.42 |
| 2021 | -0.28 | 0.54 | 0.41 | -1.60 | -1.87 | 0.54 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 113% of the gross P&L (57% of the absolute contributions); top 10 names: 233%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.82% against 1.94%).
- Against the market: long side 1.20% a year (Sharpe 0.18), short side 0.73% (Sharpe 0.13; positive = its names lagged the market); long share 62%. Raw: long 8.79%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.54% | -0.20 | 0.18 |
| mid | 16% | 0.30% | 0.07 | 0.22 |
| high | 112% | 2.17% | 0.47 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.881% | 45.4% | 2019 |
| LLY@2004-01-02 | LLY | 0.854% | 44.0% | 2492 |
| REGN@2004-01-02 | REGN | 0.811% | 41.8% | 2492 |
| EXEL@2004-01-02 | EXEL | 0.811% | 41.8% | 1638 |
| INCY@2004-01-02 | INCY | 0.665% | 34.3% | 2492 |
| EOLS@2018-02-08 | EOLS | -0.558% | -28.8% | 274 |
| GILD@2004-01-02 | GILD | 0.540% | 27.9% | 2492 |
| VRTX@2004-01-02 | VRTX | 0.527% | 27.2% | 2492 |
| EGRX@2014-02-12 | EGRX | -0.448% | -23.1% | 1680 |
| IMMU@2004-01-02 |  | 0.437% | 22.5% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08729 | 55.4% | 4.8321% | 25.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.06302 | -44.4% | -2.8001% | -14.5% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06039 | -44.3% | 2.6752% | 13.8% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.06860 | 33.5% | 2.2967% | 11.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02231 | 98.0% | 2.1858% | 11.3% |  |
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.04720 | 43.2% | -2.0406% | -10.5% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.11313 | -17.4% | -1.9710% | -10.2% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.13984 | 13.4% | 1.8801% | 9.7% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.09969 | 17.9% | 1.7836% | 9.2% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.08431 | 20.6% | -1.7339% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 83% of the gross P&L (51% of the absolute contributions); top 10 names: 81%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -2.90% against -3.07%).
- Against the market: long side -1.12% a year (Sharpe -0.20), short side -1.96% (Sharpe -0.37; positive = its names lagged the market); long share 36%. Raw: long 5.55%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.67% | -0.20 | 0.15 |
| mid | 64% | -1.95% | -0.47 | 0.16 |
| high | 14% | -0.44% | -0.10 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.621% | 20.3% | 1510 |
| VRX@2004-01-02 | BHC | -0.516% | 16.8% | 1934 |
| REGN@2004-01-02 | REGN | 0.477% | -15.6% | 1934 |
| EGRX@2014-02-12 | EGRX | -0.475% | 15.5% | 1530 |
| AMGN@2004-01-02 | AMGN | -0.460% | 15.0% | 1934 |
| PFE@2004-01-02 | PFE | 0.403% | -13.2% | 1934 |
| ALXN@2004-01-02 |  | -0.390% | 12.7% | 1836 |
| HRTX@2014-01-23 | HRTX | -0.342% | 11.2% | 1496 |
| JNJ@2004-01-02 | JNJ | -0.292% | 9.5% | 1934 |
| SUPN@2012-05-01 | SUPN | -0.273% | 8.9% | 1500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.10995 | -23.4% | 2.5689% | -8.4% |  |
| 2016-01-28 | EGRX@2014-02-12 | EGRX | 0.16971 | 12.2% | 2.0778% | -6.8% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.10767 | -17.9% | -1.9248% | 6.3% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13843 | 13.7% | 1.8942% | -6.2% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.14704 | -12.8% | -1.8765% | 6.1% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.09528 | 19.6% | -1.8708% | 6.1% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.22473 | -8.1% | 1.8137% | -5.9% |  |
| 2016-02-08 | EGRX@2014-02-12 | EGRX | 0.17575 | -9.8% | -1.7171% | 5.6% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.22419 | 7.6% | -1.6996% | 5.5% |  |
| 2015-09-25 | SGEN@2004-01-02 | SGEN | 0.19337 | -8.5% | -1.6376% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.06 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **75,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
