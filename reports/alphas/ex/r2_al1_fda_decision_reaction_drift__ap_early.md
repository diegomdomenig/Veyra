# r2_al1_fda_decision_reaction_drift__ap_early

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the reaction to 15:30 of the known session (ar[k-1] + ar_1530[k]) and the score from that session, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.35** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.31 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 182% / 31% / 94% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 1.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 3% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.25 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.27 | -0.31 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.19 |
| rank IC x 100 | 0.52 | -0.95 |
| IC t-stat | 0.91 | -1.52 |
| P&L t-stat, gross, unsmoothed | -0.90 | -1.02 |
| Sharpe, gross, best-net half-life | 0.35 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.19 |
| best-net half-life | 20 | 40 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.35 | **0.31** | 0.10 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.27 | -0.28 | 0.03 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.06 | 0.03 | 0.00 | -0.07 | 0.06 | -0.01 | 0.01 | 0.03 | -0.00 | -0.00 | 0.02 | 0.03 | -0.02 | 0.02 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.27 | -2.49% | 1.14% | 9.0% |
| 2 | -0.39 | -0.20 | -2.09% | 0.92% | 7.3% |
| 5 | -0.45 | -0.29 | -2.62% | 0.79% | 6.3% |
| 10 | -0.05 | 0.09 | -0.30% | 0.67% | 5.4% |
| 20 | 0.23 | 0.35 | 1.42% | 0.58% | 4.6% |
| 40 | 0.19 | 0.30 | 1.19% | 0.53% | 4.2% |
| 60 | 0.20 | 0.31 | 1.29% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.32 | 0.57 | 0.46 | 0.17 | 0.42 | 0.56 | 0.65 | 0.52 | 0.42 | 0.44 | 0.63 | 0.38 | 0.86 | 0.78 | 1.28 | 0.82 | 0.78 | 1.11 | 1.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.03 | 1.94 | 1.83 | 1.03 | 0.80 | 1.94 | 1.83 |
| 2013 | -1.48 | -0.61 | -0.75 | 0.43 | 0.23 | -0.61 | -0.75 |
| 2014 | -3.67 | -0.28 | -0.40 | -0.56 | -0.81 | -0.28 | -0.40 |
| 2015 | -1.06 | 0.21 | 0.09 | 0.17 | -0.25 | 0.21 | 0.09 |
| 2016 | 3.96 | 0.43 | 0.29 | 1.08 | 0.90 | 0.43 | 0.29 |
| 2017 | 1.05 | -0.29 | -0.42 | -0.96 | -1.28 | -0.29 | -0.42 |
| 2018 | 2.10 | -0.80 | -0.93 | -0.95 | -1.26 | -0.80 | -0.93 |
| 2019 | 0.32 | 0.98 | 0.79 | 0.60 | 0.23 | 0.98 | 0.79 |
| 2020 | 0.99 | 1.53 | 1.42 | -0.42 | -0.66 | 1.53 | 1.42 |
| 2021 | -0.07 | -0.13 | -0.25 | -0.78 | -1.06 | -0.13 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.35

- Top 1% of name-days: 182% of the gross P&L (31% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 2.09% against 2.20%).
- Against the market: long side 0.37% a year (Sharpe 0.05), short side 1.80% (Sharpe 0.26; positive = its names lagged the market); long share 17%. Raw: long 7.35%, short -5.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.46% | 0.15 | 0.12 |
| mid | -18% | -0.40% | -0.11 | 0.13 |
| high | 97% | 2.14% | 0.41 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 1.141% | 51.9% | 1990 |
| REGN@2004-01-02 | REGN | 1.127% | 51.3% | 1990 |
| BAX@2004-01-02 | BAX | -0.579% | -26.4% | 1990 |
| VRX@2004-01-02 | BHC | -0.513% | -23.4% | 1990 |
| IMMU@2004-01-02 |  | 0.507% | 23.1% | 432 |
| BIIB@2004-01-02 | BIIB | -0.500% | -22.8% | 1990 |
| ONXX@2004-01-02 |  | 0.459% | 20.9% | 171 |
| PFE@2004-01-02 | PFE | 0.415% | 18.9% | 1990 |
| PGNX@2004-01-02 | PGNX | -0.402% | -18.3% | 636 |
| IPXL@2004-01-02 |  | 0.400% | 18.2% | 1098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.12947 | -44.4% | -5.7522% | -26.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.02777 | 98.0% | 2.7209% | 12.4% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.05658 | -44.3% | 2.5062% | 11.4% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.16342 | 13.7% | 2.2362% | 10.2% |  |
| 2015-03-11 | IPXL@2004-01-02 | IPXL | 0.18637 | 9.8% | 1.8269% | 8.3% |  |
| 2016-06-28 | ICPT@2012-10-11 | ICPT | 0.11933 | 14.3% | 1.7077% | 7.8% |  |
| 2017-12-08 | VRX@2004-01-02 | VRX | -0.14063 | 11.7% | -1.6512% | -7.5% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.08366 | 19.6% | -1.6426% | -7.5% |  |
| 2012-08-08 | HZNP@2011-07-28 | HZNP | -0.14594 | -11.0% | 1.6090% | 7.3% |  |
| 2017-11-08 | PCRX@2011-02-03 | PCRX | -0.09361 | 17.0% | -1.5892% | -7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.27

- Top 1% of name-days: 46% of the gross P&L (38% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -1.16% against -1.27%).
- Against the market: long side -0.52% a year (Sharpe -0.10), short side -0.75% (Sharpe -0.15; positive = its names lagged the market); long share 41%. Raw: long 1.48%, short -2.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | 0.23% | 0.08 | 0.05 |
| mid | 89% | -1.13% | -0.35 | 0.06 |
| high | 29% | -0.36% | -0.09 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFE@2004-01-02 | PFE | 0.497% | -39.3% | 859 |
| VRTX@2004-01-02 | VRTX | 0.414% | -32.8% | 859 |
| BMY@2004-01-02 | BMY | -0.410% | 32.4% | 859 |
| BIIB@2004-01-02 | BIIB | -0.404% | 31.9% | 859 |
| ALNY@2004-05-28 | ALNY | -0.392% | 31.0% | 859 |
| VRX@2004-01-02 | BHC | -0.389% | 30.8% | 859 |
| MYL@2004-01-02 |  | -0.362% | 28.6% | 695 |
| RDUS@2014-06-06 | RDUS | -0.351% | 27.7% | 716 |
| GBT@2015-08-12 | GBT | 0.327% | -25.8% | 654 |
| AUPH@2014-09-02 | AUPH | -0.306% | 24.2% | 357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | PBYI@2012-10-19 | PBYI | -0.14599 | 17.3% | -2.5320% | 20.0% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 19.2% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.10499 | -20.3% | 2.1316% | -16.9% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -16.7% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10183 | -20.3% | 2.0651% | -16.3% |  |
| 2018-08-27 | ALNY@2004-05-28 | ALNY | -0.12629 | 16.2% | -2.0494% | 16.2% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.10889 | -18.5% | 2.0165% | -16.0% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20428 | -9.9% | 2.0148% | -15.9% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.19927 | 10.1% | 2.0050% | -15.9% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.15241 | -13.0% | 1.9847% | -15.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.98 | 0.25 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **17,460**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
