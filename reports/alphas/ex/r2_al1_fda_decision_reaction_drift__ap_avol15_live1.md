# r2_al1_fda_decision_reaction_drift__ap_avol15_live1

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; approvals only, reactions with at least 1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20, scored on every session with a live event.

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.08 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.06 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 33% / -171% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | -0.01 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | -0.01 |
| residual Sharpe after momentum and reversal | 0.08 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.12 |
| rank IC x 100 | 0.29 | 0.62 |
| IC t-stat | 0.77 | 1.49 |
| P&L t-stat, gross, unsmoothed | -0.00 | -0.04 |
| Sharpe, gross, best-net half-life | 0.13 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.13 |
| best-net half-life | 20 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.13 | **0.08** | 0.04 | 0.10 | 0.00 |
| unsmoothed (h0) | -0.00 | -0.06 | 0.05 | 0.16 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.05 | 0.03 | 0.02 | -0.00 | 0.00 | -0.04 | 0.00 | 0.06 | -0.00 | 0.03 | 0.04 | 0.03 | -0.00 | 0.01 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | -0.00 | -2.00% | 1.80% | 14.3% |
| 2 | -0.15 | 0.02 | -1.42% | 1.40% | 11.1% |
| 5 | -0.25 | -0.10 | -2.35% | 1.15% | 9.2% |
| 10 | -0.26 | -0.12 | -2.25% | 0.94% | 7.5% |
| 20 | 0.01 | 0.13 | 0.06% | 0.76% | 6.0% |
| 40 | -0.02 | 0.10 | -0.15% | 0.61% | 4.8% |
| 60 | -0.10 | 0.03 | -0.65% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.24 | 0.41 | 0.37 | 0.22 | 0.42 | 0.41 | 0.65 | 0.62 | 0.83 | 0.77 | 0.61 | 0.90 | 1.05 | 0.93 | 0.88 | 0.96 | 0.87 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.70 | 0.58 | 0.48 | -0.58 | -0.77 | 0.58 | 0.48 |
| 2013 | -1.14 | -0.01 | -0.15 | 0.07 | -0.13 | -0.01 | -0.15 |
| 2014 | 0.04 | -0.63 | -0.74 | -2.28 | -2.52 | -0.63 | -0.74 |
| 2015 | 0.93 | 0.54 | 0.35 | -0.67 | -1.00 | 0.54 | 0.35 |
| 2016 | 3.42 | -0.76 | -0.88 | 1.34 | 1.11 | -0.76 | -0.88 |
| 2017 | -0.22 | -0.35 | -0.51 | 1.16 | 0.92 | -0.35 | -0.51 |
| 2018 | -0.65 | -0.24 | -0.37 | -0.73 | -0.98 | -0.24 | -0.37 |
| 2019 | 0.08 | 0.97 | 0.87 | 1.26 | 1.14 | 0.97 | 0.87 |
| 2020 | 1.03 | 0.80 | 0.69 | -0.33 | -0.57 | 0.80 | 0.69 |
| 2021 | -2.21 | -0.14 | -0.28 | -0.71 | -0.91 | -0.14 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.13

- Top 1% of name-days: 33% of the gross P&L (33% of the absolute contributions); top 10 names: -171%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.45% against 1.06%).
- Against the market: long side 0.17% a year (Sharpe 0.02), short side 0.83% (Sharpe 0.09; positive = its names lagged the market); long share 17%. Raw: long 7.76%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 1.50% | 0.41 | 0.16 |
| mid | -90% | -0.95% | -0.23 | 0.19 |
| high | 48% | 0.51% | 0.07 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 1.204% | 113.2% | 1009 |
| AVII@2004-01-02 | SRPT | -1.055% | -99.2% | 2277 |
| BIIB@2004-01-02 | BIIB | 0.700% | 65.9% | 2465 |
| JNJ@2004-01-02 | JNJ | -0.604% | -56.8% | 2465 |
| HRTX@2014-01-23 | HRTX | -0.594% | -55.9% | 1601 |
| EXEL@2004-01-02 | EXEL | 0.571% | 53.7% | 1631 |
| ANAC@2010-11-24 |  | -0.537% | -50.6% | 501 |
| MNKD@2004-07-28 | MNKD | -0.504% | -47.4% | 446 |
| GILD@2004-01-02 | GILD | -0.504% | -47.4% | 2465 |
| ALXN@2004-01-02 |  | -0.498% | -46.9% | 2359 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.17065 | 56.9% | 9.7179% | 91.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.14243 | -34.0% | 4.8398% | 45.6% |  |
| 2012-07-19 | VVUS@2004-01-02 | VVUS | -0.39886 | -11.1% | 4.4356% | 41.8% |  |
| 2012-07-18 | VVUS@2004-01-02 | VVUS | -0.40097 | 9.6% | -3.8474% | -36.2% |  |
| 2012-07-17 | VVUS@2004-01-02 | VVUS | -0.40615 | -7.8% | 3.1750% | 29.9% |  |
| 2012-06-27 | VVUS@2004-01-02 | VVUS | -0.41320 | 7.4% | -3.0376% | -28.6% |  |
| 2012-05-11 | VVUS@2004-01-02 | VVUS | -0.29401 | 8.9% | -2.6045% | -24.5% |  |
| 2016-11-09 | VRTX@2004-01-02 | VRTX | -0.20931 | 11.9% | -2.4944% | -23.5% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.07972 | 29.2% | 2.3282% | 21.9% |  |
| 2012-07-16 | VVUS@2004-01-02 | VVUS | -0.40711 | 5.7% | -2.3159% | -21.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: 20450% of the gross P&L (41% of the absolute contributions); top 10 names: -11408%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.72% against -0.01%).
- Against the market: long side -1.30% a year (Sharpe -0.13), short side 1.25% (Sharpe 0.15; positive = its names lagged the market); long share 2579%. Raw: long 3.46%, short -3.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11661% | 0.58% | 0.13 | 0.14 |
| mid | 30088% | -1.51% | -0.30 | 0.15 |
| high | -18326% | 0.92% | 0.11 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARRY@2004-01-02 |  | 2.206% | -44074.9% | 893 |
| VRTX@2004-01-02 | VRTX | 0.979% | -19564.6% | 1985 |
| BMY@2004-01-02 | BMY | 0.755% | -15087.5% | 1985 |
| GILD@2004-01-02 | GILD | -0.735% | 14693.9% | 1985 |
| PRTK@2014-10-31 | PRTK | -0.697% | 13936.5% | 506 |
| AMGN@2004-01-02 | AMGN | -0.652% | 13030.0% | 1985 |
| VNDA@2006-04-12 | VNDA | -0.642% | 12834.2% | 1750 |
| BPMC@2015-04-30 | BPMC | -0.605% | 12094.2% | 418 |
| VVUS@2004-01-02 | VVUS | -0.596% | 11919.3% | 400 |
| ESPR@2013-06-26 | ESPR | 0.560% | -11189.4% | 1488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.29762 | 56.9% | 16.9478% | -33908.8% |  |
| 2019-06-25 | WPI@2004-01-02 | AGN | 0.16622 | 25.4% | 4.2156% | -8434.4% |  |
| 2020-03-16 | ESPR@2013-06-26 | ESPR | -0.16057 | -20.3% | 3.2598% | -6522.2% |  |
| 2020-01-22 | BPMC@2015-04-30 | BPMC | 0.24276 | -12.4% | -3.0200% | 6042.4% |  |
| 2012-07-23 | VVUS@2004-01-02 | VVUS | 0.41361 | -7.3% | -3.0064% | 6015.1% |  |
| 2014-02-07 | VNDA@2006-04-12 | VNDA | -0.35593 | 8.2% | -2.9152% | 5832.7% |  |
| 2020-12-03 | RYTM@2017-10-05 | RYTM | 0.30526 | -9.4% | -2.8809% | 5764.0% |  |
| 2020-03-12 | ESPR@2013-06-26 | ESPR | -0.15394 | -18.5% | 2.8507% | -5703.6% |  |
| 2017-12-05 | HRTX@2014-01-23 | HRTX | -0.28907 | -9.6% | 2.7811% | -5564.4% |  |
| 2021-01-27 | AUPH@2014-09-02 | AUPH | 0.30977 | -8.9% | -2.7602% | 5522.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.86 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **18,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
