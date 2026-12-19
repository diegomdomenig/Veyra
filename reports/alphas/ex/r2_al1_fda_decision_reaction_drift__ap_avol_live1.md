# r2_al1_fda_decision_reaction_drift__ap_avol_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20, scored on every session with a live event (no 3-live-names rule).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.09 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.10 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 29% / -389% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 4.5% |
| cost-model cost a year | 3.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.19 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.34 | -0.19 |
| residual Sharpe after momentum and reversal | -0.09 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.18 |
| rank IC x 100 | 0.26 | 0.87 |
| IC t-stat | 0.60 | 1.82 |
| P&L t-stat, gross, unsmoothed | -1.01 | -0.56 |
| Sharpe, gross, best-net half-life | -0.05 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **-0.09** | 0.08 | 0.06 | 0.00 |
| unsmoothed (h0) | -0.34 | -0.41 | 0.07 | 0.20 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.08 | 0.06 | -0.01 | -0.05 | 0.04 | -0.03 | 0.04 | 0.03 | -0.04 | -0.01 | 0.06 | -0.00 | -0.01 | 0.02 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | -0.34 | -4.91% | 1.37% | 10.8% |
| 2 | -0.38 | -0.26 | -4.02% | 1.11% | 8.8% |
| 5 | -0.49 | -0.38 | -4.86% | 0.94% | 7.4% |
| 10 | -0.61 | -0.50 | -5.97% | 0.84% | 6.6% |
| 20 | -0.44 | -0.34 | -4.32% | 0.73% | 5.8% |
| 40 | -0.33 | -0.24 | -3.17% | 0.63% | 5.0% |
| 60 | -0.14 | -0.05 | -1.19% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.33 | 0.35 | 0.35 | 0.12 | 0.15 | 0.33 | 0.22 | 0.24 | 0.30 | 0.35 | 0.18 | 0.06 | 0.55 | 0.48 | 0.55 | 0.54 | 0.50 | 0.45 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.35 | 0.84 | 0.74 | -0.09 | -0.24 | 0.84 | 0.74 |
| 2013 | -1.26 | -0.15 | -0.25 | -0.10 | -0.22 | -0.15 | -0.25 |
| 2014 | -0.11 | -1.36 | -1.46 | -2.02 | -2.21 | -1.36 | -1.46 |
| 2015 | 0.16 | 1.26 | 1.12 | 0.16 | -0.02 | 1.26 | 1.12 |
| 2016 | 6.11 | -0.81 | -0.89 | 1.68 | 1.57 | -0.81 | -0.89 |
| 2017 | -0.28 | 0.45 | 0.33 | -0.60 | -0.74 | 0.45 | 0.33 |
| 2018 | -1.12 | -0.89 | -1.00 | -0.89 | -1.08 | -0.89 | -1.00 |
| 2019 | -0.17 | -0.67 | -0.77 | -0.63 | -0.80 | -0.67 | -0.77 |
| 2020 | 1.31 | 1.80 | 1.71 | -0.12 | -0.27 | 1.80 | 1.71 |
| 2021 | -1.72 | -0.73 | -0.83 | -0.61 | -0.76 | -0.73 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: -17% of the gross P&L (29% of the absolute contributions); top 10 names: -389%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.76% against -0.38%).
- Against the market: long side -0.30% a year (Sharpe -0.03), short side -0.09% (Sharpe -0.01; positive = its names lagged the market); long share 76%. Raw: long 7.59%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 0.57% | 0.13 | 0.20 |
| mid | 784% | -2.98% | -0.51 | 0.25 |
| high | -534% | 2.03% | 0.37 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.248% | 328.6% | 501 |
| EGRX@2014-02-12 | EGRX | -0.731% | 192.5% | 1661 |
| VRTX@2004-01-02 | VRTX | 0.662% | -174.4% | 2517 |
| ONXX@2004-01-02 |  | 0.643% | -169.3% | 322 |
| EXEL@2004-01-02 | EXEL | 0.605% | -159.4% | 1659 |
| AVII@2004-01-02 | SRPT | -0.585% | 154.0% | 2328 |
| BIIB@2004-01-02 | BIIB | 0.568% | -149.7% | 2517 |
| DYAX@2004-01-02 |  | 0.525% | -138.3% | 544 |
| SGEN@2004-01-02 | SGEN | 0.522% | -137.3% | 2517 |
| IMMU@2004-01-02 |  | 0.514% | -135.4% | 451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07605 | 55.4% | 4.2100% | -111.0% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.07201 | 51.3% | 3.6916% | -97.3% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.17525 | -19.0% | -3.3234% | 87.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03164 | 98.0% | 3.1001% | -81.7% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.15413 | 20.1% | 3.0947% | -81.6% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.24629 | -12.4% | -3.0639% | 80.8% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.11108 | 27.4% | 3.0464% | -80.3% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.08174 | -34.0% | 2.7774% | -73.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01381 | 199.7% | -2.7578% | 72.7% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.22244 | -12.0% | -2.6589% | 70.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 107% of the gross P&L (45% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -3.17% against -3.40%).
- Against the market: long side -4.35% a year (Sharpe -0.44), short side 0.97% (Sharpe 0.11; positive = its names lagged the market); long share 129%. Raw: long -0.74%, short -2.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.03% | -0.01 | 0.13 |
| mid | 62% | -2.09% | -0.33 | 0.14 |
| high | 37% | -1.27% | -0.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -1.502% | 44.2% | 1528 |
| PRTK@2014-10-31 | PRTK | -1.025% | 30.2% | 434 |
| BPMC@2015-04-30 | BPMC | -0.974% | 28.7% | 379 |
| VRTX@2004-01-02 | VRTX | 0.940% | -27.7% | 1528 |
| ESPR@2013-06-26 | ESPR | 0.918% | -27.0% | 1171 |
| LJPC@2004-01-02 | LJPC | 0.745% | -22.0% | 462 |
| AVII@2004-01-02 | SRPT | -0.697% | 20.5% | 1462 |
| VNDA@2006-04-12 | VNDA | -0.675% | 19.9% | 1371 |
| GILD@2004-01-02 | GILD | -0.649% | 19.1% | 1528 |
| DYAX@2004-01-02 | DYAX | -0.633% | 18.6% | 362 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-28 | VRX@2004-01-02 | VRX | 0.44116 | -13.9% | -6.1514% | 18.1% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.45322 | -12.4% | -5.6383% | 16.6% |  |
| 2018-01-25 | LJPC@2004-01-02 | LJPC | 0.40664 | 12.1% | 4.9185% | -14.5% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.22989 | -20.3% | 4.6673% | -13.8% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.44839 | -9.4% | -4.2317% | 12.5% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.22616 | -18.5% | 4.1881% | -12.3% |  |
| 2017-03-14 | VRX@2004-01-02 | VRX | 0.40656 | -10.1% | -4.0958% | 12.1% |  |
| 2017-12-05 | HRTX@2014-01-23 | HRTX | -0.41515 | -9.6% | 3.9942% | -11.8% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.39129 | 9.9% | -3.8884% | 11.5% |  |
| 2021-01-27 | AUPH@2014-09-02 | AUPH | 0.43263 | -8.9% | -3.8548% | 11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.79 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **75,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
