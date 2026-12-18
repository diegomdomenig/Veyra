# r2_al1_fda_decision_reaction_drift__ap_avol_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, volume-confirmed reactions (2x), x = clip(RZ, +-4), decayed over 20, scored on every session with a live event (no 3-live-names rule).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.01 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.04 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 357% / 29% / 662% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 4.4% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.18 |
| residual Sharpe after momentum and reversal | -0.01 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | -0.23 |
| rank IC x 100 | 0.32 | 0.89 |
| IC t-stat | 0.71 | 1.86 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.54 |
| Sharpe, gross, best-net half-life | 0.03 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.03 | **-0.01** | 0.09 | 0.06 | 0.00 |
| unsmoothed (h0) | -0.31 | -0.38 | 0.08 | 0.19 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.07 | 0.05 | -0.00 | -0.05 | 0.04 | -0.02 | 0.04 | 0.03 | -0.04 | -0.01 | 0.05 | -0.00 | -0.01 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | -0.31 | -4.53% | 1.34% | 10.6% |
| 2 | -0.34 | -0.23 | -3.64% | 1.09% | 8.6% |
| 5 | -0.36 | -0.25 | -3.63% | 0.93% | 7.4% |
| 10 | -0.50 | -0.40 | -4.93% | 0.83% | 6.6% |
| 20 | -0.36 | -0.26 | -3.51% | 0.72% | 5.7% |
| 40 | -0.26 | -0.17 | -2.48% | 0.63% | 5.0% |
| 60 | -0.07 | 0.03 | -0.56% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.38 | 0.44 | 0.44 | 0.20 | 0.22 | 0.38 | 0.26 | 0.25 | 0.27 | 0.36 | 0.21 | 0.07 | 0.55 | 0.52 | 0.59 | 0.63 | 0.58 | 0.53 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.29 | 0.84 | 0.74 | -0.09 | -0.24 | 0.84 | 0.74 |
| 2013 | -1.23 | -0.15 | -0.25 | -0.11 | -0.22 | -0.15 | -0.25 |
| 2014 | 0.24 | -1.09 | -1.19 | -1.56 | -1.75 | -1.09 | -1.19 |
| 2015 | 0.42 | 1.48 | 1.35 | 0.02 | -0.17 | 1.48 | 1.35 |
| 2016 | 6.11 | -0.67 | -0.75 | 1.68 | 1.57 | -0.67 | -0.75 |
| 2017 | -0.28 | 0.49 | 0.37 | -0.60 | -0.74 | 0.49 | 0.37 |
| 2018 | -1.12 | -0.89 | -1.00 | -0.89 | -1.08 | -0.89 | -1.00 |
| 2019 | -0.17 | -0.67 | -0.77 | -0.63 | -0.80 | -0.67 | -0.77 |
| 2020 | 1.31 | 1.80 | 1.71 | -0.12 | -0.27 | 1.80 | 1.71 |
| 2021 | -1.84 | -0.66 | -0.76 | -0.54 | -0.68 | -0.66 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.03

- Top 1% of name-days: 357% of the gross P&L (29% of the absolute contributions); top 10 names: 662%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.35% against 0.25%).
- Against the market: long side 0.13% a year (Sharpe 0.01), short side 0.10% (Sharpe 0.01; positive = its names lagged the market); long share 58%. Raw: long 8.02%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 328% | 0.81% | 0.19 | 0.20 |
| mid | -1113% | -2.74% | -0.48 | 0.25 |
| high | 884% | 2.18% | 0.40 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | -1.256% | -509.5% | 501 |
| VRTX@2004-01-02 | VRTX | 0.667% | 270.6% | 2517 |
| EGRX@2014-02-12 | EGRX | -0.662% | -268.5% | 1661 |
| ONXX@2004-01-02 |  | 0.643% | 260.8% | 322 |
| EXEL@2004-01-02 | EXEL | 0.637% | 258.4% | 1659 |
| BIIB@2004-01-02 | BIIB | 0.585% | 237.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.566% | -229.5% | 2328 |
| DYAX@2004-01-02 |  | 0.550% | 223.2% | 544 |
| SGEN@2004-01-02 | SGEN | 0.520% | 211.0% | 2517 |
| IMMU@2004-01-02 |  | 0.514% | 208.5% | 451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07606 | 55.4% | 4.2105% | 171.0% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.07200 | 51.3% | 3.6914% | 149.9% |  |
| 2014-05-27 | DYAX@2004-01-02 | DYAX | 0.11610 | 27.4% | 3.1840% | 129.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03164 | 98.0% | 3.1000% | 125.9% |  |
| 2020-03-17 | BPMC@2015-04-30 | BPMC | 0.15413 | 20.1% | 3.0948% | 125.7% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.16318 | -19.0% | -3.0945% | -125.7% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.24629 | -12.4% | -3.0639% | -124.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01381 | 199.7% | -2.7580% | -112.0% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.08108 | -34.0% | 2.7552% | 111.9% |  |
| 2019-03-25 | EOLS@2018-02-08 | EOLS | 0.22244 | -12.0% | -2.6589% | -108.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 111% of the gross P&L (44% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -2.92% against -3.04%).
- Against the market: long side -4.55% a year (Sharpe -0.46), short side 1.51% (Sharpe 0.18; positive = its names lagged the market); long share 150%. Raw: long -1.01%, short -2.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.10% | -0.02 | 0.13 |
| mid | 59% | -1.78% | -0.29 | 0.13 |
| high | 38% | -1.16% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -1.500% | 49.3% | 1497 |
| PRTK@2014-10-31 | PRTK | -1.025% | 33.7% | 434 |
| BPMC@2015-04-30 | BPMC | -0.975% | 32.0% | 378 |
| VRTX@2004-01-02 | VRTX | 0.937% | -30.8% | 1497 |
| ESPR@2013-06-26 | ESPR | 0.917% | -30.2% | 1150 |
| LJPC@2004-01-02 | LJPC | 0.745% | -24.5% | 462 |
| VNDA@2006-04-12 | VNDA | -0.670% | 22.0% | 1340 |
| GILD@2004-01-02 | GILD | -0.652% | 21.4% | 1497 |
| AVII@2004-01-02 | SRPT | -0.642% | 21.1% | 1431 |
| VVUS@2004-01-02 | VVUS | -0.582% | 19.1% | 268 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-28 | VRX@2004-01-02 | VRX | 0.44116 | -13.9% | -6.1514% | 20.2% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.45322 | -12.4% | -5.6383% | 18.6% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.43952 | 11.9% | 5.2170% | -17.2% |  |
| 2018-01-25 | LJPC@2004-01-02 | LJPC | 0.40664 | 12.1% | 4.9185% | -16.2% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.22989 | -20.3% | 4.6673% | -15.4% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.44839 | -9.4% | -4.2317% | 13.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.22616 | -18.5% | 4.1881% | -13.8% |  |
| 2017-03-14 | VRX@2004-01-02 | VRX | 0.40656 | -10.1% | -4.0958% | 13.5% |  |
| 2017-12-05 | HRTX@2014-01-23 | HRTX | -0.41515 | -9.6% | 3.9942% | -13.1% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.39129 | 9.9% | -3.8884% | 12.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.71 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **18,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
