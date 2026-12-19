# r2_in61_gift_family_transfer__prompt

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only events whose earliest trade date is at most 5 sessions before E (prompt reports, variant d).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 471% / 33% / 170% |
| rank IC (1 session ahead), mean | -0.0077 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.83 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.29 |
| residual Sharpe after momentum and reversal | 0.54 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.55 |
| rank IC x 100 | -0.77 | -0.39 |
| IC t-stat | -3.83 | -2.54 |
| P&L t-stat, gross, unsmoothed | 1.28 | 0.93 |
| Sharpe, gross, best-net half-life | 0.63 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.54** | 0.08 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.41 | 0.34 | 0.08 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.09 | -0.02 | 0.02 | -0.02 | 0.17 | -0.04 | 0.17 | 0.03 | -0.14 | -0.10 | -0.13 | -0.10 | 0.14 | 0.07 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.41 | 0.12% | 0.60% | 4.8% |
| 2 | 0.07 | 0.37 | 0.17% | 0.46% | 3.7% |
| 5 | 0.08 | 0.36 | 0.20% | 0.41% | 3.3% |
| 10 | 0.08 | 0.33 | 0.18% | 0.35% | 2.8% |
| 20 | 0.09 | 0.34 | 0.19% | 0.32% | 2.5% |
| 40 | 0.31 | 0.57 | 0.65% | 0.29% | 2.3% |
| 60 | 0.37 | 0.63 | 0.72% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.77 | -0.79 | -0.81 | -0.83 | -0.82 | -0.79 | -0.78 | -0.77 | -0.81 | -0.84 | -0.84 | -0.85 | -0.86 | -0.85 | -0.84 | -0.83 | -0.85 | -0.86 | -0.85 | -0.85 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.45 | 0.15 | 1.33 | 0.97 | 0.45 | 0.15 |
| 2013 | -0.81 | 0.47 | 0.18 | -0.23 | -0.58 | 0.47 | 0.18 |
| 2014 | -1.56 | -0.78 | -1.14 | 0.24 | -0.29 | -0.78 | -1.14 |
| 2015 | -0.67 | 0.53 | 0.25 | 0.57 | 0.16 | 0.53 | 0.25 |
| 2016 | 0.06 | 0.71 | 0.40 | -1.00 | -1.50 | 0.71 | 0.40 |
| 2017 | -0.76 | 0.44 | 0.12 | -1.11 | -1.66 | 0.44 | 0.12 |
| 2018 | -0.50 | 0.32 | 0.07 | 0.66 | 0.33 | 0.32 | 0.07 |
| 2019 | -1.54 | 1.09 | 0.81 | -1.29 | -1.57 | 1.09 | 0.81 |
| 2020 | -1.26 | 2.12 | 1.91 | 2.40 | 2.11 | 2.12 | 1.91 |
| 2021 | -0.49 | 0.01 | -0.20 | 0.70 | 0.38 | 0.01 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 471% of the gross P&L (33% of the absolute contributions); top 10 names: 170%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.34% against 1.23%).
- Against the market: long side 1.59% a year (Sharpe 0.64), short side -0.36% (Sharpe -0.23; positive = its names lagged the market); long share 129%. Raw: long 9.45%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.31% | 0.28 | 0.21 |
| mid | -17% | -0.21% | -0.16 | 0.28 |
| high | 92% | 1.13% | 0.74 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.371% | 30.2% | 989 |
| ACAD@2004-05-27 | ACAD | 0.257% | 21.0% | 2245 |
| AMZN@2004-01-02 | AMZN | 0.239% | 19.5% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.212% | 17.3% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.209% | 17.0% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.207% | 16.8% | 1133 |
| GLUU@2007-03-22 |  | 0.153% | 12.5% | 880 |
| GRMN@2004-01-02 | GRMN | 0.150% | 12.2% | 2517 |
| ANET@2014-06-06 | ANET | 0.147% | 12.0% | 1660 |
| W@2014-10-02 | W | 0.143% | 11.7% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01096 | 53.6% | 0.5875% | 4.8% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.01207 | -47.8% | -0.5773% | -4.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00866 | 64.4% | 0.5575% | 4.5% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.01244 | -43.3% | -0.5386% | -4.4% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.01325 | 39.6% | 0.5248% | 4.3% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.01200 | 42.4% | 0.5092% | 4.2% |  |
| 2021-02-09 | GLUU@2007-03-22 | GLUU | 0.01358 | 34.9% | 0.4743% | 3.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00701 | -66.0% | -0.4623% | -3.8% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.01170 | 38.5% | 0.4508% | 3.7% |  |
| 2020-03-19 | KORS@2011-12-15 | CPRI | 0.01293 | 33.2% | 0.4299% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 689% of the gross P&L (40% of the absolute contributions); top 10 names: 196%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.01% against 0.94%).
- Against the market: long side 1.07% a year (Sharpe 0.38), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 112%. Raw: long 8.51%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.08% | 0.06 | 0.19 |
| mid | -21% | -0.20% | -0.13 | 0.24 |
| high | 113% | 1.06% | 0.58 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.335% | 35.8% | 968 |
| GLUU@2007-03-22 |  | 0.262% | 27.9% | 829 |
| AMZN@2004-01-02 | AMZN | 0.257% | 27.4% | 2229 |
| ACAD@2004-05-27 | ACAD | 0.230% | 24.6% | 1957 |
| MNK@2013-07-01 | MNK | -0.227% | -24.3% | 1066 |
| ANET@2014-06-06 | ANET | 0.216% | 23.0% | 1404 |
| IDXX@2004-01-02 | IDXX | 0.212% | 22.7% | 2229 |
| W@2014-10-02 | W | 0.197% | 21.0% | 1335 |
| ENPH@2012-03-30 | ENPH | 0.183% | 19.5% | 899 |
| LTD@2004-01-02 |  | 0.170% | 18.1% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01839 | 53.6% | 0.9860% | 10.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01296 | -66.0% | -0.8554% | -9.1% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.02286 | -33.6% | -0.7673% | -8.2% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.01660 | 39.6% | 0.6577% | 7.0% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.01648 | 38.5% | 0.6347% | 6.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.01374 | -44.4% | -0.6106% | -6.5% |  |
| 2017-08-02 | MTSI@2012-03-15 | MTSI | 0.02391 | -25.5% | -0.6092% | -6.5% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.01775 | -33.5% | -0.5950% | -6.4% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.01339 | -43.3% | -0.5797% | -6.2% |  |
| 2021-11-05 | PTON@2019-09-26 | PTON | 0.01591 | -35.3% | -0.5623% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.82 | -0.63 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **85,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
