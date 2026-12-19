# r2_al1_fda_decision_reaction_drift__nomap

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; catalogue main on the sponsor mapping without the abbreviation rule (the clean table before 2026-12-18).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.00 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.02 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1739% / 30% / 4351% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.68% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.71% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | -0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.20 | -0.14 |
| residual Sharpe after momentum and reversal | -0.00 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.08 |
| rank IC x 100 | -0.24 | -1.10 |
| IC t-stat | -0.47 | -1.86 |
| P&L t-stat, gross, unsmoothed | -0.63 | -0.47 |
| Sharpe, gross, best-net half-life | 0.01 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **-0.00** | 0.07 | -0.02 | 0.00 |
| unsmoothed (h0) | -0.20 | -0.22 | 0.05 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.07 | 0.05 | 0.00 | -0.05 | 0.05 | 0.02 | 0.00 | 0.03 | -0.01 | -0.01 | 0.03 | 0.02 | 0.01 | 0.02 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | -0.20 | -2.34% | 1.18% | 9.4% |
| 2 | -0.61 | -0.42 | -3.54% | 0.96% | 7.6% |
| 5 | -0.59 | -0.43 | -3.61% | 0.81% | 6.4% |
| 10 | -0.47 | -0.33 | -2.91% | 0.69% | 5.5% |
| 20 | -0.26 | -0.14 | -1.70% | 0.58% | 4.6% |
| 40 | -0.11 | 0.01 | -0.68% | 0.50% | 4.0% |
| 60 | -0.20 | -0.09 | -1.25% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | 0.02 | -0.10 | -0.46 | -0.37 | 0.10 | 0.20 | 0.02 | -0.19 | -0.09 | 0.09 | 0.23 | 0.50 | 0.63 | 1.21 | 0.89 | 0.75 | 1.12 | 0.93 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.63 | 0.84 | 0.78 | 1.57 | 1.43 | 0.84 | 0.78 |
| 2013 | -1.66 | -0.93 | -1.06 | 0.06 | -0.20 | -0.93 | -1.06 |
| 2014 | -2.59 | -0.97 | -1.09 | -0.30 | -0.57 | -0.97 | -1.09 |
| 2015 | 0.09 | -0.35 | -0.47 | 0.36 | 0.08 | -0.35 | -0.47 |
| 2016 | 3.54 | 1.36 | 1.24 | 2.34 | 2.14 | 1.36 | 1.24 |
| 2017 | -0.69 | -0.78 | -0.90 | 0.22 | -0.02 | -0.78 | -0.90 |
| 2018 | 1.15 | -0.94 | -1.07 | -0.91 | -1.22 | -0.94 | -1.07 |
| 2019 | -0.89 | -0.33 | -0.44 | 1.66 | 1.32 | -0.33 | -0.44 |
| 2020 | -2.00 | 0.91 | 0.80 | -1.29 | -1.51 | 0.91 | 0.80 |
| 2021 | 0.02 | 0.52 | 0.40 | -1.77 | -2.05 | 0.52 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: -1739% of the gross P&L (30% of the absolute contributions); top 10 names: 4351%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.14% against 0.04%).
- Against the market: long side 0.74% a year (Sharpe 0.10), short side -0.71% (Sharpe -0.10; positive = its names lagged the market); long share 2304%. Raw: long 7.06%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -179% | -0.07% | -0.02 | 0.13 |
| mid | -720% | -0.28% | -0.07 | 0.16 |
| high | 999% | 0.39% | 0.08 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.730% | 1894.7% | 1923 |
| BMRN@2004-01-02 | BMRN | -0.673% | -1745.4% | 2161 |
| VRTX@2004-01-02 | VRTX | 0.621% | 1610.4% | 2161 |
| REGN@2004-01-02 | REGN | 0.600% | 1556.9% | 2161 |
| EXEL@2004-01-02 | EXEL | 0.594% | 1540.7% | 1581 |
| SGEN@2004-01-02 | SGEN | 0.516% | 1337.4% | 2161 |
| VNDA@2006-04-12 | VNDA | 0.409% | 1060.8% | 1923 |
| PGNX@2004-01-02 | PGNX | -0.385% | -998.5% | 664 |
| EGRX@2014-02-12 | EGRX | -0.380% | -985.6% | 1667 |
| VRX@2004-01-02 | BHC | -0.355% | -920.7% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 1115.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.09442 | -44.4% | -4.1950% | -1089.5% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.17014 | -17.2% | 2.9319% | 761.5% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.18372 | -12.0% | -2.1961% | -570.4% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18315 | 11.4% | 2.0887% | 542.5% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12569 | -16.3% | 2.0427% | 530.5% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04333 | -44.3% | 1.9192% | 498.5% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.12009 | 15.7% | 1.8830% | 489.0% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10421 | 17.9% | 1.8644% | 484.2% |  |
| 2017-03-15 | AMPH@2014-06-25 | AMPH | -0.17365 | 10.1% | -1.7508% | -454.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -58% of the gross P&L (39% of the absolute contributions); top 10 names: 91%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -1.03% against -1.07%).
- Against the market: long side -0.02% a year (Sharpe -0.00), short side -1.04% (Sharpe -0.18; positive = its names lagged the market); long share 2%. Raw: long 2.91%, short -3.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.14% | -0.05 | 0.06 |
| mid | 74% | -0.79% | -0.23 | 0.07 |
| high | 13% | -0.14% | -0.03 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SUPN@2012-05-01 | SUPN | 0.656% | -61.5% | 818 |
| OMER@2009-10-08 | OMER | -0.576% | 54.0% | 837 |
| VRX@2004-01-02 | BHC | -0.529% | 49.6% | 946 |
| BIIB@2004-01-02 | BIIB | -0.512% | 48.0% | 946 |
| VRTX@2004-01-02 | VRTX | 0.470% | -44.1% | 946 |
| RDUS@2014-06-06 | RDUS | -0.460% | 43.1% | 818 |
| JNJ@2004-01-02 | JNJ | -0.337% | 31.5% | 946 |
| PTLA@2013-05-22 |  | 0.302% | -28.3% | 643 |
| INSM@2004-01-02 | INSM | 0.279% | -26.2% | 899 |
| SGEN@2004-01-02 | SGEN | -0.261% | 24.5% | 946 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.14159 | -23.4% | 3.3081% | -31.0% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22182 | -13.0% | 2.8886% | -27.1% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15100 | 17.1% | -2.5836% | 24.2% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17868 | 14.3% | 2.5571% | -24.0% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16467 | -14.6% | -2.4037% | 22.5% |  |
| 2021-11-01 | OMER@2009-10-08 | OMER | -0.22704 | 9.7% | -2.2089% | 20.7% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19819 | 10.6% | 2.1097% | -19.8% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12159 | -17.2% | 2.0952% | -19.7% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21993 | 9.1% | -2.0083% | 18.8% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20098 | -9.9% | 1.9822% | -18.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | -0.82 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **76,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
