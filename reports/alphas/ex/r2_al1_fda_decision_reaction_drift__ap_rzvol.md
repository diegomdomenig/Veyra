# r2_al1_fda_decision_reaction_drift__ap_rzvol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) * clip(avol, 0, 2) (the reaction weighted by the log abnormal dollar volume of k-1 or k), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.07 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 179% / 26% / -14% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0350 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.03 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.02 | -0.08 |
| residual Sharpe after momentum and reversal | 0.07 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.15 |
| rank IC x 100 | 0.34 | 0.21 |
| IC t-stat | 0.97 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.06 | -0.23 |
| Sharpe, gross, best-net half-life | 0.10 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.10 | **0.07** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.02 | -0.01 | 0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.05 | 0.04 | -0.00 | -0.03 | 0.03 | -0.02 | -0.00 | 0.04 | -0.01 | 0.01 | 0.02 | 0.02 | -0.00 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.02 | -2.18% | 2.13% | 16.9% |
| 2 | -0.25 | 0.01 | -1.67% | 1.51% | 12.0% |
| 5 | -0.30 | -0.09 | -2.02% | 1.22% | 9.7% |
| 10 | -0.26 | -0.07 | -1.71% | 1.01% | 8.0% |
| 20 | -0.18 | -0.03 | -1.15% | 0.74% | 5.9% |
| 40 | -0.03 | 0.10 | -0.21% | 0.60% | 4.8% |
| 60 | -0.08 | 0.06 | -0.47% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.70 | 0.40 | 0.54 | 0.78 | 1.08 | 0.91 | 0.81 | 1.05 | 1.02 | 1.07 | 0.90 | 0.88 | 1.15 | 1.25 | 1.01 | 1.15 | 1.32 | 1.17 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.03 | 0.66 | 0.55 | 0.12 | -0.12 | 0.66 | 0.55 |
| 2013 | -0.11 | 1.37 | 1.22 | 1.08 | 0.56 | 1.37 | 1.22 |
| 2014 | 0.09 | -0.57 | -0.70 | -1.84 | -2.19 | -0.57 | -0.70 |
| 2015 | 1.05 | 0.69 | 0.52 | -0.35 | -0.72 | 0.69 | 0.52 |
| 2016 | 2.37 | 0.69 | 0.56 | 1.06 | 0.67 | 0.69 | 0.56 |
| 2017 | 0.16 | -0.96 | -1.14 | 0.08 | -0.35 | -0.96 | -1.14 |
| 2018 | 0.44 | -1.52 | -1.66 | 0.19 | -0.15 | -1.52 | -1.66 |
| 2019 | -0.83 | -0.31 | -0.46 | 1.32 | 1.04 | -0.31 | -0.46 |
| 2020 | -0.05 | 1.04 | 0.91 | -0.46 | -0.82 | 1.04 | 0.91 |
| 2021 | -0.72 | -0.49 | -0.63 | -1.12 | -1.52 | -0.49 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.10

- Top 1% of name-days: 179% of the gross P&L (26% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.10% against 0.64%).
- Against the market: long side 0.77% a year (Sharpe 0.10), short side -0.18% (Sharpe -0.02; positive = its names lagged the market); long share 131%. Raw: long 8.65%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.22% | 0.07 | 0.14 |
| mid | -281% | -1.80% | -0.51 | 0.18 |
| high | 347% | 2.22% | 0.44 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.657% | 102.6% | 994 |
| ANAC@2010-11-24 |  | -0.636% | -99.3% | 501 |
| JNJ@2004-01-02 | JNJ | -0.612% | -95.6% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.540% | 84.3% | 1638 |
| BMY@2004-01-02 | BMY | 0.527% | 82.2% | 2517 |
| PFE@2004-01-02 | PFE | -0.500% | -78.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.494% | -77.2% | 2328 |
| ABBVw@2012-12-10 | ABBV | 0.468% | 73.0% | 2035 |
| EGRX@2014-02-12 | EGRX | -0.461% | -72.0% | 1661 |
| ONXX@2004-01-02 |  | 0.421% | 65.7% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08365 | 55.4% | 4.6306% | 72.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.06826 | 56.9% | 3.8869% | 60.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01542 | 199.7% | -3.0802% | -48.1% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.06486 | -44.2% | 2.8695% | 44.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07309 | -34.0% | 2.4837% | 38.8% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.17155 | -12.4% | -2.1342% | -33.4% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.13724 | -11.0% | 1.5131% | 23.7% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02442 | 61.9% | 1.5118% | 23.6% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.02823 | 51.3% | 1.4471% | 22.6% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.07224 | -19.0% | -1.3700% | -21.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 207% of the gross P&L (37% of the absolute contributions); top 10 names: -613%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.13%).
- Against the market: long side -1.26% a year (Sharpe -0.17), short side 1.35% (Sharpe 0.20; positive = its names lagged the market); long share -1417%. Raw: long 3.43%, short -3.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 396% | 0.53% | 0.16 | 0.10 |
| mid | -433% | -0.58% | -0.16 | 0.11 |
| high | 137% | 0.18% | 0.03 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 1.344% | 1011.4% | 788 |
| GILD@2004-01-02 | GILD | -0.794% | -597.4% | 1794 |
| BIIB@2004-01-02 | BIIB | -0.652% | -490.8% | 1794 |
| VRX@2004-01-02 | BHC | -0.646% | -485.9% | 1794 |
| VRTX@2004-01-02 | VRTX | 0.618% | 465.1% | 1794 |
| JNJ@2004-01-02 | JNJ | -0.614% | -462.2% | 1794 |
| AMGN@2004-01-02 | AMGN | -0.603% | -454.0% | 1794 |
| PFE@2004-01-02 | PFE | 0.509% | 383.3% | 1794 |
| MRK@2004-01-02 | MRK | 0.480% | 361.4% | 1794 |
| PRTK@2014-10-31 | PRTK | -0.457% | -343.5% | 429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.12197 | 56.9% | 6.9456% | 523.2% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.15405 | -20.7% | -3.1880% | -240.1% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.14030 | 15.4% | 2.1659% | 163.1% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.07617 | 25.4% | 1.9318% | 145.5% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19347 | 9.7% | -1.8831% | -141.8% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.15031 | -12.4% | -1.8699% | -140.8% |  |
| 2015-12-15 | EGRX@2014-02-12 | EGRX | 0.20486 | 9.0% | 1.8433% | 138.8% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.11284 | 16.2% | -1.8312% | -137.9% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08893 | -20.3% | 1.8035% | 135.8% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.09541 | -18.5% | 1.7669% | 133.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.07 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **18,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
