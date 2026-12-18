# r2_al62_tech_peer_momentum__1530

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21 sessions ending at 15:30 of t (rows t-20 .. t-1 plus the partial day), all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 14% / 42% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.16 |
| residual Sharpe after momentum and reversal | 0.52 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.28 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.17 | -0.53 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.55 |
| Sharpe, gross, best-net half-life | 0.59 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.52** | 0.25 | -0.04 | 0.16 |
| unsmoothed (h0) | 0.22 | 0.37 | 0.04 | -0.15 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.14 | -0.02 | 0.03 | -0.01 | 0.37 | 0.05 | 0.16 | 0.09 | -0.18 | -0.19 | -0.23 | -0.19 | 0.17 | 0.19 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.22 | -3.51% | 3.83% | 30.4% |
| 2 | -0.79 | 0.00 | -2.04% | 1.80% | 14.3% |
| 5 | -0.57 | 0.03 | -1.49% | 1.30% | 10.4% |
| 10 | -0.30 | 0.19 | -0.79% | 1.04% | 8.2% |
| 20 | 0.01 | 0.40 | 0.02% | 0.82% | 6.5% |
| 40 | 0.23 | 0.56 | 0.65% | 0.66% | 5.2% |
| 60 | 0.29 | 0.59 | 0.84% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.07 | -0.09 | -0.12 | -0.11 | -0.13 | -0.11 | -0.07 | -0.08 | -0.05 | -0.04 | -0.05 | 0.03 | 0.13 | 0.21 | 0.22 | 0.21 | 0.21 | 0.18 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.41 | 0.05 | 0.58 | -1.34 | 0.41 | 0.05 |
| 2013 | 0.42 | 2.67 | 2.31 | 2.58 | 0.45 | 2.67 | 2.31 |
| 2014 | 0.39 | 0.61 | 0.33 | 1.86 | 0.29 | 0.61 | 0.33 |
| 2015 | -0.02 | 1.13 | 0.89 | 0.12 | -1.40 | 1.13 | 0.89 |
| 2016 | -0.87 | -1.44 | -1.80 | -1.73 | -3.24 | -1.44 | -1.80 |
| 2017 | 0.05 | -0.16 | -0.49 | 0.55 | -1.26 | -0.16 | -0.49 |
| 2018 | 0.21 | 0.94 | 0.64 | -0.15 | -1.94 | 0.94 | 0.64 |
| 2019 | -0.25 | 0.25 | -0.12 | 0.29 | -1.35 | 0.25 | -0.12 |
| 2020 | -0.29 | 0.65 | 0.44 | -0.13 | -1.21 | 0.65 | 0.44 |
| 2021 | -0.16 | 0.96 | 0.68 | -0.74 | -2.35 | 0.96 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.31% against 1.67%).
- Against the market: long side 2.23% a year (Sharpe 0.69), short side -0.58% (Sharpe -0.24; positive = its names lagged the market); long share 135%. Raw: long 10.10%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.96% | 0.68 | 0.27 |
| mid | -5% | -0.08% | -0.05 | 0.30 |
| high | 47% | 0.79% | 0.57 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.138% | 8.3% | 1911 |
| TROX@2012-06-18 | TROX | 0.134% | 8.0% | 1342 |
| ICPT@2012-10-11 | ICPT | 0.133% | 7.9% | 2014 |
| SPWRA@2008-09-30 | SPWR | 0.131% | 7.8% | 2331 |
| DVAX@2004-02-19 | DVAX | -0.105% | -6.3% | 1029 |
| MODI@2004-01-02 | MOD | 0.100% | 6.0% | 2025 |
| TDSC@2004-01-02 | DDD | 0.090% | 5.4% | 2434 |
| MRNA@2018-12-07 | MRNA | 0.084% | 5.0% | 525 |
| ARVN@2018-09-27 | ARVN | -0.082% | -4.9% | 336 |
| IDIX@2004-07-22 |  | 0.075% | 4.5% | 229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00493 | 295.4% | 1.4564% | 8.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00449 | 230.9% | 1.0359% | 6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00465 | 140.1% | 0.6517% | 3.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00362 | 168.1% | 0.6085% | 3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00214 | 281.1% | 0.6022% | 3.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00709 | 72.7% | -0.5151% | -3.1% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00995 | -48.4% | -0.4819% | -2.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00492 | 95.1% | -0.4674% | -2.8% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00584 | -69.4% | 0.4054% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00217 | 171.6% | -0.3732% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: 183% of the gross P&L (12% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.26% against 0.57%).
- Against the market: long side 1.64% a year (Sharpe 0.57), short side -1.06% (Sharpe -0.40; positive = its names lagged the market); long share 282%. Raw: long 9.49%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.23% | 0.19 | 0.25 |
| mid | 68% | 0.38% | 0.28 | 0.30 |
| high | -8% | -0.05% | -0.04 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.198% | 34.9% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.170% | 30.0% | 2014 |
| SGMS@2004-01-02 | SGMS | -0.127% | -22.3% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.125% | 22.0% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.091% | 16.0% | 735 |
| MGNX@2013-10-10 | MGNX | 0.086% | 15.1% | 1742 |
| NVAX@2004-01-02 | NVAX | 0.082% | 14.5% | 924 |
| QDEL@2004-01-02 | QDEL | -0.077% | -13.6% | 2495 |
| SABR@2014-04-17 | SABR | -0.075% | -13.2% | 1050 |
| PTLA@2013-05-22 |  | -0.070% | -12.3% | 1446 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00460 | 295.4% | 1.3589% | 24.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00245 | 281.1% | 0.6895% | 12.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00207 | 230.9% | 0.4772% | 8.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00367 | 120.1% | 0.4406% | 7.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00217 | 193.5% | 0.4195% | 7.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00307 | 119.6% | -0.3669% | -6.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00301 | 112.2% | -0.3376% | -6.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00372 | 78.7% | -0.2931% | -5.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00206 | 140.1% | 0.2888% | 5.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00383 | 73.9% | -0.2832% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.12 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **55,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
