# r2_al1_fda_decision_reaction_drift__ap_novol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; diagnostic: approvals only, reactions WITHOUT doubled dollar volume, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.11 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.14 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 210% / 27% / 70% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0084 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.19 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.10 | 0.07 |
| residual Sharpe after momentum and reversal | 0.11 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.03 |
| rank IC x 100 | 0.25 | -0.83 |
| IC t-stat | 0.90 | -1.98 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.24 |
| Sharpe, gross, best-net half-life | 0.19 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.10 |
| best-net half-life | 20 | 60 |
| style R² | 0.01 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.19 | **0.11** | 0.09 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.09 | 0.04 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.04 | -0.02 | 0.01 | 0.03 | 0.06 | -0.07 | 0.02 | -0.01 | -0.02 | -0.02 | -0.05 | -0.02 | 0.08 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.10 | -1.90% | 2.28% | 18.1% |
| 2 | -0.38 | -0.07 | -2.28% | 1.62% | 12.9% |
| 5 | -0.31 | -0.06 | -1.84% | 1.27% | 10.1% |
| 10 | -0.15 | 0.07 | -0.86% | 1.03% | 8.1% |
| 20 | 0.01 | 0.19 | 0.03% | 0.77% | 6.1% |
| 40 | -0.01 | 0.16 | -0.04% | 0.62% | 4.9% |
| 60 | -0.04 | 0.12 | -0.20% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.02 | 0.16 | 0.01 | 0.03 | 0.07 | 0.39 | 0.41 | 0.50 | 0.69 | 0.60 | 0.49 | 0.39 | 0.42 | 0.35 | 0.31 | 0.27 | 0.43 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.65 | -0.38 | -0.55 | -1.25 | -1.63 | -0.38 | -0.55 |
| 2013 | 0.19 | 1.58 | 1.34 | 0.64 | 0.12 | 1.58 | 1.34 |
| 2014 | 0.74 | 0.80 | 0.62 | 0.03 | -0.39 | 0.80 | 0.62 |
| 2015 | 0.57 | 0.64 | 0.47 | 1.12 | 0.66 | 0.64 | 0.47 |
| 2016 | 0.59 | 0.15 | -0.02 | -0.64 | -1.02 | 0.15 | -0.02 |
| 2017 | 0.90 | -0.87 | -1.08 | -0.22 | -0.63 | -0.87 | -1.08 |
| 2018 | 1.43 | -2.15 | -2.35 | -0.35 | -0.83 | -2.15 | -2.35 |
| 2019 | -0.22 | 1.15 | 0.97 | 2.19 | 1.80 | 1.15 | 0.97 |
| 2020 | -0.46 | -0.30 | -0.48 | -0.47 | -0.86 | -0.30 | -0.48 |
| 2021 | -0.42 | 0.68 | 0.53 | -0.46 | -0.89 | 0.68 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.19

- Top 1% of name-days: 210% of the gross P&L (27% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.73% against 1.06%).
- Against the market: long side 1.20% a year (Sharpe 0.17), short side -0.16% (Sharpe -0.02; positive = its names lagged the market); long share 116%. Raw: long 9.06%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.41% | -0.17 | 0.11 |
| mid | -13% | -0.14% | -0.05 | 0.15 |
| high | 152% | 1.61% | 0.34 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JNJ@2004-01-02 | JNJ | -0.873% | -82.6% | 2517 |
| ARRY@2004-01-02 |  | 0.673% | 63.7% | 1008 |
| ABBVw@2012-12-10 | ABBV | 0.560% | 53.0% | 2035 |
| WPI@2004-01-02 |  | 0.519% | 49.1% | 2116 |
| HSP@2004-05-03 |  | -0.515% | -48.7% | 943 |
| MRK@2004-01-02 | MRK | -0.483% | -45.7% | 2517 |
| LLY@2004-01-02 | LLY | 0.460% | 43.6% | 2517 |
| JAZZ@2007-06-01 | JAZZ | 0.412% | 39.0% | 2517 |
| VRX@2004-01-02 | BHC | -0.411% | -38.9% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.395% | 37.4% | 1998 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07827 | 56.9% | 4.4568% | 42.2% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.10830 | 25.4% | -2.7546% | -26.1% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07952 | -34.0% | 2.7021% | 25.6% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05081 | -44.3% | 2.2508% | 21.3% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.17343 | 12.2% | 2.1190% | 20.1% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.06830 | -23.4% | 1.5958% | 15.1% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.13497 | -11.1% | 1.5034% | 14.2% |  |
| 2019-02-28 | HZNP@2011-07-28 | HZNP | 0.04359 | 32.8% | 1.4283% | 13.5% |  |
| 2020-03-24 | PBYI@2012-10-19 | PBYI | -0.08059 | 17.3% | -1.3977% | -13.2% |  |
| 2016-08-17 | VRX@2004-01-02 | VRX | -0.10748 | 12.8% | -1.3738% | -13.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: 124% of the gross P&L (33% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.56% against 0.59%).
- Against the market: long side 0.24% a year (Sharpe 0.03), short side 0.34% (Sharpe 0.05; positive = its names lagged the market); long share 42%. Raw: long 7.04%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.24% | 0.09 | 0.10 |
| mid | -77% | -0.46% | -0.15 | 0.12 |
| high | 137% | 0.81% | 0.16 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.899% | 151.6% | 933 |
| JNJ@2004-01-02 | JNJ | -0.808% | -136.2% | 2213 |
| VRX@2004-01-02 | BHC | -0.688% | -116.0% | 2213 |
| PFE@2004-01-02 | PFE | 0.626% | 105.5% | 2213 |
| AMGN@2004-01-02 | AMGN | -0.574% | -96.9% | 2213 |
| JAZZ@2007-06-01 | JAZZ | 0.523% | 88.2% | 2213 |
| BIIB@2004-01-02 | BIIB | -0.493% | -83.1% | 2213 |
| WPI@2004-01-02 |  | 0.443% | 74.7% | 1818 |
| MRK@2004-01-02 | MRK | 0.432% | 72.8% | 2213 |
| MYL@2004-01-02 |  | -0.409% | -68.9% | 1944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07393 | 56.9% | 4.2099% | 71.1% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.15072 | 25.4% | -3.8335% | -64.7% |  |
| 2017-05-08 | HZNP@2011-07-28 | HZNP | 0.07204 | -35.0% | -2.5247% | -42.6% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.10612 | -20.7% | -2.1961% | -37.1% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.15172 | -14.3% | 2.1754% | 36.7% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10407 | -20.3% | 2.1107% | 35.6% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20587 | -9.9% | 2.0305% | 34.3% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.08658 | -23.4% | 2.0228% | 34.1% |  |
| 2012-02-17 | GILD@2004-01-02 | GILD | 0.13429 | -14.2% | -1.9135% | -32.3% |  |
| 2020-12-29 | RARE@2014-01-31 | RARE | 0.14455 | -13.2% | -1.9101% | -32.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | -0.40 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **75,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
