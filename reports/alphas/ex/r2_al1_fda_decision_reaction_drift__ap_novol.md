# r2_al1_fda_decision_reaction_drift__ap_novol

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; diagnostic: approvals only, reactions WITHOUT doubled dollar volume, x = clip(RZ, +-4), decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.06 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.09 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 141% / 27% / 21% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.93 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.15 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | 0.03 |
| residual Sharpe after momentum and reversal | 0.06 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.02 |
| rank IC x 100 | 0.26 | -0.82 |
| IC t-stat | 0.93 | -1.93 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.10 |
| Sharpe, gross, best-net half-life | 0.14 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.05 |
| best-net half-life | 20 | 60 |
| style R² | 0.01 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.14 | **0.06** | 0.08 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.05 | 0.04 | 0.05 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | 0.03 | -0.01 | 0.01 | 0.02 | 0.06 | -0.07 | 0.02 | -0.02 | -0.02 | -0.02 | -0.05 | -0.02 | 0.08 | 0.01 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.05 | -2.18% | 2.27% | 18.0% |
| 2 | -0.45 | -0.14 | -2.70% | 1.62% | 12.9% |
| 5 | -0.38 | -0.13 | -2.26% | 1.27% | 10.1% |
| 10 | -0.20 | 0.02 | -1.18% | 1.03% | 8.2% |
| 20 | -0.04 | 0.14 | -0.23% | 0.77% | 6.1% |
| 40 | -0.06 | 0.10 | -0.32% | 0.62% | 5.0% |
| 60 | -0.10 | 0.06 | -0.50% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.22 | 0.06 | 0.18 | 0.02 | 0.02 | 0.07 | 0.39 | 0.41 | 0.50 | 0.73 | 0.61 | 0.50 | 0.44 | 0.51 | 0.41 | 0.38 | 0.38 | 0.56 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.66 | -0.38 | -0.55 | -1.25 | -1.63 | -0.38 | -0.55 |
| 2013 | 0.19 | 1.58 | 1.34 | 0.64 | 0.12 | 1.58 | 1.34 |
| 2014 | 0.70 | 0.83 | 0.65 | -0.31 | -0.77 | 0.83 | 0.65 |
| 2015 | 0.53 | 0.64 | 0.46 | 0.94 | 0.49 | 0.64 | 0.46 |
| 2016 | 0.74 | 0.04 | -0.14 | -0.62 | -1.01 | 0.04 | -0.14 |
| 2017 | 0.92 | -1.12 | -1.33 | -0.14 | -0.62 | -1.12 | -1.33 |
| 2018 | 1.52 | -2.07 | -2.28 | -0.40 | -0.88 | -2.07 | -2.28 |
| 2019 | -0.37 | 0.97 | 0.79 | 2.01 | 1.63 | 0.97 | 0.79 |
| 2020 | -0.46 | -0.37 | -0.55 | -0.47 | -0.86 | -0.37 | -0.55 |
| 2021 | -0.36 | 0.76 | 0.61 | -0.47 | -0.89 | 0.76 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.14

- Top 1% of name-days: 141% of the gross P&L (27% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.48% against 0.80%).
- Against the market: long side 1.08% a year (Sharpe 0.15), short side -0.29% (Sharpe -0.04; positive = its names lagged the market); long share 137%. Raw: long 8.93%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -45% | -0.36% | -0.15 | 0.11 |
| mid | -79% | -0.63% | -0.22 | 0.14 |
| high | 224% | 1.79% | 0.37 | 0.75 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JNJ@2004-01-02 | JNJ | -0.891% | -111.4% | 2517 |
| ARRY@2004-01-02 |  | 0.698% | 87.3% | 1008 |
| ABBVw@2012-12-10 | ABBV | 0.619% | 77.4% | 2035 |
| WPI@2004-01-02 |  | 0.536% | 67.1% | 2116 |
| HSP@2004-05-03 |  | -0.519% | -64.9% | 943 |
| LLY@2004-01-02 | LLY | 0.487% | 60.8% | 2517 |
| MRK@2004-01-02 | MRK | -0.472% | -59.0% | 2517 |
| JAZZ@2007-06-01 | JAZZ | 0.459% | 57.4% | 2517 |
| VRX@2004-01-02 | BHC | -0.402% | -50.2% | 2517 |
| MYL@2004-01-02 |  | -0.353% | -44.1% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07953 | 56.9% | 4.5291% | 56.7% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.10822 | 25.4% | -2.7525% | -34.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.07988 | -34.0% | 2.7144% | 34.0% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05088 | -44.3% | 2.2539% | 28.2% |  |
| 2013-05-10 | WPI@2004-01-02 | ACT | 0.17343 | 12.2% | 2.1189% | 26.5% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.07004 | -23.4% | 1.6363% | 20.5% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.13497 | -11.1% | 1.5034% | 18.8% |  |
| 2015-04-08 | MYL@2004-01-02 | MYL | -0.09580 | 14.8% | -1.4136% | -17.7% |  |
| 2020-03-24 | PBYI@2012-10-19 | PBYI | -0.08100 | 17.3% | -1.4048% | -17.6% |  |
| 2016-08-17 | VRX@2004-01-02 | VRX | -0.10744 | 12.8% | -1.3733% | -17.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 190% of the gross P&L (33% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.20% against 0.31%).
- Against the market: long side 0.40% a year (Sharpe 0.06), short side -0.09% (Sharpe -0.01; positive = its names lagged the market); long share 131%. Raw: long 7.18%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.10% | 0.04 | 0.10 |
| mid | -171% | -0.53% | -0.18 | 0.12 |
| high | 240% | 0.75% | 0.14 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 0.937% | 300.2% | 933 |
| JNJ@2004-01-02 | JNJ | -0.821% | -263.2% | 2211 |
| VRX@2004-01-02 | BHC | -0.678% | -217.1% | 2211 |
| PFE@2004-01-02 | PFE | 0.637% | 204.0% | 2211 |
| JAZZ@2007-06-01 | JAZZ | 0.552% | 176.8% | 2211 |
| AMGN@2004-01-02 | AMGN | -0.543% | -174.2% | 2211 |
| BIIB@2004-01-02 | BIIB | -0.499% | -160.0% | 2211 |
| MRK@2004-01-02 | MRK | 0.473% | 151.7% | 2211 |
| WPI@2004-01-02 |  | 0.427% | 136.8% | 1816 |
| MYL@2004-01-02 |  | -0.414% | -132.8% | 1942 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.07997 | 56.9% | 4.5536% | 146.1% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | -0.15072 | 25.4% | -3.8335% | -123.0% |  |
| 2020-10-15 | VRTX@2004-01-02 | VRTX | 0.10612 | -20.7% | -2.1961% | -70.5% |  |
| 2014-12-22 | GILD@2004-01-02 | GILD | -0.15172 | -14.3% | 2.1754% | 69.8% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10407 | -20.3% | 2.1107% | 67.7% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20587 | -9.9% | 2.0305% | 65.2% |  |
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.08658 | -23.4% | 2.0228% | 64.9% |  |
| 2012-02-17 | GILD@2004-01-02 | GILD | 0.13429 | -14.2% | -1.9135% | -61.4% |  |
| 2020-12-29 | RARE@2014-01-31 | RARE | 0.14455 | -13.2% | -1.9101% | -61.3% |  |
| 2019-10-08 | PBYI@2012-10-19 | PBYI | -0.08180 | -21.9% | 1.7953% | 57.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | -0.40 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **18,440**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
