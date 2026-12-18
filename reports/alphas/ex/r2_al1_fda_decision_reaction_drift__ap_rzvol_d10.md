# r2_al1_fda_decision_reaction_drift__ap_rzvol_d10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) * clip(avol, 0, 2), decayed over 10.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.14 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 161% / 25% / 43% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 1.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.1255 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.08 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.10 | -0.36 |
| residual Sharpe after momentum and reversal | 0.14 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.08 |
| rank IC x 100 | 0.86 | -0.71 |
| IC t-stat | 1.51 | -0.98 |
| P&L t-stat, gross, unsmoothed | -0.30 | -1.07 |
| Sharpe, gross, best-net half-life | 0.17 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.00 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.17 | **0.14** | 0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.11 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.03 | 0.03 | 0.01 | -0.03 | 0.00 | -0.03 | 0.01 | 0.03 | -0.00 | 0.00 | 0.01 | 0.00 | 0.01 | 0.01 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.10 | -2.30% | 1.73% | 13.7% |
| 2 | -0.21 | 0.03 | -1.23% | 1.32% | 10.5% |
| 5 | -0.11 | 0.10 | -0.68% | 1.14% | 9.0% |
| 10 | -0.19 | -0.00 | -1.14% | 0.93% | 7.4% |
| 20 | -0.27 | -0.12 | -1.74% | 0.75% | 5.9% |
| 40 | 0.04 | 0.17 | 0.22% | 0.57% | 4.5% |
| 60 | -0.00 | 0.13 | -0.03% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.79 | 0.23 | -0.25 | 0.12 | 0.77 | 0.65 | 0.69 | 0.51 | 1.05 | 0.68 | 0.42 | 0.78 | 0.49 | 0.21 | 0.44 | 0.55 | 0.57 | 0.47 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.93 | 0.84 | 0.73 | 0.34 | 0.03 | 0.84 | 0.73 |
| 2013 | 1.27 | 0.79 | 0.67 | 0.58 | 0.23 | 0.79 | 0.67 |
| 2014 | 2.33 | -0.82 | -0.97 | -0.15 | -0.59 | -0.82 | -0.97 |
| 2015 | 0.46 | 0.78 | 0.62 | 0.81 | 0.31 | 0.78 | 0.62 |
| 2016 | 2.92 | 1.50 | 1.37 | -0.34 | -0.68 | 1.50 | 1.37 |
| 2017 | 0.15 | -0.70 | -0.88 | -0.83 | -1.25 | -0.70 | -0.88 |
| 2018 | 0.88 | -1.70 | -1.84 | -2.02 | -2.37 | -1.70 | -1.84 |
| 2019 | -1.39 | -0.16 | -0.30 | 1.01 | 0.71 | -0.16 | -0.30 |
| 2020 | 1.71 | 1.22 | 1.10 | 0.24 | -0.18 | 1.22 | 1.10 |
| 2021 | -0.25 | -0.58 | -0.72 | 0.33 | -0.05 | -0.58 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.17

- Top 1% of name-days: 161% of the gross P&L (25% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.39% against 1.03%).
- Against the market: long side 1.08% a year (Sharpe 0.14), short side -0.10% (Sharpe -0.01; positive = its names lagged the market); long share 110%. Raw: long 8.42%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.48% | 0.15 | 0.15 |
| mid | -109% | -1.12% | -0.34 | 0.18 |
| high | 163% | 1.67% | 0.34 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 0.775% | 75.3% | 1638 |
| ARRY@2004-01-02 |  | 0.619% | 60.1% | 942 |
| ANAC@2010-11-24 |  | -0.590% | -57.4% | 501 |
| SGEN@2004-01-02 | SGEN | 0.542% | 52.7% | 2457 |
| BPMC@2015-04-30 | BPMC | -0.519% | -50.4% | 492 |
| VRTX@2004-01-02 | VRTX | 0.487% | 47.3% | 2457 |
| PFE@2004-01-02 | PFE | -0.481% | -46.8% | 2457 |
| REGN@2004-01-02 | REGN | 0.479% | 46.5% | 2457 |
| MNKD@2004-07-28 | MNKD | -0.476% | -46.3% | 391 |
| AMGN@2004-01-02 | AMGN | -0.396% | -38.5% | 2457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.06782 | 56.9% | 3.8622% | 37.6% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06961 | 55.4% | 3.8537% | 37.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05600 | 61.9% | 3.4670% | 33.7% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.07672 | -44.2% | 3.3942% | 33.0% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.22632 | -12.4% | -2.8155% | -27.4% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06200 | -34.0% | 2.1068% | 20.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01046 | 199.7% | -2.0895% | -20.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02131 | 98.0% | 2.0876% | 20.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01267 | 145.0% | -1.8369% | -17.9% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.15304 | 11.2% | 1.7185% | 16.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 45% of the gross P&L (39% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.37% against -0.49%).
- Against the market: long side -1.98% a year (Sharpe -0.36), short side 1.44% (Sharpe 0.27; positive = its names lagged the market); long share 371%. Raw: long 1.89%, short -2.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | 0.12% | 0.05 | 0.05 |
| mid | 109% | -0.54% | -0.18 | 0.05 |
| high | 16% | -0.08% | -0.02 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.652% | 132.0% | 800 |
| ABBVw@2012-12-10 | ABBV | -0.638% | 129.2% | 760 |
| BPMC@2015-04-30 | BPMC | -0.588% | 119.1% | 243 |
| BMY@2004-01-02 | BMY | -0.562% | 113.7% | 800 |
| WPI@2004-01-02 |  | 0.466% | -94.3% | 618 |
| LLY@2004-01-02 | LLY | 0.458% | -92.6% | 800 |
| ARRY@2004-01-02 | ARRY | 0.409% | -82.9% | 347 |
| ESPR@2013-06-26 | ESPR | 0.379% | -76.8% | 660 |
| BIIB@2004-01-02 | BIIB | -0.376% | 76.2% | 800 |
| SGEN@2004-01-02 | SGEN | 0.363% | -73.5% | 800 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.15820 | 25.4% | 4.0120% | -81.3% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.22930 | 16.2% | -3.7210% | 75.4% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.11387 | -20.3% | 2.3093% | -46.8% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.12038 | -18.5% | 2.2293% | -45.2% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.13904 | 15.4% | 2.1464% | -43.5% |  |
| 2019-01-03 | BMY@2004-01-02 | BMY | 0.15566 | -13.2% | -2.0486% | 41.5% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.12492 | 15.7% | 1.9587% | -39.7% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.19468 | 9.9% | -1.9347% | 39.2% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.15031 | -12.4% | -1.8699% | 37.9% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | -0.10533 | 17.1% | -1.8022% | 36.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | -0.35 | 1.24 |

## Trials

Trials in this window, every evaluation counted: **18,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
