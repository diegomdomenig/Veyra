# r2_al62_tech_peer_momentum__xind_l5_1530

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions ending at 15:30 of t, peers outside the company's own 2-digit SIC only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 15% / 57% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.25% / -0.83% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.47 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.24 |
| residual Sharpe after momentum and reversal | 0.55 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.35 |
| rank IC x 100 | 0.07 | 0.04 |
| IC t-stat | 0.57 | 0.28 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.79 |
| Sharpe, gross, best-net half-life | 0.50 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.53 | **0.55** | 0.12 | -0.07 | 0.05 |
| unsmoothed (h0) | 0.23 | 0.46 | 0.00 | -0.17 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.06 | -0.02 | 0.02 | -0.05 | 0.23 | 0.06 | 0.12 | 0.05 | -0.12 | -0.10 | -0.09 | -0.12 | 0.07 | 0.07 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.09 | 0.23 | -7.46% | 7.77% | 61.7% |
| 2 | -1.86 | 0.06 | -4.38% | 4.26% | 33.8% |
| 5 | -1.30 | 0.10 | -3.05% | 3.04% | 24.1% |
| 10 | -0.82 | 0.24 | -1.96% | 2.28% | 18.1% |
| 20 | -0.38 | 0.41 | -0.94% | 1.70% | 13.5% |
| 40 | -0.04 | 0.53 | -0.11% | 1.29% | 10.2% |
| 60 | 0.01 | 0.50 | 0.04% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.02 | 0.01 | 0.07 | 0.10 | 0.06 | 0.03 | 0.04 | 0.06 | 0.07 | -0.02 | 0.05 | -0.05 | -0.01 | 0.04 | 0.06 | -0.02 | 0.07 | -0.06 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.40 | -1.07 | -0.21 | -4.11 | -0.30 | -0.88 |
| 2013 | 0.01 | 1.67 | 0.98 | 1.62 | -3.03 | 1.38 | 0.80 |
| 2014 | 0.33 | 1.59 | 1.18 | 1.17 | -2.35 | 1.37 | 1.03 |
| 2015 | -0.40 | 0.69 | 0.11 | -0.71 | -4.55 | 0.74 | 0.25 |
| 2016 | 0.14 | -0.07 | -0.66 | 0.06 | -3.48 | -0.31 | -0.86 |
| 2017 | 0.47 | -0.28 | -0.96 | 0.94 | -2.67 | 0.23 | -0.35 |
| 2018 | -0.04 | 0.95 | 0.37 | 0.39 | -3.29 | 0.72 | 0.22 |
| 2019 | 0.70 | 1.14 | 0.46 | 1.86 | -1.80 | 1.04 | 0.46 |
| 2020 | -0.34 | -0.01 | -0.51 | -0.78 | -2.85 | -0.13 | -0.56 |
| 2021 | -0.21 | -0.04 | -0.63 | -0.75 | -3.91 | 0.19 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.53

- Top 1% of name-days: -9% of the gross P&L (15% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.02% against 1.43%).
- Against the market: long side 2.32% a year (Sharpe 0.81), short side -0.87% (Sharpe -0.36; positive = its names lagged the market); long share 160%. Raw: long 10.17%, short -8.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.48% | 0.36 | 0.26 |
| mid | 34% | 0.49% | 0.29 | 0.30 |
| high | 32% | 0.46% | 0.34 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.266% | 18.6% | 2014 |
| PBYI@2012-10-19 | PBYI | 0.160% | 11.2% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.106% | 7.4% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.104% | 7.3% | 2331 |
| AVII@2004-01-02 | SRPT | -0.096% | -6.7% | 2328 |
| CGEN@2004-01-02 | CGEN | 0.096% | 6.7% | 421 |
| XONE@2013-02-07 |  | 0.092% | 6.4% | 379 |
| AVAN@2008-04-07 | CLDX | -0.088% | -6.1% | 837 |
| TDSC@2004-01-02 | DDD | 0.087% | 6.1% | 2434 |
| SAGE@2014-07-18 | SAGE | 0.087% | 6.1% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00760 | 295.4% | 2.2452% | 15.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00722 | 281.1% | 2.0288% | 14.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00621 | 199.7% | -1.2394% | -8.7% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.03093 | 30.8% | -0.9518% | -6.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01162 | 70.0% | 0.8138% | 5.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00470 | 120.1% | 0.5640% | 4.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01003 | -48.4% | -0.4857% | -3.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00359 | 130.4% | -0.4685% | -3.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00712 | 61.6% | 0.4386% | 3.1% |  |
| 2017-08-04 | PI@2016-07-21 | PI | 0.01890 | -21.7% | -0.4102% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: 22% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.54% against 0.56%).
- Against the market: long side 1.90% a year (Sharpe 0.74), short side -1.33% (Sharpe -0.54; positive = its names lagged the market); long share 334%. Raw: long 9.75%, short -9.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 0.77% | 0.66 | 0.25 |
| mid | -2% | -0.01% | -0.01 | 0.30 |
| high | -35% | -0.19% | -0.16 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.092% | 16.5% | 2224 |
| TROX@2012-06-18 | TROX | -0.083% | -14.9% | 880 |
| IIVI@2004-01-02 | IIVI | 0.081% | 14.5% | 1868 |
| APA@2004-01-02 | APA | -0.080% | -14.3% | 1487 |
| MLNX@2007-02-08 |  | 0.077% | 13.8% | 2096 |
| SABR@2014-04-17 | SABR | -0.076% | -13.6% | 1050 |
| SGMS@2004-01-02 | SGMS | 0.075% | 13.4% | 2517 |
| JUNO@2014-12-19 |  | -0.072% | -12.9% | 545 |
| DBD@2004-01-02 | DBD | 0.068% | 12.1% | 1932 |
| WDC@2004-01-02 | WDC | 0.067% | 12.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00324 | 172.2% | 0.5582% | 10.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00154 | 281.1% | 0.4318% | 7.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00334 | 120.1% | 0.4014% | 7.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00442 | 87.3% | 0.3854% | 6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3667% | -6.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00426 | 83.4% | -0.3553% | -6.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00375 | 89.7% | 0.3366% | 6.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00162 | 199.7% | -0.3233% | -5.8% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00560 | -53.9% | -0.3018% | -5.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00491 | 56.9% | -0.2796% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **55,708**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
