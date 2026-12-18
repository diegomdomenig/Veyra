# r2_fl34_nt_late_filing_drift__re_dn

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; only notices that fell on the notice day: industry-adjusted return from the close before to 15:30 of the known day below 0; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -153% / 46% / -65% |
| rank IC (1 session ahead), mean | -0.0038 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.89 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0040 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 2.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.44 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.54 | 0.43 |
| residual Sharpe after momentum and reversal | 0.51 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.42 |
| rank IC x 100 | -0.38 | 0.26 |
| IC t-stat | -1.89 | 1.68 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.33 |
| Sharpe, gross, best-net half-life | 0.54 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.32 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.51** | 0.13 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.54 | 0.51 | 0.13 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.06 | 0.01 | -0.01 | -0.09 | 0.13 | 0.03 | -0.01 | 0.10 | -0.06 | -0.06 | -0.06 | -0.06 | 0.01 | 0.05 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.54 | 1.33% | 0.51% | 4.1% |
| 2 | 0.37 | 0.54 | 1.41% | 0.43% | 3.4% |
| 5 | 0.35 | 0.52 | 1.36% | 0.40% | 3.2% |
| 10 | 0.33 | 0.50 | 1.26% | 0.38% | 3.0% |
| 20 | 0.28 | 0.44 | 1.00% | 0.35% | 2.8% |
| 40 | 0.20 | 0.38 | 0.69% | 0.34% | 2.7% |
| 60 | 0.17 | 0.35 | 0.55% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.38 | -0.39 | -0.39 | -0.37 | -0.35 | -0.34 | -0.35 | -0.35 | -0.35 | -0.36 | -0.34 | -0.33 | -0.34 | -0.32 | -0.34 | -0.33 | -0.32 | -0.33 | -0.34 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.67 | -1.03 | -1.21 | -1.03 | -1.21 | -0.99 | -1.15 |
| 2013 | -0.43 | 2.27 | 2.03 | 2.27 | 2.03 | 2.35 | 2.14 |
| 2014 | -1.17 | -0.54 | -0.79 | -0.54 | -0.79 | -0.55 | -0.77 |
| 2015 | -0.35 | 0.03 | -0.18 | 0.03 | -0.18 | 0.15 | -0.04 |
| 2016 | 0.43 | 1.29 | 1.10 | 1.29 | 1.10 | 1.28 | 1.10 |
| 2017 | -0.45 | 1.08 | 0.86 | 1.08 | 0.86 | 1.16 | 0.95 |
| 2018 | 0.51 | 2.32 | 2.13 | 2.32 | 2.13 | 2.21 | 2.04 |
| 2019 | 0.51 | -0.00 | -0.24 | -0.00 | -0.24 | -0.03 | -0.23 |
| 2020 | -0.06 | 1.31 | 1.13 | 1.31 | 1.13 | 1.34 | 1.18 |
| 2021 | -2.11 | -0.91 | -1.07 | -0.91 | -1.07 | -1.03 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -153% of the gross P&L (46% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.81% against 2.10%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side 2.13% (Sharpe 0.50; positive = its names lagged the market); long share -2%. Raw: long 7.83%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.20% | 0.43 | 0.44 |
| mid | 22% | 0.46% | 0.18 | 0.32 |
| high | 21% | 0.44% | 0.21 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.577% | -27.5% | 547 |
| NVAX@2004-01-02 | NVAX | -0.431% | -20.5% | 985 |
| OCN@2004-01-02 | OCN | 0.317% | 15.1% | 1125 |
| IRTC@2016-10-20 | IRTC | -0.253% | -12.1% | 1048 |
| CSC@2004-01-02 |  | -0.240% | -11.4% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.219% | 10.5% | 525 |
| CRS@2004-01-02 | CRS | -0.199% | -9.5% | 2517 |
| XON@2013-08-08 |  | 0.198% | 9.4% | 1343 |
| MXWL@2004-01-02 | MXWL | -0.197% | -9.4% | 901 |
| FLR@2004-01-02 | FLR | -0.195% | -9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03572 | 64.9% | -2.3171% | -11.1% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03311 | -36.9% | 1.2221% | 5.8% |  |
| 2013-02-22 | ARUN@2007-03-27 | ARUN | -0.05105 | 22.1% | -1.1295% | -5.4% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | -0.02335 | -44.3% | 1.0351% | 4.9% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01893 | -49.9% | 0.9451% | 4.5% |  |
| 2016-02-29 | OCN@2004-01-02 | OCN | -0.02335 | -38.4% | 0.8961% | 4.3% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.02415 | -36.5% | 0.8817% | 4.2% |  |
| 2012-08-02 | AVEO@2010-03-12 | AVEO | -0.03208 | -26.7% | 0.8564% | 4.1% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02011 | -41.2% | 0.8275% | 3.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01552 | -51.5% | 0.7985% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.29 | -0.20 |

## Trials

Trials in this window, every evaluation counted: **40,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
