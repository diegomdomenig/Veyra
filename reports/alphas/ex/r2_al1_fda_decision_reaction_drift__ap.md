# r2_al1_fda_decision_reaction_drift__ap

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only (variant d), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.30 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.33 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 30% / 161% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 4.3% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 1.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.19 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.35 | -0.31 |
| residual Sharpe after momentum and reversal | 0.30 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.19 |
| rank IC x 100 | 0.18 | -1.15 |
| IC t-stat | 0.34 | -1.81 |
| P&L t-stat, gross, unsmoothed | -1.07 | -1.00 |
| Sharpe, gross, best-net half-life | 0.32 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.30** | 0.07 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.35 | -0.38 | 0.04 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.09 | 0.05 | -0.01 | -0.06 | 0.04 | -0.00 | -0.00 | 0.04 | -0.00 | -0.02 | 0.06 | 0.02 | -0.00 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.35 | -2.99% | 1.15% | 9.1% |
| 2 | -0.55 | -0.36 | -3.13% | 0.95% | 7.5% |
| 5 | -0.64 | -0.47 | -3.81% | 0.83% | 6.6% |
| 10 | -0.41 | -0.26 | -2.56% | 0.73% | 5.8% |
| 20 | -0.03 | 0.10 | -0.17% | 0.61% | 4.8% |
| 40 | 0.21 | 0.32 | 1.41% | 0.55% | 4.3% |
| 60 | 0.12 | 0.23 | 0.78% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.51 | 0.28 | -0.15 | 0.30 | 0.46 | 0.35 | 0.33 | 0.09 | 0.18 | 0.42 | 0.35 | 0.71 | 0.72 | 1.15 | 1.02 | 0.82 | 1.43 | 1.44 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.95 | 1.12 | 1.01 | 1.34 | 1.16 | 1.12 | 1.01 |
| 2013 | -1.18 | -0.86 | -1.00 | 0.10 | -0.17 | -0.86 | -1.00 |
| 2014 | -3.72 | -0.36 | -0.48 | -1.13 | -1.38 | -0.36 | -0.48 |
| 2015 | 0.24 | 0.66 | 0.53 | 0.35 | 0.05 | 0.66 | 0.53 |
| 2016 | 3.52 | 1.48 | 1.37 | 2.32 | 2.13 | 1.48 | 1.37 |
| 2017 | 0.27 | -0.05 | -0.19 | -1.36 | -1.62 | -0.05 | -0.19 |
| 2018 | 0.90 | -1.33 | -1.46 | -0.51 | -0.81 | -1.33 | -1.46 |
| 2019 | 0.80 | 0.07 | -0.03 | 1.23 | 0.85 | 0.07 | -0.03 |
| 2020 | -0.58 | 1.47 | 1.37 | -0.83 | -1.03 | 1.47 | 1.37 |
| 2021 | -0.22 | 0.16 | 0.04 | -1.57 | -1.85 | 0.16 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 64% of the gross P&L (30% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 2.15% against 2.19%).
- Against the market: long side 0.41% a year (Sharpe 0.05), short side 1.77% (Sharpe 0.23; positive = its names lagged the market); long share 19%. Raw: long 7.23%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.65% | 0.21 | 0.13 |
| mid | 11% | 0.24% | 0.05 | 0.18 |
| high | 59% | 1.30% | 0.25 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.689% | 31.5% | 2006 |
| EOLS@2018-02-08 | EOLS | -0.665% | -30.4% | 274 |
| REGN@2004-01-02 | REGN | 0.641% | 29.3% | 2338 |
| EXEL@2004-01-02 | EXEL | 0.605% | 27.6% | 1604 |
| KERX@2004-01-02 | KERX | 0.591% | 27.0% | 872 |
| VRTX@2004-01-02 | VRTX | 0.589% | 26.9% | 2338 |
| SGEN@2004-01-02 | SGEN | 0.563% | 25.7% | 2338 |
| LLY@2004-01-02 | LLY | 0.526% | 24.0% | 2338 |
| BMRN@2004-01-02 | BMRN | -0.489% | -22.4% | 2338 |
| GILD@2004-01-02 | GILD | 0.483% | 22.1% | 2338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 19.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.07978 | -44.4% | -3.5448% | -16.2% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.18879 | -12.0% | -2.2567% | -10.3% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18498 | 11.4% | 2.1096% | 9.6% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.11910 | -17.4% | -2.0751% | -9.5% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.11748 | -16.3% | 1.9093% | 8.7% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04280 | -44.3% | 1.8958% | 8.7% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10515 | 17.9% | 1.8812% | 8.6% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.11473 | 16.2% | 1.8591% | 8.5% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.13151 | -12.8% | -1.6782% | -7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: -8% of the gross P&L (38% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.64% against -1.75%).
- Against the market: long side -0.86% a year (Sharpe -0.16), short side -0.89% (Sharpe -0.16; positive = its names lagged the market); long share 49%. Raw: long 2.53%, short -4.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.45% | 0.16 | 0.06 |
| mid | 78% | -1.37% | -0.41 | 0.07 |
| high | 47% | -0.83% | -0.21 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.634% | 36.1% | 765 |
| BIIB@2004-01-02 | BIIB | -0.516% | 29.4% | 917 |
| VRX@2004-01-02 | BHC | -0.472% | 26.9% | 917 |
| VRTX@2004-01-02 | VRTX | 0.363% | -20.7% | 917 |
| PFE@2004-01-02 | PFE | 0.360% | -20.5% | 917 |
| ESPR@2013-06-26 | ESPR | 0.293% | -16.7% | 784 |
| REGN@2004-01-02 | REGN | -0.292% | 16.7% | 917 |
| LLY@2004-01-02 | LLY | -0.274% | 15.6% | 917 |
| AMGN@2004-01-02 | AMGN | -0.261% | 14.9% | 917 |
| APLS@2017-11-09 | APLS | 0.231% | -13.2% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | -16.5% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15089 | 17.1% | -2.5817% | 14.7% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | -14.6% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 13.8% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -12.0% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20428 | -9.9% | 2.0148% | -11.5% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21982 | 9.1% | -2.0073% | 11.5% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.24105 | -8.1% | 1.9455% | -11.1% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19798 | 9.7% | -1.9270% | 11.0% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.18327 | 10.1% | 1.8440% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | -0.47 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **74,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
