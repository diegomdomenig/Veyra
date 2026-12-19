# r2_al1_fda_decision_reaction_drift__ap_avol15_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, reactions with at least 1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20, scored on every session with a live event.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.01 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.02 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 32% / -623% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.58% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.12 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | -0.12 |
| residual Sharpe after momentum and reversal | -0.01 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.17 |
| rank IC x 100 | 0.32 | 0.52 |
| IC t-stat | 0.85 | 1.26 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.39 |
| Sharpe, gross, best-net half-life | 0.04 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.25 |
| best-net half-life | 20 | 40 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.04 | **-0.01** | 0.05 | 0.11 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.12 | 0.05 | 0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.05 | 0.03 | 0.02 | -0.01 | 0.01 | -0.04 | 0.00 | 0.06 | -0.01 | 0.03 | 0.04 | 0.03 | -0.00 | 0.01 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | -0.05 | -2.50% | 1.81% | 14.4% |
| 2 | -0.21 | -0.03 | -1.88% | 1.40% | 11.1% |
| 5 | -0.36 | -0.21 | -3.26% | 1.15% | 9.1% |
| 10 | -0.36 | -0.22 | -3.07% | 0.94% | 7.5% |
| 20 | -0.09 | 0.04 | -0.70% | 0.76% | 6.0% |
| 40 | -0.09 | 0.04 | -0.62% | 0.61% | 4.9% |
| 60 | -0.16 | -0.04 | -1.07% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.35 | 0.23 | 0.39 | 0.36 | 0.21 | 0.40 | 0.40 | 0.64 | 0.62 | 0.82 | 0.75 | 0.62 | 0.93 | 1.11 | 0.99 | 0.92 | 1.01 | 0.92 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.74 | 0.58 | 0.47 | -0.58 | -0.77 | 0.58 | 0.47 |
| 2013 | -1.17 | -0.01 | -0.14 | 0.06 | -0.14 | -0.01 | -0.14 |
| 2014 | -0.18 | -1.12 | -1.24 | -2.76 | -3.00 | -1.12 | -1.24 |
| 2015 | 0.94 | 0.15 | -0.03 | -0.26 | -0.56 | 0.15 | -0.03 |
| 2016 | 3.42 | -0.81 | -0.94 | 1.34 | 1.11 | -0.81 | -0.94 |
| 2017 | -0.22 | -0.35 | -0.51 | 1.16 | 0.92 | -0.35 | -0.51 |
| 2018 | -0.70 | -0.21 | -0.34 | -0.60 | -0.85 | -0.21 | -0.34 |
| 2019 | 0.26 | 1.09 | 0.98 | 1.43 | 1.26 | 1.09 | 0.98 |
| 2020 | 1.03 | 0.80 | 0.69 | -0.33 | -0.57 | 0.80 | 0.69 |
| 2021 | -1.86 | -0.36 | -0.49 | -0.74 | -0.95 | -0.36 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.04

- Top 1% of name-days: -19% of the gross P&L (32% of the absolute contributions); top 10 names: -623%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.13% against 0.31%).
- Against the market: long side -0.58% a year (Sharpe -0.07), short side 0.83% (Sharpe 0.09; positive = its names lagged the market); long share -233%. Raw: long 7.00%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 420% | 1.29% | 0.35 | 0.16 |
| mid | -340% | -1.04% | -0.24 | 0.20 |
| high | 21% | 0.06% | 0.01 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 1.117% | 364.7% | 1009 |
| AVII@2004-01-02 | SRPT | -1.068% | -348.8% | 2277 |
| BIIB@2004-01-02 | BIIB | 0.697% | 227.7% | 2465 |
| JNJ@2004-01-02 | JNJ | -0.608% | -198.5% | 2465 |
| EXEL@2004-01-02 | EXEL | 0.603% | 197.0% | 1631 |
| HRTX@2014-01-23 | HRTX | -0.578% | -188.7% | 1601 |
| ANAC@2010-11-24 |  | -0.540% | -176.2% | 501 |
| GILD@2004-01-02 | GILD | -0.530% | -172.9% | 2465 |
| MNKD@2004-07-28 | MNKD | -0.508% | -165.9% | 446 |
| ALXN@2004-01-02 |  | -0.495% | -161.6% | 2359 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.15515 | 56.9% | 8.8349% | 288.8% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.14249 | -34.0% | 4.8420% | 158.3% |  |
| 2012-07-19 | VVUS@2004-01-02 | VVUS | -0.39886 | -11.1% | 4.4356% | 145.0% |  |
| 2012-07-18 | VVUS@2004-01-02 | VVUS | -0.40097 | 9.6% | -3.8474% | -125.8% |  |
| 2012-07-17 | VVUS@2004-01-02 | VVUS | -0.40615 | -7.8% | 3.1750% | 103.8% |  |
| 2012-06-27 | VVUS@2004-01-02 | VVUS | -0.41320 | 7.4% | -3.0376% | -99.3% |  |
| 2012-05-11 | VVUS@2004-01-02 | VVUS | -0.29401 | 8.9% | -2.6045% | -85.1% |  |
| 2016-11-09 | VRTX@2004-01-02 | VRTX | -0.20932 | 11.9% | -2.4945% | -81.5% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.07972 | 29.2% | 2.3282% | 76.1% |  |
| 2012-07-16 | VVUS@2004-01-02 | VVUS | -0.40711 | 5.7% | -2.3159% | -75.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 198% of the gross P&L (41% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.84% against -0.48%).
- Against the market: long side -1.75% a year (Sharpe -0.18), short side 1.22% (Sharpe 0.15; positive = its names lagged the market); long share 330%. Raw: long 2.98%, short -3.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -86% | 0.41% | 0.09 | 0.14 |
| mid | 270% | -1.30% | -0.26 | 0.15 |
| high | -84% | 0.41% | 0.05 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 1.659% | -342.9% | 907 |
| VRTX@2004-01-02 | VRTX | 0.975% | -201.4% | 1999 |
| GILD@2004-01-02 | GILD | -0.741% | 153.1% | 1999 |
| BMY@2004-01-02 | BMY | 0.736% | -152.1% | 1999 |
| PRTK@2014-10-31 | PRTK | -0.704% | 145.5% | 506 |
| VNDA@2006-04-12 | VNDA | -0.664% | 137.3% | 1764 |
| AMGN@2004-01-02 | AMGN | -0.652% | 134.7% | 1999 |
| BPMC@2015-04-30 | BPMC | -0.605% | 125.1% | 418 |
| VVUS@2004-01-02 | VVUS | -0.593% | 122.5% | 400 |
| ESPR@2013-06-26 | ESPR | 0.559% | -115.6% | 1502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.20552 | 56.9% | 11.7032% | -242.1% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.13483 | 25.4% | 3.4194% | -70.7% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.16057 | -20.3% | 3.2598% | -67.4% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.24276 | -12.4% | -3.0200% | 62.5% |  |
| 2012-07-23 | VVUS@2004-01-02 | VVUS | 0.41361 | -7.3% | -3.0064% | 62.2% |  |
| 2014-02-07 | VNDA@2006-04-12 | VNDA | -0.35593 | 8.2% | -2.9152% | 60.3% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.30526 | -9.4% | -2.8809% | 59.6% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.15394 | -18.5% | 2.8507% | -59.0% |  |
| 2017-12-05 | HRTX@2014-01-23 | HRTX | -0.28907 | -9.6% | 2.7811% | -57.5% |  |
| 2021-01-27 | AUPH@2014-09-02 | AUPH | 0.30977 | -8.9% | -2.7602% | 57.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.91 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **75,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
