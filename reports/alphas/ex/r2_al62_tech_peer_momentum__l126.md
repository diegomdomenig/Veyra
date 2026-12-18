# r2_al62_tech_peer_momentum__l126

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 126 sessions, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.61 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.65 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 45% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.31% / -0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.41 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.53 | 0.29 |
| residual Sharpe after momentum and reversal | 0.61 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.37 |
| rank IC x 100 | 0.18 | 0.05 |
| IC t-stat | 1.46 | 0.38 |
| P&L t-stat, gross, unsmoothed | 1.75 | 0.95 |
| Sharpe, gross, best-net half-life | 0.67 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.26 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.61** | 0.26 | -0.04 | 0.21 |
| unsmoothed (h0) | 0.53 | 0.52 | 0.22 | -0.08 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.23 | -0.04 | 0.02 | 0.03 | 0.42 | 0.05 | 0.18 | 0.05 | -0.22 | -0.23 | -0.29 | -0.24 | 0.22 | 0.26 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.53 | -0.49% | 1.66% | 13.2% |
| 2 | 0.17 | 0.55 | 0.44% | 0.79% | 6.3% |
| 5 | 0.29 | 0.60 | 0.77% | 0.57% | 4.5% |
| 10 | 0.38 | 0.65 | 1.01% | 0.47% | 3.7% |
| 20 | 0.42 | 0.67 | 1.12% | 0.40% | 3.2% |
| 40 | 0.38 | 0.61 | 1.01% | 0.35% | 2.8% |
| 60 | 0.34 | 0.55 | 0.90% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.20 | 0.22 | 0.18 | 0.20 | 0.23 | 0.26 | 0.27 | 0.24 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.24 | 0.24 | 0.24 | 0.25 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.27 | -0.07 | 0.32 | -0.75 | 0.27 | -0.07 |
| 2013 | 0.33 | 2.09 | 1.82 | 2.02 | 1.19 | 2.09 | 1.82 |
| 2014 | 0.05 | 0.33 | 0.06 | 0.75 | -0.02 | 0.33 | 0.06 |
| 2015 | 0.70 | 1.16 | 0.97 | 1.16 | 0.55 | 1.16 | 0.97 |
| 2016 | -0.31 | -0.25 | -0.57 | -1.04 | -1.92 | -0.25 | -0.57 |
| 2017 | -0.12 | -0.01 | -0.29 | -0.89 | -1.84 | -0.01 | -0.29 |
| 2018 | 0.70 | 1.23 | 0.98 | 1.23 | 0.51 | 1.23 | 0.98 |
| 2019 | -0.12 | 0.22 | -0.08 | 0.11 | -0.82 | 0.22 | -0.08 |
| 2020 | 0.29 | 0.47 | 0.30 | 0.72 | 0.33 | 0.47 | 0.30 |
| 2021 | 0.17 | 1.14 | 0.90 | 0.71 | 0.00 | 1.14 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.67% against 1.77%).
- Against the market: long side 2.31% a year (Sharpe 0.75), short side -0.56% (Sharpe -0.25; positive = its names lagged the market); long share 132%. Raw: long 10.19%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.12% | 0.89 | 0.25 |
| mid | -9% | -0.16% | -0.13 | 0.30 |
| high | 46% | 0.81% | 0.61 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.150% | 8.5% | 2434 |
| TROX@2012-06-18 | TROX | 0.148% | 8.3% | 1342 |
| SPWRA@2008-09-30 | SPWR | 0.102% | 5.8% | 2331 |
| TSLA@2010-06-29 | TSLA | 0.097% | 5.5% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.092% | -5.2% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.084% | 4.7% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.082% | 4.7% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.076% | 4.3% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.075% | 4.2% | 2517 |
| BRKS@2004-01-02 | AZTA | 0.071% | 4.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00363 | 168.1% | 0.6096% | 3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00201 | 230.9% | 0.4632% | 2.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00369 | 119.6% | -0.4414% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00249 | 171.6% | -0.4272% | -2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00276 | 140.1% | -0.3870% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00393 | 98.0% | 0.3846% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00196 | 193.5% | 0.3801% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00176 | 199.7% | -0.3511% | -2.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00350 | 95.1% | -0.3330% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00196 | 145.0% | -0.2843% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.34% against 1.42%).
- Against the market: long side 2.06% a year (Sharpe 0.67), short side -0.65% (Sharpe -0.28; positive = its names lagged the market); long share 146%. Raw: long 9.93%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.70% | 0.57 | 0.25 |
| mid | -3% | -0.04% | -0.03 | 0.30 |
| high | 54% | 0.76% | 0.57 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.136% | 9.6% | 2434 |
| TROX@2012-06-18 | TROX | 0.121% | 8.5% | 1342 |
| AVAV@2007-01-23 | AVAV | 0.102% | 7.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.092% | 6.5% | 2331 |
| QDEL@2004-01-02 | QDEL | -0.087% | -6.1% | 2495 |
| PBYI@2012-10-19 | PBYI | 0.082% | 5.8% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.075% | 5.3% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.068% | 4.8% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.066% | 4.7% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.063% | 4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00262 | 295.4% | 0.7754% | 5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00323 | 168.1% | 0.5434% | 3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00194 | 230.9% | 0.4489% | 3.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00355 | 119.6% | -0.4250% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00185 | 171.6% | -0.3173% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3158% | 2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00217 | 140.1% | -0.3039% | -2.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00318 | 95.1% | -0.3019% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00307 | 98.0% | 0.3010% | 2.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00334 | 88.3% | -0.2950% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.15 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **57,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
