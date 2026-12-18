# r2_al1_fda_decision_reaction_drift__ap_univ_d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the control group, decayed over 40.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.30 / -0.47 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.34 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 57% / 202% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0636 / -1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 1.36% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.25 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.39 | -0.35 |
| residual Sharpe after momentum and reversal | 0.30 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.23 |
| rank IC x 100 | 0.04 | -0.15 |
| IC t-stat | 0.13 | -0.70 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.13 |
| Sharpe, gross, best-net half-life | 0.35 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.35 | **0.30** | 0.08 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.39 | -0.47 | 0.12 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.06 | 0.06 | -0.02 | -0.02 | 0.05 | -0.03 | 0.08 | 0.01 | -0.04 | -0.04 | -0.01 | -0.04 | 0.06 | 0.02 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.39 | -3.70% | 1.21% | 9.6% |
| 2 | -0.53 | -0.33 | -3.12% | 0.95% | 7.5% |
| 5 | -0.33 | -0.16 | -1.94% | 0.80% | 6.4% |
| 10 | -0.25 | -0.10 | -1.49% | 0.70% | 5.5% |
| 20 | 0.15 | 0.28 | 0.93% | 0.61% | 4.8% |
| 40 | 0.22 | 0.35 | 1.36% | 0.54% | 4.3% |
| 60 | 0.17 | 0.29 | 1.01% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.12 | 0.01 | 0.05 | 0.18 | 0.14 | 0.38 | 0.47 | 0.44 | 0.47 | 0.53 | 0.42 | 0.46 | 0.38 | 0.47 | 0.51 | 0.63 | 0.60 | 0.49 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.67 | 1.17 | 1.07 | 1.41 | 1.24 | 1.17 | 1.07 |
| 2013 | 0.32 | 0.78 | 0.65 | 0.01 | -0.19 | 0.78 | 0.65 |
| 2014 | 0.10 | 0.52 | 0.35 | -0.13 | -0.44 | 0.52 | 0.35 |
| 2015 | 1.17 | 0.29 | 0.13 | 0.37 | 0.08 | 0.29 | 0.13 |
| 2016 | -0.18 | 0.49 | 0.38 | -0.65 | -0.90 | 0.49 | 0.38 |
| 2017 | 0.49 | 0.14 | -0.03 | -1.09 | -1.32 | 0.14 | -0.03 |
| 2018 | -0.99 | -1.89 | -2.03 | -1.64 | -1.86 | -1.89 | -2.03 |
| 2019 | -0.00 | -0.36 | -0.48 | 1.85 | 1.51 | -0.36 | -0.48 |
| 2020 | -0.97 | 1.38 | 1.26 | -0.89 | -1.08 | 1.38 | 1.26 |
| 2021 | -0.36 | 0.59 | 0.46 | -1.33 | -1.60 | 0.59 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.35

- Top 1% of name-days: 102% of the gross P&L (57% of the absolute contributions); top 10 names: 202%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.95% against 2.15%).
- Against the market: long side 1.29% a year (Sharpe 0.19), short side 0.85% (Sharpe 0.15; positive = its names lagged the market); long share 60%. Raw: long 9.02%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.21% | -0.08 | 0.17 |
| mid | 18% | 0.38% | 0.09 | 0.22 |
| high | 92% | 1.98% | 0.41 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.980% | 45.7% | 1997 |
| REGN@2004-01-02 | REGN | 0.839% | 39.1% | 2484 |
| EXEL@2004-01-02 | EXEL | 0.797% | 37.2% | 1638 |
| LLY@2004-01-02 | LLY | 0.767% | 35.7% | 2484 |
| INCY@2004-01-02 | INCY | 0.681% | 31.7% | 2484 |
| EOLS@2018-02-08 | EOLS | -0.568% | -26.5% | 274 |
| VRTX@2004-01-02 | VRTX | 0.532% | 24.8% | 2484 |
| EGRX@2014-02-12 | EGRX | -0.512% | -23.9% | 1680 |
| IMMU@2004-01-02 |  | 0.441% | 20.5% | 926 |
| RDUS@2014-06-06 | RDUS | 0.382% | 17.8% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08729 | 55.4% | 4.8321% | 22.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.06321 | -44.4% | -2.8085% | -13.1% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06146 | -44.3% | 2.7224% | 12.7% |  |
| 2013-08-21 | INCY@2004-01-02 | INCY | 0.06860 | 33.5% | 2.2967% | 10.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02238 | 98.0% | 2.1933% | 10.2% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.11415 | -17.4% | -1.9887% | -9.3% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.14015 | 13.4% | 1.8843% | 8.8% |  |
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.04288 | 43.2% | -1.8538% | -8.7% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.08748 | 20.6% | -1.7991% | -8.4% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.09966 | 17.9% | 1.7830% | 8.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 87% of the gross P&L (51% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -2.20% against -2.30%).
- Against the market: long side -0.75% a year (Sharpe -0.14), short side -1.56% (Sharpe -0.30; positive = its names lagged the market); long share 32%. Raw: long 5.86%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.46% | -0.14 | 0.15 |
| mid | 69% | -1.59% | -0.39 | 0.16 |
| high | 11% | -0.26% | -0.06 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.620% | 26.9% | 1484 |
| VRX@2004-01-02 | BHC | -0.511% | 22.2% | 1876 |
| REGN@2004-01-02 | REGN | 0.481% | -20.9% | 1876 |
| EGRX@2014-02-12 | EGRX | -0.474% | 20.6% | 1504 |
| AMGN@2004-01-02 | AMGN | -0.465% | 20.2% | 1876 |
| PFE@2004-01-02 | PFE | 0.398% | -17.3% | 1876 |
| ALXN@2004-01-02 |  | -0.387% | 16.8% | 1778 |
| JNJ@2004-01-02 | JNJ | -0.356% | 15.4% | 1876 |
| HRTX@2014-01-23 | HRTX | -0.330% | 14.3% | 1470 |
| JAZZ@2007-06-01 | JAZZ | 0.292% | -12.7% | 1876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.13939 | -23.4% | 3.2567% | -14.1% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.11726 | -17.9% | -2.0962% | 9.1% |  |
| 2016-01-28 | EGRX@2014-02-12 | EGRX | 0.16971 | 12.2% | 2.0778% | -9.0% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13843 | 13.7% | 1.8942% | -8.2% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.14704 | -12.8% | -1.8765% | 8.2% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.09528 | 19.6% | -1.8708% | 8.1% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.22473 | -8.1% | 1.8137% | -7.9% |  |
| 2016-02-08 | EGRX@2014-02-12 | EGRX | 0.17575 | -9.8% | -1.7171% | 7.5% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.22419 | 7.6% | -1.6996% | 7.4% |  |
| 2015-09-25 | SGEN@2004-01-02 | SGEN | 0.19337 | -8.5% | -1.6376% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.00 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **18,034**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
