# r2_al1_fda_decision_reaction_drift__ap_late

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the catalogue's x decayed over 20 from 21 sessions after the reaction (rows k+21 .. k+40: does the drift come late, or reverse?).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.46** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.45 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.47 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 29% / 135% |
| rank IC (1 session ahead), mean | 0.0106 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 2.46% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 2.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.36 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.19 | -0.44 |
| residual Sharpe after momentum and reversal | 0.45 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.37 |
| rank IC x 100 | 1.06 | 0.62 |
| IC t-stat | 2.17 | 0.97 |
| P&L t-stat, gross, unsmoothed | -0.57 | -1.35 |
| Sharpe, gross, best-net half-life | 0.46 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.46 | **0.45** | 0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.19 | -0.28 | 0.01 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.08 | 0.07 | -0.03 | -0.04 | 0.01 | -0.00 | 0.01 | 0.05 | -0.01 | -0.01 | 0.07 | 0.02 | -0.01 | 0.02 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.19 | -2.26% | 1.15% | 9.1% |
| 2 | -0.37 | -0.19 | -2.19% | 0.96% | 7.6% |
| 5 | -0.34 | -0.18 | -2.12% | 0.84% | 6.6% |
| 10 | -0.09 | 0.05 | -0.58% | 0.73% | 5.8% |
| 20 | 0.22 | 0.34 | 1.57% | 0.62% | 5.0% |
| 40 | 0.35 | 0.46 | 2.46% | 0.52% | 4.2% |
| 60 | 0.26 | 0.37 | 1.80% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.06 | 0.56 | 0.60 | 0.65 | 0.83 | 0.59 | 0.36 | 0.01 | -0.02 | -0.42 | -0.06 | 0.43 | 0.25 | -0.12 | 0.47 | -0.10 | 0.37 | 0.14 | 0.21 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 6.41 | 0.52 | 0.41 | 1.23 | 1.07 | 0.52 | 0.41 |
| 2013 | -0.53 | -0.69 | -0.84 | -0.86 | -1.19 | -0.69 | -0.84 |
| 2014 | 2.12 | 0.19 | 0.07 | -0.80 | -1.12 | 0.19 | 0.07 |
| 2015 | 1.71 | 0.51 | 0.40 | 0.48 | 0.11 | 0.51 | 0.40 |
| 2016 | 0.76 | 1.11 | 1.00 | -1.57 | -1.85 | 1.11 | 1.00 |
| 2017 | 3.77 | 0.14 | -0.02 | -1.44 | -1.67 | 0.14 | -0.02 |
| 2018 | -1.87 | -1.19 | -1.32 | -1.87 | -2.14 | -1.19 | -1.32 |
| 2019 | -0.48 | 0.43 | 0.35 | 0.63 | 0.24 | 0.43 | 0.35 |
| 2020 | 1.18 | 1.63 | 1.51 | 0.74 | 0.55 | 1.63 | 1.51 |
| 2021 | 1.98 | 1.02 | 0.91 | 0.54 | 0.25 | 1.02 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.46

- Top 1% of name-days: 85% of the gross P&L (29% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 3.17% against 3.21%).
- Against the market: long side 0.94% a year (Sharpe 0.11), short side 2.27% (Sharpe 0.30; positive = its names lagged the market); long share 29%. Raw: long 7.53%, short -4.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.09% | 0.03 | 0.14 |
| mid | 41% | 1.31% | 0.26 | 0.19 |
| high | 56% | 1.81% | 0.37 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 0.844% | 26.3% | 1570 |
| REGN@2004-01-02 | REGN | 0.814% | 25.3% | 2342 |
| KERX@2004-01-02 | KERX | 0.801% | 24.9% | 865 |
| KPTI@2013-11-06 | KPTI | 0.750% | 23.4% | 1699 |
| LLY@2004-01-02 | LLY | 0.716% | 22.3% | 2342 |
| EOLS@2018-02-08 | EOLS | -0.692% | -21.5% | 271 |
| ABBVw@2012-12-10 | ABBV | 0.585% | 18.2% | 1999 |
| BMRN@2004-01-02 | BMRN | -0.575% | -17.9% | 2342 |
| RDUS@2014-06-06 | RDUS | 0.565% | 17.6% | 1660 |
| SGEN@2004-01-02 | SGEN | 0.527% | 16.4% | 2342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07775 | 55.4% | 4.3045% | 13.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.08318 | -44.4% | -3.6955% | -11.5% |  |
| 2019-05-16 | EOLS@2018-02-08 | EOLS | 0.19485 | -17.4% | -3.3947% | -10.6% |  |
| 2019-06-05 | EOLS@2018-02-08 | EOLS | 0.18390 | 16.2% | 2.9801% | 9.3% |  |
| 2019-06-07 | EOLS@2018-02-08 | EOLS | 0.17932 | -13.8% | -2.4748% | -7.7% |  |
| 2019-05-17 | EOLS@2018-02-08 | EOLS | 0.19424 | -12.5% | -2.4188% | -7.5% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.19647 | -12.0% | -2.3484% | -7.3% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05206 | -44.3% | 2.3060% | 7.2% |  |
| 2019-03-19 | EOLS@2018-02-08 | EOLS | 0.19672 | 11.4% | 2.2435% | 7.0% |  |
| 2016-06-10 | EGRX@2014-02-12 | EGRX | 0.07991 | 27.8% | 2.2217% | 6.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 154% of the gross P&L (40% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.92% against -1.01%).
- Against the market: long side 0.60% a year (Sharpe 0.11), short side -1.63% (Sharpe -0.28; positive = its names lagged the market); long share -59%. Raw: long 3.22%, short -4.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | 0.22% | 0.08 | 0.06 |
| mid | 137% | -1.39% | -0.37 | 0.07 |
| high | -15% | 0.15% | 0.04 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGEN@2004-01-02 | SGEN | 0.616% | -60.8% | 919 |
| PFE@2004-01-02 | PFE | 0.555% | -54.8% | 919 |
| RDUS@2014-06-06 | RDUS | -0.494% | 48.8% | 766 |
| LLY@2004-01-02 | LLY | 0.482% | -47.6% | 919 |
| PCRX@2011-02-03 | PCRX | -0.442% | 43.6% | 886 |
| UTHR@2004-01-02 | UTHR | -0.419% | 41.4% | 919 |
| SUPN@2012-05-01 | SUPN | -0.401% | 39.6% | 756 |
| EPZM@2013-05-31 | EPZM | 0.353% | -34.9% | 794 |
| MRK@2004-01-02 | MRK | 0.344% | -34.0% | 919 |
| AMGN@2004-01-02 | AMGN | -0.337% | 33.3% | 919 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.24588 | 20.6% | -5.0569% | 50.0% |  |
| 2020-03-13 | BIIB@2004-01-02 | BIIB | 0.23846 | 13.5% | 3.2220% | -31.9% |  |
| 2020-03-12 | EPZM@2013-05-31 | EPZM | -0.23176 | -13.3% | 3.0759% | -30.4% |  |
| 2020-03-18 | EPZM@2013-05-31 | EPZM | -0.24518 | -12.2% | 3.0031% | -29.7% |  |
| 2020-03-16 | EPZM@2013-05-31 | EPZM | -0.23616 | -11.8% | 2.7940% | -27.6% |  |
| 2017-11-08 | PCRX@2011-02-03 | PCRX | -0.14384 | 17.0% | -2.4418% | 24.1% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.12192 | 19.6% | -2.3938% | 23.7% |  |
| 2020-03-11 | EPZM@2013-05-31 | EPZM | -0.22357 | -10.1% | 2.2542% | -22.3% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.12489 | -17.9% | -2.2326% | 22.1% |  |
| 2018-02-12 | LJPC@2004-01-02 | LJPC | 0.16119 | -13.1% | -2.1096% | 20.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 1.05 | 0.75 |

## Trials

Trials in this window, every evaluation counted: **75,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
