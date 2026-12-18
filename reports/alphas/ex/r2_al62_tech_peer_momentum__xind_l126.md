# r2_al62_tech_peer_momentum__xind_l126

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 126 sessions, peers outside own 2-digit SIC.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.50 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 52% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.34% / -0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.39 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.40 | 0.27 |
| residual Sharpe after momentum and reversal | 0.50 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.34 |
| rank IC x 100 | 0.10 | 0.03 |
| IC t-stat | 0.82 | 0.26 |
| P&L t-stat, gross, unsmoothed | 1.32 | 0.90 |
| Sharpe, gross, best-net half-life | 0.59 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.19 |
| best-net half-life | 40 | 60 |
| style R² | 0.20 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.59 | **0.50** | 0.22 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.40 | 0.38 | 0.18 | -0.07 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.22 | -0.07 | 0.01 | 0.06 | 0.39 | 0.02 | 0.20 | 0.00 | -0.20 | -0.22 | -0.23 | -0.22 | 0.18 | 0.20 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.40 | -0.97% | 1.70% | 13.5% |
| 2 | 0.00 | 0.43 | 0.01% | 0.80% | 6.4% |
| 5 | 0.13 | 0.47 | 0.33% | 0.58% | 4.6% |
| 10 | 0.22 | 0.51 | 0.53% | 0.47% | 3.7% |
| 20 | 0.28 | 0.54 | 0.67% | 0.40% | 3.2% |
| 40 | 0.35 | 0.59 | 0.86% | 0.36% | 2.8% |
| 60 | 0.34 | 0.58 | 0.86% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.13 | 0.13 | 0.11 | 0.11 | 0.14 | 0.17 | 0.17 | 0.14 | 0.14 | 0.13 | 0.14 | 0.16 | 0.17 | 0.17 | 0.18 | 0.17 | 0.20 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.71 | 0.40 | 0.11 | -0.92 | 0.71 | 0.40 |
| 2013 | 0.27 | 1.22 | 0.96 | 1.48 | 0.72 | 1.22 | 0.96 |
| 2014 | -0.13 | 0.35 | 0.11 | 0.72 | -0.03 | 0.35 | 0.11 |
| 2015 | 0.88 | 1.55 | 1.36 | 1.57 | 0.92 | 1.55 | 1.36 |
| 2016 | -0.34 | -0.35 | -0.62 | -0.49 | -1.39 | -0.35 | -0.62 |
| 2017 | -0.21 | 0.79 | 0.52 | -1.17 | -2.23 | 0.79 | 0.52 |
| 2018 | 0.63 | 1.60 | 1.35 | 1.36 | 0.59 | 1.60 | 1.35 |
| 2019 | 0.07 | -0.72 | -1.00 | -0.27 | -1.22 | -0.72 | -1.00 |
| 2020 | -0.19 | -0.29 | -0.51 | -0.09 | -0.60 | -0.29 | -0.51 |
| 2021 | -0.09 | 1.15 | 0.88 | 0.37 | -0.57 | 1.15 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.59

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.34% against 1.46%).
- Against the market: long side 2.34% a year (Sharpe 0.83), short side -0.90% (Sharpe -0.41; positive = its names lagged the market); long share 162%. Raw: long 10.22%, short -8.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.81% | 0.67 | 0.25 |
| mid | -22% | -0.32% | -0.24 | 0.30 |
| high | 67% | 0.98% | 0.77 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.136% | 9.3% | 2434 |
| TSLA@2010-06-29 | TSLA | 0.122% | 8.3% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.092% | 6.3% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.088% | 6.0% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.084% | 5.7% | 1424 |
| ASTE@2004-01-02 | ASTE | 0.081% | 5.5% | 2517 |
| PAMT@2012-03-22 | HEAR | -0.078% | -5.3% | 647 |
| AVAV@2007-01-23 | AVAV | 0.077% | 5.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.077% | 5.3% | 1532 |
| KLIC@2004-01-02 | KLIC | 0.076% | 5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00356 | 295.4% | 1.0517% | 7.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00384 | 120.1% | -0.4617% | -3.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00469 | 83.4% | -0.3914% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00419 | 87.7% | -0.3678% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00209 | 168.1% | -0.3519% | -2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00384 | 87.3% | 0.3348% | 2.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00688 | -48.0% | -0.3301% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00141 | 230.9% | 0.3267% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00178 | 172.2% | 0.3070% | 2.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00314 | 92.8% | -0.2909% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.83% against 0.99%).
- Against the market: long side 1.99% a year (Sharpe 0.70), short side -1.00% (Sharpe -0.45; positive = its names lagged the market); long share 200%. Raw: long 9.85%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.55% | 0.49 | 0.25 |
| mid | -38% | -0.38% | -0.27 | 0.30 |
| high | 83% | 0.82% | 0.66 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.137% | 13.8% | 2434 |
| SPWRA@2008-09-30 | SPWR | 0.107% | 10.9% | 2331 |
| AVAV@2007-01-23 | AVAV | 0.106% | 10.7% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.091% | -9.2% | 2495 |
| TSLA@2010-06-29 | TSLA | 0.086% | 8.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.080% | 8.1% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.079% | 8.0% | 2517 |
| ITEK@2015-02-18 | RCKT | -0.073% | -7.4% | 483 |
| SSYS@2004-01-02 | SSYS | 0.066% | 6.7% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.062% | 6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00477 | 295.4% | 1.4081% | 14.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00202 | 230.9% | 0.4663% | 4.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00514 | 83.4% | -0.4286% | -4.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00283 | 120.1% | -0.3394% | -3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00256 | 130.4% | -0.3343% | -3.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00352 | 87.7% | -0.3090% | -3.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00601 | -48.0% | -0.2887% | -2.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00309 | 87.3% | 0.2700% | 2.7% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00369 | 72.9% | 0.2690% | 2.7% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00363 | -68.8% | -0.2498% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.03 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **57,934**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
