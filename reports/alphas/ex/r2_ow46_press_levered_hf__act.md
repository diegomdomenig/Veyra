# r2_ow46_press_levered_hf__act

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; control: all ACT filers (old base family).

Family OW, catalogue idea OW46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.61 / 1.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.47 / 1.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.87 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 2.23% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / 1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.09 |
| residual Sharpe after momentum and reversal | 1.61 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.13 |
| rank IC x 100 | 0.44 | 0.52 |
| IC t-stat | 3.95 | 3.31 |
| P&L t-stat, gross, unsmoothed | 3.87 | 3.34 |
| Sharpe, gross, best-net half-life | 1.22 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.15 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.61** | -0.00 | -0.17 | 0.05 |
| unsmoothed (h0) | 1.40 | 1.61 | -0.00 | -0.17 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.10 | 0.05 | -0.06 | 0.07 | 0.31 | 0.04 | 0.16 | 0.09 | -0.20 | -0.20 | -0.20 | -0.18 | 0.17 | 0.15 | 0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 1.40 | -1.90% | 5.65% | 44.9% |
| 2 | 0.15 | 1.24 | 0.42% | 2.74% | 21.8% |
| 5 | 0.32 | 1.14 | 0.87% | 1.96% | 15.6% |
| 10 | 0.49 | 1.13 | 1.32% | 1.50% | 11.9% |
| 20 | 0.71 | 1.21 | 1.92% | 1.13% | 8.9% |
| 40 | 0.81 | 1.22 | 2.23% | 0.87% | 6.9% |
| 60 | 0.80 | 1.16 | 2.21% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.32 | 0.27 | 0.30 | 0.27 | 0.23 | 0.20 | 0.19 | 0.17 | 0.13 | 0.19 | 0.18 | 0.24 | 0.24 | 0.08 | -0.00 | -0.01 | 0.03 | -0.03 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.59 | -1.98 | 1.59 | -1.98 | 1.66 | 0.96 |
| 2013 | 0.08 | -0.48 | -4.57 | -0.48 | -4.57 | 0.36 | -0.40 |
| 2014 | 0.91 | 3.34 | 0.37 | 3.34 | 0.37 | 2.34 | 1.85 |
| 2015 | 0.90 | 2.48 | 0.61 | 2.48 | 0.61 | 2.16 | 1.78 |
| 2016 | 0.50 | 2.22 | 0.52 | 2.22 | 0.52 | 1.78 | 1.37 |
| 2017 | -0.29 | 0.27 | -2.45 | 0.27 | -2.45 | 0.26 | -0.27 |
| 2018 | 0.53 | 1.30 | -1.15 | 1.30 | -1.15 | 1.63 | 1.18 |
| 2019 | 0.55 | 2.08 | -0.23 | 2.08 | -0.23 | 0.71 | 0.20 |
| 2020 | 0.16 | -0.12 | -1.41 | -0.12 | -1.41 | 1.46 | 1.24 |
| 2021 | 0.77 | 2.22 | 0.51 | 2.22 | 0.51 | 0.20 | -0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 48% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 4.08% against 4.00%).
- Against the market: long side 2.10% a year (Sharpe 1.12), short side 1.91% (Sharpe 0.94; positive = its names lagged the market); long share 52%. Raw: long 9.98%, short -5.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.36% | 0.90 | 0.38 |
| mid | 38% | 1.53% | 1.08 | 0.34 |
| high | 28% | 1.11% | 0.97 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.078% | 2.0% | 1569 |
| STRP@2013-08-01 |  | 0.050% | 1.3% | 560 |
| ARRY@2004-01-02 |  | -0.049% | -1.2% | 1017 |
| FPRX@2013-09-18 | FPRX | -0.049% | -1.2% | 1150 |
| MGNX@2013-10-10 | MGNX | -0.044% | -1.1% | 1737 |
| DO@2004-01-02 | DO | -0.044% | -1.1% | 2034 |
| BCRX@2004-01-02 | BCRX | 0.044% | 1.1% | 987 |
| OPK@2007-06-13 | OPK | 0.044% | 1.1% | 1304 |
| ICPT@2012-10-11 | ICPT | 0.044% | 1.1% | 2006 |
| AVII@2004-01-02 | SRPT | 0.042% | 1.1% | 2320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00245 | 151.2% | 0.3702% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00148 | 230.9% | -0.3411% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00182 | 172.2% | 0.3140% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00232 | 112.4% | -0.2612% | -0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00302 | 85.3% | -0.2578% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00127 | 193.5% | -0.2452% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00197 | 120.1% | -0.2370% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00135 | 170.8% | 0.2303% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00198 | 112.2% | -0.2224% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00181 | 119.6% | 0.2166% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.50 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **41,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
