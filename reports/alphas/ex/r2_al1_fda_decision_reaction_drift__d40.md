# r2_al1_fda_decision_reaction_drift__d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x decayed over 40 sessions (variant c).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.12 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 28% / 369% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0670 / -1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.07 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.43 | -0.48 |
| residual Sharpe after momentum and reversal | 0.12 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.05 |
| rank IC x 100 | 0.38 | -0.45 |
| IC t-stat | 1.12 | -1.04 |
| P&L t-stat, gross, unsmoothed | -1.33 | -1.54 |
| Sharpe, gross, best-net half-life | 0.15 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.15 | **0.12** | 0.08 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.43 | -0.48 | 0.08 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.06 | 0.06 | -0.03 | -0.04 | 0.04 | -0.01 | 0.00 | 0.03 | -0.00 | -0.01 | 0.05 | -0.00 | 0.01 | 0.01 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.43 | -4.48% | 1.25% | 10.0% |
| 2 | -0.57 | -0.40 | -3.98% | 0.97% | 7.7% |
| 5 | -0.38 | -0.23 | -2.58% | 0.83% | 6.6% |
| 10 | -0.37 | -0.24 | -2.61% | 0.73% | 5.8% |
| 20 | -0.05 | 0.07 | -0.35% | 0.64% | 5.1% |
| 40 | 0.01 | 0.12 | 0.05% | 0.55% | 4.4% |
| 60 | 0.04 | 0.15 | 0.27% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.44 | 0.22 | 0.26 | 0.58 | 0.49 | 0.47 | 0.49 | 0.52 | 0.59 | 0.80 | 0.79 | 0.75 | 0.70 | 0.80 | 0.66 | 0.69 | 0.67 | 0.44 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 5.15 | 0.97 | 0.87 | 1.62 | 1.47 | 0.97 | 0.87 |
| 2013 | -0.64 | 0.06 | -0.02 | -0.18 | -0.41 | 0.06 | -0.02 |
| 2014 | -0.93 | -0.25 | -0.40 | -1.12 | -1.35 | -0.25 | -0.40 |
| 2015 | 1.07 | 0.37 | 0.24 | 0.45 | 0.22 | 0.37 | 0.24 |
| 2016 | 2.29 | 0.59 | 0.49 | 0.43 | 0.21 | 0.59 | 0.49 |
| 2017 | 0.75 | -0.61 | -0.75 | -0.85 | -1.06 | -0.61 | -0.75 |
| 2018 | 0.09 | -1.13 | -1.25 | -1.68 | -1.89 | -1.13 | -1.25 |
| 2019 | -0.75 | -1.17 | -1.27 | 0.66 | 0.39 | -1.17 | -1.27 |
| 2020 | -0.38 | 1.72 | 1.61 | -0.52 | -0.70 | 1.72 | 1.61 |
| 2021 | -0.29 | 0.58 | 0.47 | -2.06 | -2.28 | 0.58 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.15

- Top 1% of name-days: 156% of the gross P&L (28% of the absolute contributions); top 10 names: 369%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.39% against 1.04%).
- Against the market: long side 0.52% a year (Sharpe 0.06), short side 0.51% (Sharpe 0.07; positive = its names lagged the market); long share 50%. Raw: long 8.40%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.05% | 0.02 | 0.15 |
| mid | -140% | -1.45% | -0.32 | 0.22 |
| high | 235% | 2.44% | 0.43 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ONXX@2004-01-02 |  | 0.967% | 93.1% | 321 |
| LLY@2004-01-02 | LLY | 0.889% | 85.5% | 2517 |
| REGN@2004-01-02 | REGN | 0.848% | 81.6% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.787% | 75.7% | 2019 |
| VRTX@2004-01-02 | VRTX | 0.771% | 74.2% | 2517 |
| GILD@2004-01-02 | GILD | 0.622% | 59.9% | 2517 |
| EOLS@2018-02-08 | EOLS | -0.577% | -55.5% | 274 |
| VNDA@2006-04-12 | VNDA | 0.491% | 47.2% | 2098 |
| AVII@2004-01-02 | SRPT | -0.485% | -46.7% | 2279 |
| EGRX@2014-02-12 | EGRX | -0.476% | -45.8% | 1680 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.12718 | 51.3% | 6.5202% | 62.8% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08911 | 55.4% | 4.9328% | 47.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08811 | -44.4% | -3.9147% | -37.7% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05007 | 61.9% | 3.0999% | 29.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02549 | 98.0% | 2.4973% | 24.1% |  |
| 2019-01-07 | INSM@2004-01-02 | INSM | -0.05348 | 43.2% | -2.3120% | -22.3% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.04734 | -44.3% | 2.0970% | 20.2% |  |
| 2013-02-22 | ONXX@2004-01-02 | ONXX | 0.17163 | 12.0% | 2.0567% | 19.8% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.11079 | -17.4% | -1.9303% | -18.6% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.14177 | 13.4% | 1.9061% | 18.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 65% of the gross P&L (38% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -2.71% against -3.03%).
- Against the market: long side -0.77% a year (Sharpe -0.10), short side -2.27% (Sharpe -0.30; positive = its names lagged the market); long share 25%. Raw: long 5.77%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.16% | -0.04 | 0.12 |
| mid | 93% | -2.81% | -0.58 | 0.15 |
| high | 2% | -0.06% | -0.01 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.740% | 24.4% | 1520 |
| EGRX@2014-02-12 | EGRX | -0.579% | 19.1% | 1540 |
| AMGN@2004-01-02 | AMGN | -0.546% | 18.0% | 1944 |
| REGN@2004-01-02 | REGN | 0.531% | -17.5% | 1944 |
| VRX@2004-01-02 | BHC | -0.503% | 16.6% | 1944 |
| HRTX@2014-01-23 | HRTX | -0.418% | 13.8% | 1506 |
| ALXN@2004-01-02 |  | -0.378% | 12.5% | 1838 |
| CHRS@2014-11-06 | CHRS | 0.320% | -10.6% | 1381 |
| PFE@2004-01-02 | PFE | 0.293% | -9.7% | 1944 |
| EXEL@2004-01-02 | EXEL | 0.252% | -8.3% | 1502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.11321 | -23.4% | 2.6450% | -8.7% |  |
| 2016-01-28 | EGRX@2014-02-12 | EGRX | 0.19489 | 12.2% | 2.3862% | -7.9% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.12489 | -17.9% | -2.2326% | 7.4% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.15532 | 13.7% | 2.1254% | -7.0% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12160 | -17.2% | 2.0954% | -6.9% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.15469 | -12.8% | -1.9741% | 6.5% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.10011 | 19.6% | -1.9656% | 6.5% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.24313 | -8.1% | 1.9623% | -6.5% |  |
| 2016-02-08 | EGRX@2014-02-12 | EGRX | 0.19875 | -9.8% | -1.9418% | 6.4% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.14542 | -13.0% | 1.8937% | -6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.16 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **76,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
