# r2_al62_tech_peer_momentum__l126_skip21_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; rows t-126 .. t-22 (the latest month left out), all peers, residual on the company's own sum over the same rows.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.55 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 36% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / -1.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.28 |
| best-gross half-life | 5 | 20 |
| Sharpe, gross, unsmoothed | 0.40 | 0.21 |
| residual Sharpe after momentum and reversal | 0.44 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.31 |
| rank IC x 100 | 0.10 | 0.01 |
| IC t-stat | 0.90 | 0.06 |
| P&L t-stat, gross, unsmoothed | 1.38 | 0.69 |
| Sharpe, gross, best-net half-life | 0.46 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.02 |
| best-net half-life | 20 | 40 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.47 | **0.44** | 0.12 | -0.04 | 0.06 |
| unsmoothed (h0) | 0.40 | 0.38 | 0.12 | -0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | 0.18 | -0.04 | 0.02 | 0.02 | 0.23 | 0.05 | 0.12 | -0.03 | -0.16 | -0.16 | -0.23 | -0.18 | 0.17 | 0.12 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.40 | -1.11% | 1.80% | 14.3% |
| 2 | -0.00 | 0.47 | -0.01% | 0.85% | 6.7% |
| 5 | 0.10 | 0.47 | 0.23% | 0.61% | 4.8% |
| 10 | 0.14 | 0.46 | 0.34% | 0.50% | 3.9% |
| 20 | 0.17 | 0.46 | 0.40% | 0.42% | 3.3% |
| 40 | 0.14 | 0.40 | 0.32% | 0.37% | 3.0% |
| 60 | 0.10 | 0.35 | 0.24% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.15 | 0.16 | 0.16 | 0.16 | 0.18 | 0.20 | 0.21 | 0.18 | 0.18 | 0.15 | 0.11 | 0.09 | 0.08 | 0.08 | 0.09 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.19 | -0.23 | 0.24 | -0.80 | 0.14 | -0.16 |
| 2013 | 0.04 | 1.21 | 0.79 | 1.00 | 0.01 | 1.21 | 0.89 |
| 2014 | -0.12 | 0.12 | -0.28 | 0.30 | -0.63 | -0.04 | -0.37 |
| 2015 | 0.47 | 0.96 | 0.66 | 0.74 | 0.02 | 1.15 | 0.91 |
| 2016 | 0.04 | -0.23 | -0.68 | 0.24 | -0.82 | 0.17 | -0.19 |
| 2017 | -0.07 | -0.53 | -0.97 | -0.71 | -1.83 | -0.19 | -0.51 |
| 2018 | 0.46 | 1.10 | 0.75 | 0.83 | -0.02 | 1.03 | 0.76 |
| 2019 | 0.06 | 0.36 | -0.07 | 0.05 | -0.96 | 0.32 | -0.00 |
| 2020 | 0.02 | 0.37 | 0.09 | 0.49 | -0.12 | 0.04 | -0.21 |
| 2021 | 0.12 | 0.88 | 0.54 | 0.59 | -0.19 | 0.70 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.47

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.23% against 1.09%).
- Against the market: long side 2.12% a year (Sharpe 0.73), short side -1.07% (Sharpe -0.45; positive = its names lagged the market); long share 202%. Raw: long 10.00%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.95% | 0.77 | 0.25 |
| mid | -46% | -0.50% | -0.39 | 0.31 |
| high | 58% | 0.63% | 0.53 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.131% | 12.1% | 1342 |
| TDSC@2004-01-02 | DDD | 0.112% | 10.3% | 2434 |
| AVII@2004-01-02 | SRPT | -0.096% | -8.8% | 2328 |
| AVAV@2007-01-23 | AVAV | 0.087% | 8.0% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.083% | 7.7% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.078% | 7.2% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.077% | -7.1% | 2505 |
| SPWRA@2008-09-30 | SPWR | 0.071% | 6.6% | 2331 |
| BRKS@2004-01-02 | AZTA | 0.068% | 6.3% | 2517 |
| INFN@2007-06-07 | INFN | -0.068% | -6.2% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00581 | 199.7% | -1.1595% | -10.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00338 | 168.1% | 0.5682% | 5.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00319 | 140.1% | -0.4467% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00171 | 230.9% | 0.3950% | 3.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00228 | 172.2% | -0.3928% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00318 | 119.6% | -0.3801% | -3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00221 | 145.0% | -0.3208% | -3.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00309 | 95.1% | -0.2939% | -2.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00345 | 84.4% | 0.2910% | 2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00291 | 98.0% | 0.2853% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.08% against 0.94%).
- Against the market: long side 2.00% a year (Sharpe 0.69), short side -1.09% (Sharpe -0.46; positive = its names lagged the market); long share 221%. Raw: long 9.88%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.79% | 0.65 | 0.25 |
| mid | -50% | -0.47% | -0.36 | 0.30 |
| high | 66% | 0.62% | 0.52 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.127% | 13.5% | 1342 |
| AVII@2004-01-02 | SRPT | -0.113% | -12.0% | 2328 |
| TDSC@2004-01-02 | DDD | 0.107% | 11.4% | 2434 |
| ITCI@2014-01-31 | ITCI | -0.093% | -9.9% | 1595 |
| AVAV@2007-01-23 | AVAV | 0.089% | 9.4% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.079% | 8.4% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.077% | 8.2% | 2517 |
| VECO@2004-01-02 | VECO | 0.071% | 7.6% | 2517 |
| WATT@2014-03-28 | WATT | 0.067% | 7.1% | 669 |
| INFN@2007-06-07 | INFN | -0.066% | -7.0% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00622 | 199.7% | -1.2430% | -13.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00208 | 295.4% | 0.6159% | 6.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00337 | 168.1% | 0.5669% | 6.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00236 | 172.2% | -0.4070% | -4.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00285 | 140.1% | -0.3995% | -4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00314 | 119.6% | -0.3750% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00160 | 230.9% | 0.3693% | 3.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00188 | 193.5% | -0.3642% | -3.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00352 | 88.3% | -0.3113% | -3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00318 | 95.1% | -0.3024% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.03 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **58,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
