# r2_al1_fda_decision_reaction_drift__ap

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only (variant d), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.32** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.31 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 30% / 156% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 1.68% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.21 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.26 | -0.20 |
| residual Sharpe after momentum and reversal | 0.29 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.20 |
| rank IC x 100 | 0.11 | -1.09 |
| IC t-stat | 0.20 | -1.67 |
| P&L t-stat, gross, unsmoothed | -0.79 | -0.64 |
| Sharpe, gross, best-net half-life | 0.32 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.32 | **0.29** | 0.09 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.26 | -0.29 | 0.05 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.08 | 0.04 | -0.01 | -0.06 | 0.05 | -0.00 | 0.01 | 0.03 | -0.00 | -0.02 | 0.04 | 0.01 | -0.01 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.26 | -2.50% | 1.13% | 9.0% |
| 2 | -0.52 | -0.33 | -2.89% | 0.93% | 7.4% |
| 5 | -0.56 | -0.40 | -3.35% | 0.80% | 6.4% |
| 10 | -0.30 | -0.16 | -1.84% | 0.70% | 5.6% |
| 20 | 0.16 | 0.28 | 1.02% | 0.59% | 4.7% |
| 40 | 0.21 | 0.32 | 1.40% | 0.53% | 4.2% |
| 60 | 0.08 | 0.19 | 0.53% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.41 | 0.28 | -0.12 | 0.38 | 0.64 | 0.57 | 0.54 | 0.21 | 0.21 | 0.42 | 0.34 | 0.78 | 0.74 | 1.27 | 1.06 | 0.93 | 1.44 | 1.37 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.93 | 1.12 | 1.01 | 1.34 | 1.16 | 1.12 | 1.01 |
| 2013 | -1.37 | -0.88 | -1.01 | 0.11 | -0.14 | -0.88 | -1.01 |
| 2014 | -3.84 | -0.89 | -1.01 | -0.40 | -0.66 | -0.89 | -1.01 |
| 2015 | 0.40 | 0.66 | 0.54 | 0.32 | -0.02 | 0.66 | 0.54 |
| 2016 | 3.52 | 1.51 | 1.40 | 2.32 | 2.13 | 1.51 | 1.40 |
| 2017 | 0.11 | 0.13 | -0.00 | -1.01 | -1.29 | 0.13 | -0.00 |
| 2018 | 0.79 | -1.43 | -1.56 | -0.68 | -0.97 | -1.43 | -1.56 |
| 2019 | 0.65 | 0.18 | 0.07 | 1.04 | 0.67 | 0.18 | 0.07 |
| 2020 | -0.58 | 1.28 | 1.18 | -0.83 | -1.03 | 1.28 | 1.18 |
| 2021 | -0.48 | 0.31 | 0.20 | -1.32 | -1.60 | 0.31 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.32

- Top 1% of name-days: 76% of the gross P&L (30% of the absolute contributions); top 10 names: 156%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.96% against 2.15%).
- Against the market: long side 0.46% a year (Sharpe 0.06), short side 1.68% (Sharpe 0.22; positive = its names lagged the market); long share 22%. Raw: long 7.27%, short -5.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.93% | 0.30 | 0.13 |
| mid | 14% | 0.29% | 0.07 | 0.17 |
| high | 43% | 0.93% | 0.18 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.729% | 33.9% | 2255 |
| EOLS@2018-02-08 | EOLS | -0.680% | -31.6% | 274 |
| ABBVw@2012-12-10 | ABBV | 0.633% | 29.4% | 1923 |
| BMRN@2004-01-02 | BMRN | -0.629% | -29.2% | 2255 |
| VRTX@2004-01-02 | VRTX | 0.616% | 28.6% | 2255 |
| KERX@2004-01-02 | KERX | 0.601% | 27.9% | 789 |
| SGEN@2004-01-02 | SGEN | 0.580% | 27.0% | 2255 |
| EXEL@2004-01-02 | EXEL | 0.559% | 26.0% | 1604 |
| LLY@2004-01-02 | LLY | 0.500% | 23.2% | 2255 |
| VNDA@2006-04-12 | VNDA | 0.450% | 20.9% | 1923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07761 | 55.4% | 4.2967% | 20.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08246 | -44.4% | -3.6638% | -17.1% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.19030 | -12.0% | -2.2747% | -10.6% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.18668 | 11.4% | 2.1290% | 9.9% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.12051 | -17.4% | -2.0997% | -9.8% |  |
| 2019-06-25 | ABBVw@2012-12-10 | ABBV | -0.12018 | -16.3% | 1.9532% | 9.1% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.11611 | 16.2% | 1.8815% | 8.8% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04245 | -44.3% | 1.8805% | 8.8% |  |
| 2016-08-04 | EXEL@2004-01-02 | EXEL | 0.10213 | 17.9% | 1.8273% | 8.5% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.14610 | -11.0% | 1.6108% | 7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: -33% of the gross P&L (38% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.20% against -1.28%).
- Against the market: long side -0.63% a year (Sharpe -0.12), short side -0.64% (Sharpe -0.12; positive = its names lagged the market); long share 50%. Raw: long 2.37%, short -3.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | 0.33% | 0.12 | 0.06 |
| mid | 81% | -1.03% | -0.32 | 0.06 |
| high | 45% | -0.57% | -0.15 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.632% | 49.4% | 738 |
| BIIB@2004-01-02 | BIIB | -0.502% | 39.3% | 880 |
| VRX@2004-01-02 | BHC | -0.463% | 36.2% | 880 |
| VRTX@2004-01-02 | VRTX | 0.416% | -32.5% | 880 |
| PFE@2004-01-02 | PFE | 0.371% | -29.0% | 880 |
| ESPR@2013-06-26 | ESPR | 0.293% | -22.9% | 757 |
| REGN@2004-01-02 | REGN | -0.288% | 22.5% | 880 |
| AMGN@2004-01-02 | AMGN | -0.276% | 21.6% | 880 |
| LLY@2004-01-02 | LLY | -0.276% | 21.6% | 880 |
| APLS@2017-11-09 | APLS | 0.235% | -18.4% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.22167 | -13.0% | 2.8867% | -22.6% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.15089 | 17.1% | -2.5817% | 20.2% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.17877 | 14.3% | 2.5583% | -20.0% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 19.0% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -16.5% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20428 | -9.9% | 2.0148% | -15.8% |  |
| 2020-02-14 | EPZM@2013-05-31 | EPZM | -0.21982 | 9.1% | -2.0073% | 15.7% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.24105 | -8.1% | 1.9455% | -15.2% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.16246 | 11.9% | 1.9283% | -15.1% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19798 | 9.7% | -1.9270% | 15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.99 | -0.51 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **17,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
