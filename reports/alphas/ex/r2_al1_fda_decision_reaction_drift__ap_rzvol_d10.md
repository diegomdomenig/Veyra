# r2_al1_fda_decision_reaction_drift__ap_rzvol_d10

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, x = clip(RZ, +-4) * clip(avol, 0, 2), decayed over 10.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.25** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.21 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 169% / 25% / 100% |
| rank IC (1 session ahead), mean | 0.0104 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.1255 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.13 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.05 | -0.33 |
| residual Sharpe after momentum and reversal | 0.21 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | -0.04 |
| rank IC x 100 | 1.04 | -0.52 |
| IC t-stat | 1.87 | -0.73 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.98 |
| Sharpe, gross, best-net half-life | 0.25 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.25 | **0.21** | 0.04 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.06 | -0.03 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.04 | 0.03 | 0.00 | -0.04 | 0.01 | -0.02 | 0.01 | 0.04 | -0.02 | -0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.05 | -2.13% | 1.78% | 14.2% |
| 2 | -0.18 | 0.07 | -1.06% | 1.35% | 10.7% |
| 5 | -0.06 | 0.14 | -0.41% | 1.17% | 9.3% |
| 10 | -0.19 | -0.00 | -1.17% | 0.96% | 7.6% |
| 20 | -0.15 | 0.01 | -0.92% | 0.74% | 5.9% |
| 40 | 0.11 | 0.25 | 0.68% | 0.58% | 4.6% |
| 60 | 0.06 | 0.20 | 0.37% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.04 | 0.95 | 0.33 | -0.23 | 0.05 | 0.63 | 0.51 | 0.58 | 0.48 | 1.10 | 0.84 | 0.65 | 0.93 | 0.81 | 0.46 | 0.56 | 0.78 | 0.67 | 0.47 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.00 | 0.84 | 0.73 | 0.34 | 0.03 | 0.84 | 0.73 |
| 2013 | 1.17 | 0.79 | 0.68 | 0.53 | 0.19 | 0.79 | 0.68 |
| 2014 | 1.99 | -1.09 | -1.23 | -0.56 | -0.99 | -1.09 | -1.23 |
| 2015 | 0.67 | 0.80 | 0.64 | 0.75 | 0.24 | 0.80 | 0.64 |
| 2016 | 2.52 | 1.78 | 1.65 | -0.60 | -0.95 | 1.78 | 1.65 |
| 2017 | 0.30 | -0.78 | -0.97 | -0.82 | -1.25 | -0.78 | -0.97 |
| 2018 | 0.83 | -1.52 | -1.66 | -1.72 | -2.07 | -1.52 | -1.66 |
| 2019 | -0.69 | 0.28 | 0.15 | 1.11 | 0.75 | 0.28 | 0.15 |
| 2020 | 1.71 | 1.40 | 1.27 | 0.24 | -0.18 | 1.40 | 1.27 |
| 2021 | 0.91 | -0.57 | -0.71 | 0.86 | 0.50 | -0.57 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.25

- Top 1% of name-days: 169% of the gross P&L (25% of the absolute contributions); top 10 names: 100%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.92% against 1.50%).
- Against the market: long side 1.50% a year (Sharpe 0.19), short side -0.05% (Sharpe -0.01; positive = its names lagged the market); long share 104%. Raw: long 8.85%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.50% | 0.16 | 0.15 |
| mid | -55% | -0.82% | -0.25 | 0.19 |
| high | 122% | 1.82% | 0.37 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 0.873% | 58.3% | 1638 |
| ARRY@2004-01-02 |  | 0.617% | 41.2% | 942 |
| ANAC@2010-11-24 |  | -0.583% | -39.0% | 501 |
| HZNP@2011-07-28 | HZNP | 0.525% | 35.0% | 2001 |
| SGEN@2004-01-02 | SGEN | 0.515% | 34.4% | 2457 |
| BPMC@2015-04-30 | BPMC | -0.499% | -33.3% | 492 |
| REGN@2004-01-02 | REGN | 0.485% | 32.4% | 2457 |
| PFE@2004-01-02 | PFE | -0.469% | -31.3% | 2457 |
| VRTX@2004-01-02 | VRTX | 0.458% | 30.6% | 2457 |
| MNKD@2004-07-28 | MNKD | -0.426% | -28.5% | 427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.06961 | 55.4% | 3.8537% | 25.8% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.06727 | 56.9% | 3.8304% | 25.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05600 | 61.9% | 3.4669% | 23.2% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | -0.07480 | -44.2% | 3.3093% | 22.1% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.21712 | -12.4% | -2.7011% | -18.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01046 | 199.7% | -2.0896% | -14.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02125 | 98.0% | 2.0826% | 13.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.06109 | -34.0% | 2.0758% | 13.9% |  |
| 2016-06-06 | EXEL@2004-01-02 | EXEL | 0.17273 | 11.2% | 1.9396% | 13.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01264 | 145.0% | -1.8320% | -12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -12% of the gross P&L (39% of the absolute contributions); top 10 names: 269%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.08% against -0.26%).
- Against the market: long side -1.48% a year (Sharpe -0.26), short side 1.17% (Sharpe 0.22; positive = its names lagged the market); long share 490%. Raw: long 2.69%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -172% | 0.45% | 0.17 | 0.05 |
| mid | 139% | -0.36% | -0.12 | 0.06 |
| high | 133% | -0.35% | -0.09 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.639% | 243.7% | 845 |
| BPMC@2015-04-30 | BPMC | -0.588% | 224.3% | 252 |
| BMY@2004-01-02 | BMY | -0.582% | 222.2% | 845 |
| ABBVw@2012-12-10 | ABBV | -0.565% | 215.7% | 805 |
| LLY@2004-01-02 | LLY | 0.454% | -173.1% | 845 |
| PFE@2004-01-02 | PFE | 0.423% | -161.5% | 845 |
| ARRY@2004-01-02 | ARRY | 0.402% | -153.3% | 377 |
| ESPR@2013-06-26 | ESPR | 0.379% | -144.5% | 700 |
| WPI@2004-01-02 |  | 0.378% | -144.4% | 654 |
| BIIB@2004-01-02 | BIIB | -0.366% | 139.7% | 845 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.12397 | 25.4% | 3.1439% | -120.1% |  |
| 2021-04-13 | SUPN@2012-05-01 | SUPN | 0.24019 | 11.9% | 2.8510% | -108.9% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.15333 | 16.2% | -2.4883% | 95.1% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.11387 | -20.3% | 2.3093% | -88.2% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.12038 | -18.5% | 2.2293% | -85.2% |  |
| 2016-05-11 | RMTI@2004-01-02 | RMTI | 0.13904 | 15.4% | 2.1464% | -82.0% |  |
| 2020-06-16 | LLY@2004-01-02 | LLY | 0.12492 | 15.7% | 1.9587% | -74.8% |  |
| 2018-10-03 | INSM@2004-01-02 | INSM | -0.19468 | 9.9% | -1.9347% | 73.9% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.15031 | -12.4% | -1.8699% | 71.5% |  |
| 2018-08-03 | PGNX@2004-01-02 | PGNX | 0.20501 | 8.9% | 1.8239% | -69.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.01 | 1.50 |

## Trials

Trials in this window, every evaluation counted: **75,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
