# r2_al1_fda_decision_reaction_drift__ap_univ

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the whole universe as the zero-score control group instead of E_drug, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.36** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.31 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.36 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 58% / 102% |
| rank IC (1 session ahead), mean | -0.0066 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -1.36 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.36% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 1.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.24 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.35 | -0.11 |
| residual Sharpe after momentum and reversal | 0.31 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.22 |
| rank IC x 100 | -0.66 | -0.72 |
| IC t-stat | -1.36 | -2.22 |
| P&L t-stat, gross, unsmoothed | -1.04 | -0.36 |
| Sharpe, gross, best-net half-life | 0.36 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.36 | **0.31** | 0.09 | 0.05 | 0.01 |
| unsmoothed (h0) | -0.35 | -0.42 | 0.06 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.08 | 0.06 | -0.01 | -0.07 | 0.06 | -0.03 | 0.06 | 0.02 | -0.02 | -0.03 | 0.01 | -0.02 | 0.03 | 0.02 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.35 | -2.72% | 1.13% | 9.0% |
| 2 | -0.68 | -0.47 | -3.29% | 0.93% | 7.4% |
| 5 | -0.77 | -0.59 | -3.97% | 0.80% | 6.4% |
| 10 | -0.51 | -0.35 | -2.72% | 0.70% | 5.5% |
| 20 | 0.15 | 0.29 | 0.82% | 0.58% | 4.6% |
| 40 | 0.24 | 0.36 | 1.36% | 0.51% | 4.1% |
| 60 | 0.15 | 0.27 | 0.83% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.66 | -0.38 | -0.32 | -0.49 | -0.06 | -0.09 | 0.09 | 0.18 | -0.06 | -0.29 | 0.14 | 0.15 | 0.11 | 0.20 | 0.46 | 0.52 | 0.47 | 0.94 | 0.88 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 6.54 | 1.74 | 1.62 | 1.46 | 1.27 | 1.74 | 1.62 |
| 2013 | -1.65 | -0.03 | -0.19 | -0.67 | -0.96 | -0.03 | -0.19 |
| 2014 | -2.31 | -0.57 | -0.71 | -0.48 | -0.82 | -0.57 | -0.71 |
| 2015 | 0.55 | 0.40 | 0.26 | 0.63 | 0.20 | 0.40 | 0.26 |
| 2016 | 1.40 | 0.91 | 0.78 | 1.55 | 1.32 | 0.91 | 0.78 |
| 2017 | -2.67 | 0.16 | 0.01 | -1.41 | -1.74 | 0.16 | 0.01 |
| 2018 | -0.12 | -1.81 | -1.96 | -0.60 | -0.94 | -1.81 | -1.96 |
| 2019 | 1.75 | 0.08 | -0.04 | 1.56 | 1.09 | 0.08 | -0.04 |
| 2020 | -3.16 | 1.32 | 1.20 | -1.04 | -1.26 | 1.32 | 1.20 |
| 2021 | -0.79 | 0.57 | 0.45 | -1.38 | -1.70 | 0.57 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.36

- Top 1% of name-days: 65% of the gross P&L (58% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 2.00% against 2.10%).
- Against the market: long side 0.81% a year (Sharpe 0.13), short side 1.27% (Sharpe 0.23; positive = its names lagged the market); long share 39%. Raw: long 7.62%, short -5.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.31% | 0.12 | 0.16 |
| mid | 44% | 0.92% | 0.24 | 0.18 |
| high | 41% | 0.86% | 0.19 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EOLS@2018-02-08 | EOLS | -0.595% | -28.4% | 274 |
| ABBVw@2012-12-10 | ABBV | 0.582% | 27.8% | 1923 |
| EXEL@2004-01-02 | EXEL | 0.577% | 27.6% | 1604 |
| REGN@2004-01-02 | REGN | 0.572% | 27.3% | 2255 |
| BMRN@2004-01-02 | BMRN | -0.540% | -25.8% | 2255 |
| VRTX@2004-01-02 | VRTX | 0.527% | 25.1% | 2255 |
| SGEN@2004-01-02 | SGEN | 0.487% | 23.2% | 2255 |
| KERX@2004-01-02 | KERX | 0.466% | 22.2% | 789 |
| LLY@2004-01-02 | LLY | 0.435% | 20.8% | 2255 |
| EGRX@2014-02-12 | EGRX | -0.365% | -17.4% | 1667 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06604 | 55.4% | 3.6557% | 17.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.06819 | -44.4% | -3.0297% | -14.5% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05291 | -44.3% | 2.3436% | 11.2% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.16247 | -12.0% | -1.9421% | -9.3% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10711 | 17.9% | 1.9164% | 9.2% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.10538 | -17.4% | -1.8360% | -8.8% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.16088 | 11.4% | 1.8348% | 8.8% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.10165 | 16.2% | 1.6472% | 7.9% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.10064 | 15.7% | 1.5779% | 7.5% |  |
| 2016-09-28 | EXEL@2004-01-02 | EXEL | 0.11322 | -13.8% | -1.5579% | -7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 26% of the gross P&L (47% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -1.50% against -1.50%).
- Against the market: long side -0.79% a year (Sharpe -0.20), short side -0.72% (Sharpe -0.19; positive = its names lagged the market); long share 52%. Raw: long 2.21%, short -3.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.65% | -0.22 | 0.07 |
| mid | 33% | -0.49% | -0.17 | 0.07 |
| high | 25% | -0.37% | -0.11 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.613% | 40.8% | 738 |
| BIIB@2004-01-02 | BIIB | -0.408% | 27.1% | 880 |
| VRX@2004-01-02 | BHC | -0.378% | 25.1% | 880 |
| VRTX@2004-01-02 | VRTX | 0.363% | -24.1% | 880 |
| PFE@2004-01-02 | PFE | 0.352% | -23.4% | 880 |
| INSM@2004-01-02 | INSM | 0.234% | -15.6% | 828 |
| ESPR@2013-06-26 | ESPR | 0.233% | -15.5% | 757 |
| LLY@2004-01-02 | LLY | -0.232% | 15.4% | 880 |
| APLS@2017-11-09 | APLS | 0.229% | -15.2% | 401 |
| REGN@2004-01-02 | REGN | -0.225% | 14.9% | 880 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.20669 | -13.0% | 2.6916% | -17.9% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.15258 | -14.6% | -2.2273% | 14.8% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.15003 | 14.3% | 2.1470% | -14.3% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.12234 | 17.1% | -2.0932% | 13.9% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.20467 | 9.1% | -1.8690% | 12.4% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.22452 | -8.1% | 1.8120% | -12.1% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.16990 | 10.6% | 1.8085% | -12.0% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.15175 | 11.9% | 1.8012% | -12.0% |  |
| 2018-10-25 | INSM@2004-01-02 | INSM | -0.22400 | 7.6% | -1.6981% | 11.3% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.16956 | -9.9% | 1.6723% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.57 | -0.58 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **17,614**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
