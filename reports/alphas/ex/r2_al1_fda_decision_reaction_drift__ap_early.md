# r2_al1_fda_decision_reaction_drift__ap_early

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, the reaction to 15:30 of the known session (ar[k-1] + ar_1530[k]) and the score from that session, decayed over 20.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 184% / 26% / 237% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 3.9% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 1.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 4% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.34 |
| residual Sharpe after momentum and reversal | 0.28 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.19 |
| rank IC x 100 | 0.56 | -1.02 |
| IC t-stat | 1.02 | -1.63 |
| P&L t-stat, gross, unsmoothed | -0.85 | -1.10 |
| Sharpe, gross, best-net half-life | 0.33 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.28** | 0.13 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.26 | -0.27 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.09 | 0.07 | -0.03 | -0.07 | 0.07 | -0.01 | 0.02 | 0.02 | -0.01 | -0.03 | 0.05 | 0.00 | 0.01 | 0.03 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.26 | -2.50% | 1.16% | 9.2% |
| 2 | -0.43 | -0.24 | -2.37% | 0.94% | 7.4% |
| 5 | -0.56 | -0.39 | -3.26% | 0.82% | 6.5% |
| 10 | -0.16 | -0.01 | -0.95% | 0.71% | 5.6% |
| 20 | 0.08 | 0.21 | 0.51% | 0.60% | 4.8% |
| 40 | 0.19 | 0.31 | 1.21% | 0.55% | 4.4% |
| 60 | 0.22 | 0.33 | 1.40% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.33 | 0.56 | 0.39 | 0.03 | 0.26 | 0.37 | 0.41 | 0.29 | 0.26 | 0.41 | 0.59 | 0.42 | 0.85 | 0.79 | 1.18 | 0.77 | 0.69 | 1.09 | 1.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.05 | 0.75 | 0.64 | 1.03 | 0.80 | 0.75 | 0.64 |
| 2013 | -0.84 | -0.15 | -0.26 | 0.26 | 0.03 | -0.15 | -0.26 |
| 2014 | -3.43 | -0.87 | -1.02 | -0.93 | -1.19 | -0.87 | -1.02 |
| 2015 | -0.80 | 1.19 | 1.05 | -0.39 | -0.75 | 1.19 | 1.05 |
| 2016 | 3.96 | 0.86 | 0.76 | 1.08 | 0.90 | 0.86 | 0.76 |
| 2017 | 0.98 | -0.88 | -1.02 | -1.16 | -1.48 | -0.88 | -1.02 |
| 2018 | 1.87 | -0.41 | -0.54 | -0.13 | -0.43 | -0.41 | -0.54 |
| 2019 | 0.32 | 0.23 | 0.09 | 0.60 | 0.23 | 0.23 | 0.09 |
| 2020 | 0.99 | 1.54 | 1.44 | -0.42 | -0.66 | 1.54 | 1.44 |
| 2021 | 0.26 | 0.17 | 0.06 | -0.82 | -1.09 | 0.17 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 184% of the gross P&L (26% of the absolute contributions); top 10 names: 237%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.59% against 2.13%).
- Against the market: long side 0.31% a year (Sharpe 0.04), short side 1.80% (Sharpe 0.24; positive = its names lagged the market); long share 15%. Raw: long 8.08%, short -5.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.49% | 0.15 | 0.16 |
| mid | -6% | -0.12% | -0.03 | 0.18 |
| high | 83% | 1.76% | 0.34 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LLY@2004-01-02 | LLY | 1.323% | 62.0% | 2481 |
| REGN@2004-01-02 | REGN | 1.026% | 48.1% | 2481 |
| VRTX@2004-01-02 | VRTX | 0.869% | 40.7% | 2481 |
| KERX@2004-01-02 | KERX | 0.737% | 34.5% | 887 |
| SGEN@2004-01-02 | SGEN | 0.623% | 29.2% | 2481 |
| VNDA@2006-04-12 | VNDA | 0.462% | 21.6% | 2020 |
| IMMU@2004-01-02 |  | 0.450% | 21.1% | 443 |
| APD@2004-01-02 | APD | 0.450% | 21.1% | 1109 |
| BMRN@2004-01-02 | BMRN | -0.440% | -20.6% | 2481 |
| MRK@2004-01-02 | MRK | -0.438% | -20.5% | 2481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.07263 | 55.4% | 4.0206% | 18.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.06178 | 61.9% | 3.8246% | 17.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.03036 | 98.0% | 2.9754% | 14.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.04918 | -44.4% | -2.1852% | -10.3% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.04783 | 44.0% | 2.1031% | 9.9% |  |
| 2016-06-10 | EGRX@2014-02-12 | EGRX | 0.06701 | 27.8% | 1.8631% | 8.7% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | -0.10973 | -16.0% | 1.7541% | 8.2% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | 0.04665 | -37.3% | -1.7415% | -8.2% |  |
| 2016-03-18 | EGRX@2014-02-12 | EGRX | 0.08683 | -19.0% | -1.6467% | -7.7% |  |
| 2021-10-12 | CCXI@2012-02-08 | CCXI | 0.14298 | -11.1% | -1.5887% | -7.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 40% of the gross P&L (39% of the absolute contributions); top 10 names: 113%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.17% against -1.25%).
- Against the market: long side -0.86% a year (Sharpe -0.16), short side -0.40% (Sharpe -0.07; positive = its names lagged the market); long share 68%. Raw: long 1.41%, short -2.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.21% | 0.07 | 0.06 |
| mid | 92% | -1.15% | -0.35 | 0.06 |
| high | 25% | -0.31% | -0.08 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFE@2004-01-02 | PFE | 0.488% | -39.1% | 900 |
| BMY@2004-01-02 | BMY | -0.475% | 38.1% | 900 |
| VRTX@2004-01-02 | VRTX | 0.412% | -33.0% | 900 |
| BIIB@2004-01-02 | BIIB | -0.405% | 32.5% | 900 |
| VRX@2004-01-02 | BHC | -0.398% | 31.9% | 900 |
| MYL@2004-01-02 |  | -0.363% | 29.1% | 723 |
| RDUS@2014-06-06 | RDUS | -0.354% | 28.4% | 747 |
| GILD@2004-01-02 | GILD | -0.335% | 26.8% | 900 |
| GBT@2015-08-12 | GBT | 0.330% | -26.4% | 680 |
| AUPH@2014-09-02 | AUPH | -0.308% | 24.6% | 379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | PBYI@2012-10-19 | PBYI | -0.14599 | 17.3% | -2.5320% | 20.3% |  |
| 2018-11-07 | JAZZ@2007-06-01 | JAZZ | 0.16586 | -14.6% | -2.4211% | 19.4% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.10499 | -20.3% | 2.1316% | -17.1% |  |
| 2020-08-05 | JAZZ@2007-06-01 | JAZZ | 0.19812 | 10.6% | 2.1089% | -16.9% |  |
| 2020-03-12 | PBYI@2012-10-19 | PBYI | -0.10183 | -20.3% | 2.0651% | -16.6% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.10889 | -18.5% | 2.0165% | -16.2% |  |
| 2021-11-05 | MRK@2004-01-02 | MRK | -0.20428 | -9.9% | 2.0148% | -16.2% |  |
| 2021-05-27 | APLS@2017-11-09 | APLS | 0.19927 | 10.1% | 2.0050% | -16.1% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.15241 | -13.0% | 1.9847% | -15.9% |  |
| 2020-03-19 | PBYI@2012-10-19 | PBYI | -0.10552 | 17.5% | -1.8519% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.27 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **75,434**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
