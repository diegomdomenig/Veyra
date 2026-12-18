# r2_al62_tech_peer_momentum__xind_focus

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC, times the company's technology focus.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 14% / 41% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / -0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.05 |
| residual Sharpe after momentum and reversal | 0.46 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.37 |
| rank IC x 100 | 0.00 | -0.03 |
| IC t-stat | 0.04 | -0.21 |
| P&L t-stat, gross, unsmoothed | -0.13 | -0.17 |
| Sharpe, gross, best-net half-life | 0.52 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.46** | 0.21 | -0.04 | 0.14 |
| unsmoothed (h0) | -0.04 | 0.10 | 0.04 | -0.14 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.13 | -0.03 | 0.01 | -0.01 | 0.35 | 0.04 | 0.16 | 0.07 | -0.16 | -0.16 | -0.17 | -0.17 | 0.13 | 0.15 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | -0.04 | -4.28% | 3.94% | 31.3% |
| 2 | -1.06 | -0.19 | -2.55% | 1.83% | 14.5% |
| 5 | -0.75 | -0.09 | -1.79% | 1.32% | 10.5% |
| 10 | -0.40 | 0.14 | -0.96% | 1.05% | 8.3% |
| 20 | -0.07 | 0.36 | -0.18% | 0.83% | 6.6% |
| 40 | 0.15 | 0.50 | 0.38% | 0.66% | 5.3% |
| 60 | 0.20 | 0.52 | 0.54% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.05 | -0.04 | -0.03 | -0.08 | -0.08 | -0.07 | -0.06 | -0.04 | -0.09 | -0.06 | 0.00 | 0.10 | 0.19 | 0.12 | 0.12 | 0.19 | 0.21 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.30 | -0.71 | -0.53 | -2.55 | -0.30 | -0.71 |
| 2013 | 0.47 | 2.12 | 1.76 | 2.22 | -0.00 | 2.12 | 1.76 |
| 2014 | 0.30 | 0.81 | 0.54 | 1.42 | -0.24 | 0.81 | 0.54 |
| 2015 | -0.21 | 0.88 | 0.61 | -1.00 | -2.80 | 0.88 | 0.61 |
| 2016 | -0.75 | -1.15 | -1.49 | -1.86 | -3.48 | -1.15 | -1.49 |
| 2017 | 0.13 | -0.15 | -0.52 | 0.14 | -1.80 | -0.15 | -0.52 |
| 2018 | 0.35 | 1.19 | 0.88 | 0.57 | -1.31 | 1.19 | 0.88 |
| 2019 | 0.18 | 0.84 | 0.47 | 0.73 | -1.09 | 0.84 | 0.47 |
| 2020 | -0.31 | 0.33 | 0.07 | -0.40 | -1.66 | 0.33 | 0.07 |
| 2021 | -0.10 | 0.72 | 0.38 | -0.86 | -2.67 | 0.72 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 25% of the gross P&L (14% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.13% against 1.38%).
- Against the market: long side 2.18% a year (Sharpe 0.74), short side -0.81% (Sharpe -0.35; positive = its names lagged the market); long share 159%. Raw: long 10.05%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.69% | 0.53 | 0.27 |
| mid | -16% | -0.22% | -0.14 | 0.30 |
| high | 66% | 0.91% | 0.69 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.139% | 10.0% | 1911 |
| TDSC@2004-01-02 | DDD | 0.096% | 7.0% | 2434 |
| ASTE@2004-01-02 | ASTE | 0.085% | 6.1% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.084% | 6.1% | 2517 |
| RNG@2013-09-27 | RNG | -0.083% | -6.0% | 1616 |
| GPRO@2014-06-26 | GPRO | 0.081% | 5.9% | 1244 |
| AMBA@2012-10-10 | AMBA | 0.081% | 5.8% | 2078 |
| SAGE@2014-07-18 | SAGE | 0.080% | 5.8% | 1090 |
| SPWRA@2008-09-30 | SPWR | 0.080% | 5.8% | 2331 |
| PACB@2010-10-27 | PACB | -0.079% | -5.7% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00677 | 295.4% | 2.0003% | 14.5% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01441 | -48.4% | -0.6981% | -5.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00676 | 70.0% | 0.4736% | 3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00683 | 68.6% | 0.4689% | 3.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00520 | 86.9% | 0.4514% | 3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00186 | 230.9% | 0.4287% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00322 | 130.4% | -0.4206% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00272 | 145.0% | -0.3943% | -2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00326 | 120.1% | -0.3913% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00273 | 140.1% | -0.3824% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: -245% of the gross P&L (12% of the absolute contributions); top 10 names: -413%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.23% against -0.09%).
- Against the market: long side 1.55% a year (Sharpe 0.57), short side -1.62% (Sharpe -0.66; positive = its names lagged the market); long share -2351%. Raw: long 9.40%, short -9.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -438% | 0.41% | 0.34 | 0.25 |
| mid | 220% | -0.20% | -0.15 | 0.30 |
| high | 318% | -0.29% | -0.24 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.200% | -216.1% | 1911 |
| SGMS@2004-01-02 | SGMS | -0.125% | 134.7% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.110% | -118.3% | 2517 |
| SABR@2014-04-17 | SABR | -0.091% | 98.7% | 1050 |
| ICPT@2012-10-11 | ICPT | 0.076% | -82.6% | 2014 |
| QDEL@2004-01-02 | QDEL | -0.075% | 81.3% | 2495 |
| ARWR@2004-09-03 | ARWR | 0.075% | -80.5% | 1326 |
| GTI@2004-01-02 |  | 0.073% | -79.1% | 712 |
| ZAGG@2009-11-10 | ZAGG | 0.070% | -75.6% | 856 |
| TDSC@2004-01-02 | DDD | 0.069% | -75.0% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00480 | 295.4% | 1.4193% | -153.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00352 | 168.1% | 0.5913% | -64.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00183 | 281.1% | 0.5151% | -55.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00411 | 120.1% | 0.4931% | -53.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00450 | 92.8% | -0.4175% | 45.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00588 | 70.0% | 0.4117% | -44.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00320 | 112.2% | -0.3590% | 38.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00153 | 230.9% | 0.3525% | -38.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00702 | -48.0% | -0.3369% | 36.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00620 | 51.9% | -0.3214% | 34.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.08 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **59,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
