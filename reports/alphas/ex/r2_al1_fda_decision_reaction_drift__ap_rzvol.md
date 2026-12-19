# r2_al1_fda_decision_reaction_drift__ap_rzvol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) * clip(avol, 0, 2) (the reaction weighted by the log abnormal dollar volume of k-1 or k), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.06 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.03 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 243% / 26% / -18% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0365 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.03 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.06 | -0.03 |
| residual Sharpe after momentum and reversal | 0.06 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | -0.13 |
| rank IC x 100 | 0.38 | 0.19 |
| IC t-stat | 1.09 | 0.39 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.08 |
| Sharpe, gross, best-net half-life | 0.10 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.06 |
| best-net half-life | 40 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.10 | **0.06** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.06 | 0.04 | 0.04 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.05 | 0.04 | -0.01 | -0.04 | 0.03 | -0.02 | -0.01 | 0.04 | -0.01 | 0.01 | 0.02 | 0.03 | 0.00 | 0.01 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.06 | -1.92% | 2.15% | 17.1% |
| 2 | -0.23 | 0.02 | -1.57% | 1.52% | 12.1% |
| 5 | -0.34 | -0.12 | -2.28% | 1.23% | 9.7% |
| 10 | -0.31 | -0.12 | -2.03% | 1.00% | 8.0% |
| 20 | -0.24 | -0.08 | -1.50% | 0.74% | 5.9% |
| 40 | -0.04 | 0.10 | -0.26% | 0.60% | 4.8% |
| 60 | -0.07 | 0.06 | -0.44% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.77 | 0.44 | 0.59 | 0.79 | 1.06 | 0.88 | 0.78 | 1.02 | 1.01 | 1.04 | 0.87 | 0.92 | 1.11 | 1.20 | 0.98 | 1.12 | 1.32 | 1.15 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.10 | 0.66 | 0.55 | 0.12 | -0.12 | 0.66 | 0.55 |
| 2013 | -0.12 | 1.38 | 1.23 | 1.07 | 0.55 | 1.38 | 1.23 |
| 2014 | 0.04 | -0.95 | -1.09 | -2.04 | -2.39 | -0.95 | -1.09 |
| 2015 | 0.82 | 0.52 | 0.35 | -0.17 | -0.53 | 0.52 | 0.35 |
| 2016 | 2.10 | 0.85 | 0.72 | 1.02 | 0.64 | 0.85 | 0.72 |
| 2017 | 0.16 | -1.11 | -1.29 | -0.02 | -0.44 | -1.11 | -1.29 |
| 2018 | 0.35 | -1.41 | -1.56 | 0.20 | -0.16 | -1.41 | -1.56 |
| 2019 | -0.65 | -0.09 | -0.24 | 1.49 | 1.18 | -0.09 | -0.24 |
| 2020 | -0.05 | 1.19 | 1.07 | -0.46 | -0.82 | 1.19 | 1.07 |
| 2021 | 0.11 | -0.58 | -0.72 | -0.59 | -0.99 | -0.58 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.10

- Top 1% of name-days: 243% of the gross P&L (26% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.18% against 0.59%).
- Against the market: long side 0.60% a year (Sharpe 0.08), short side -0.06% (Sharpe -0.01; positive = its names lagged the market); long share 112%. Raw: long 8.48%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.16% | 0.05 | 0.14 |
| mid | -271% | -1.60% | -0.46 | 0.19 |
| high | 344% | 2.03% | 0.41 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.643% | 108.9% | 994 |
| ANAC@2010-11-24 |  | -0.628% | -106.5% | 501 |
| JNJ@2004-01-02 | JNJ | -0.601% | -101.9% | 2517 |
| EXEL@2004-01-02 | EXEL | 0.555% | 94.0% | 1638 |
| BMY@2004-01-02 | BMY | 0.528% | 89.5% | 2517 |
| PFE@2004-01-02 | PFE | -0.516% | -87.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.508% | -86.2% | 2328 |
| HZNP@2011-07-28 | HZNP | 0.435% | 73.7% | 2007 |
| EGRX@2014-02-12 | EGRX | -0.434% | -73.5% | 1661 |
| ABBVw@2012-12-10 | ABBV | 0.424% | 71.8% | 2035 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.08365 | 55.4% | 4.6306% | 78.6% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.06652 | 56.9% | 3.7882% | 64.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01542 | 199.7% | -3.0800% | -52.3% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.06007 | -44.2% | 2.6574% | 45.1% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07317 | -34.0% | 2.4865% | 42.2% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.16228 | -12.4% | -2.0188% | -34.3% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.13723 | -11.0% | 1.5130% | 25.7% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.02442 | 61.9% | 1.5117% | 25.7% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | 0.02823 | 51.3% | 1.4472% | 24.6% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.11859 | 11.2% | 1.3317% | 22.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 234% of the gross P&L (37% of the absolute contributions); top 10 names: -216%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.35% against 0.42%).
- Against the market: long side -1.14% a year (Sharpe -0.15), short side 1.51% (Sharpe 0.22; positive = its names lagged the market); long share -307%. Raw: long 3.54%, short -3.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | 0.71% | 0.21 | 0.11 |
| mid | -79% | -0.33% | -0.09 | 0.12 |
| high | 8% | 0.03% | 0.01 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 1.260% | 303.4% | 800 |
| GILD@2004-01-02 | GILD | -0.792% | -190.8% | 1827 |
| VRX@2004-01-02 | BHC | -0.660% | -159.0% | 1827 |
| VRTX@2004-01-02 | VRTX | 0.646% | 155.5% | 1827 |
| BIIB@2004-01-02 | BIIB | -0.640% | -154.2% | 1827 |
| AMGN@2004-01-02 | AMGN | -0.638% | -153.6% | 1827 |
| JNJ@2004-01-02 | JNJ | -0.601% | -144.7% | 1827 |
| MRK@2004-01-02 | MRK | 0.500% | 120.4% | 1827 |
| PFE@2004-01-02 | PFE | 0.490% | 118.0% | 1827 |
| PRTK@2014-10-31 | PRTK | -0.461% | -111.1% | 432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.10619 | 56.9% | 6.0469% | 145.8% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.15405 | -20.7% | -3.1880% | -76.9% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.14030 | 15.4% | 2.1659% | 52.2% |  |
| 2020-04-17 | GILD@2004-01-02 | GILD | -0.19347 | 9.7% | -1.8831% | -45.4% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.15031 | -12.4% | -1.8699% | -45.1% |  |
| 2015-12-15 | EGRX@2014-02-12 | EGRX | 0.20486 | 9.0% | 1.8433% | 44.5% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.15363 | 11.9% | 1.8236% | 44.0% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.08893 | -20.3% | 1.8035% | 43.5% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.07019 | 25.4% | 1.7801% | 42.9% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.09541 | -18.5% | 1.7669% | 42.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.14 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **75,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
